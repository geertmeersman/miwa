"""MIWA API Client."""

from __future__ import annotations

import copy
from datetime import datetime
import json
import logging
import urllib

from bs4 import BeautifulSoup
from requests import Session
import urllib3

from .const import (
    BASE_HEADERS,
    CONNECTION_RETRY,
    DEFAULT_MIWA_ENVIRONMENT,
    REQUEST_TIMEOUT,
)
from .exceptions import BadCredentialsException, MIWAServiceException
from .models import MIWAEnvironment, MIWAItem
from .utils import format_entity_name, mask_fields

_LOGGER = logging.getLogger(__name__)

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class MIWAClient:
    """MIWA client."""

    session: Session
    environment: MIWAEnvironment

    def __init__(
        self,
        session: Session | None = None,
        email: str | None = None,
        password: str | None = None,
        headers: dict | None = BASE_HEADERS,
        environment: MIWAEnvironment = DEFAULT_MIWA_ENVIRONMENT,
    ) -> None:
        """Initialize MIWAClient."""
        self.session = session if session else Session()
        self.email = email
        self.password = password
        self.environment = environment
        if headers:
            self.session.headers.update(headers)
        self.scope = None
        self.request_error = {}
        self.verify = False

    def request(
        self,
        url,
        caller="Not set",
        data=None,
        expected="200",
        parse=False,
        log=False,
        retrying=False,
        connection_retry_left=CONNECTION_RETRY,
        allow_redirects=True,
    ) -> dict:
        """Send a request to MIWA."""
        if data is None:
            _LOGGER.debug(f"{caller} Calling GET {url}")
            response = self.session.get(
                url,
                timeout=REQUEST_TIMEOUT,
                verify=self.verify,
                allow_redirects=allow_redirects,
            )
        else:
            data_copy = copy.deepcopy(data)
            mask_fields(data_copy, ["password"])
            _LOGGER.debug(f"{caller} Calling POST {url} with {data_copy}")
            response = self.session.post(
                url,
                data,
                timeout=REQUEST_TIMEOUT,
                verify=self.verify,
                allow_redirects=allow_redirects,
            )
        self.session.headers["x-xsrf-token"] = urllib.parse.unquote(
            self.session.cookies.get("XSRF-TOKEN") or "",
            encoding="utf-8",
            errors="replace",
        )

        _LOGGER.debug(
            f"{caller} http status code = {response.status_code} (expecting {expected})"
        )
        if log:
            _LOGGER.debug(f"{caller} response:\n{response.text}")
        if expected is not None and response.status_code != expected:
            if response.status_code in (301, 302, 303, 307, 308):
                return False
            if response.status_code == 404:
                self.request_error = response.json()
                return False
            if response.status_code == 401:
                raise BadCredentialsException(response.text)
            raise MIWAServiceException(
                f"[{caller}] Expecting HTTP {expected} | response HTTP {response.status_code}, response: {response.text}, Url: {response.url}"
            )
        if parse:
            soup = BeautifulSoup(response.text, "html.parser")
            # New format: inline <script> tag with JSON props
            for script in soup.find_all("script"):
                content = script.string or ""
                if content.startswith('{"component"'):
                    data_props = json.loads(content).get("props")
                    _LOGGER.debug(
                        f"{caller} props keys: {list(data_props.keys()) if data_props else None}"
                    )
                    return data_props
            # Fallback: old data-page attribute on #app div
            tag = soup.find("div", {"id": "app"})
            if tag is None:
                _LOGGER.debug(
                    f"{caller} response body (no #app div):\n{response.text[:2000]}"
                )
                raise MIWAServiceException(
                    f"[{caller}] App ID not found in response (url: {response.url})"
                )
            data_page = tag.get("data-page")
            if data_page is None:
                _LOGGER.debug(
                    f"{caller} no script tag and no data-page attribute, html:\n{response.text[:2000]}"
                )
                raise MIWAServiceException(
                    f"[{caller}] data-page attribute missing on #app div (url: {response.url})"
                )
            data_props = json.loads(data_page).get("props")
            _LOGGER.debug(
                f"{caller} props keys: {list(data_props.keys()) if data_props else None}"
            )
            return data_props
        return response

    def login(self) -> dict:
        """Start a new MIWA session with a user & password."""

        self.session = Session()
        _LOGGER.debug("[MIWAClient|login|start]")
        """Login process"""
        if self.email is None or self.password is None:
            return False
        response = self.request(
            f"{self.environment.api_endpoint}/login",
            "[MIWAClient|login|get csrf]",
            None,
            200,
        )
        response = self.request(
            f"{self.environment.api_endpoint}/login",
            "[MIWAClient|login|authenticate]",
            {"email": self.email, "password": self.password},
            None,
            parse=False,
            allow_redirects=False,
        )
        _LOGGER.debug(
            f"[MIWAClient|login|authenticate] status={response.status_code} location={response.headers.get('location', 'none')}"
        )
        if response.status_code not in (302, 303):
            raise BadCredentialsException(
                f"Login failed, unexpected status {response.status_code}"
            )
        # Fetch mijn-adressen which has data-page with auth+scope props
        response = self.request(
            f"{self.environment.api_endpoint}/mijn-adressen",
            "[MIWAClient|login|get auth props]",
            None,
            200,
            parse=True,
        )
        auth_props = response
        _LOGGER.debug(
            f"[MIWAClient|login] auth_props keys: {list(auth_props.keys()) if auth_props else None}"
        )
        if not auth_props or not auth_props.get("auth", {}).get("loggedIn"):
            raise BadCredentialsException("Login failed: not logged in after redirect")
        # scope (can) is null on /mijn-adressen, fetch it from a sub-page
        self.scope = auth_props.get("auth").get("can") or {}
        if not self.scope:
            addresses = auth_props.get("addresses", [])
            if addresses:
                addr_id = addresses[0].get("id")
                scope_response = self.request(
                    f"{self.environment.api_endpoint}/mijn-adressen/{addr_id}/mijn-verbruik/ledigingen?fromDate=01%2F01%2F2010",
                    "[MIWAClient|login|get scope]",
                    None,
                    200,
                    parse=True,
                )
                if scope_response:
                    self.scope = scope_response.get("auth", {}).get("can") or {}
        _LOGGER.debug(f"[MIWAClient|login] scope: {self.scope}")
        return auth_props.get("auth").get("user")

    def mijn_adressen(self):
        """Get adressen."""
        response = self.request(
            f"{self.environment.api_endpoint}/mijn-adressen",
            "[MIWAClient|mijn_adressen]",
            None,
            200,
            parse=True,
        )
        return response.get("addresses")

    def ledigingen(self, address_path):
        """Get ledigingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ledigingen?fromDate=01%2F01%2F2010",
            f"[MIWAClient|{address_path}|ledigingen]",
            None,
            200,
            parse=True,
        )
        if not response or "emptyings" not in response:
            return False
        # linkedAddress is now a top-level prop, merge it in for backwards compat
        if "linkedAddress" not in response.get("emptyings", {}):
            response["linkedAddress"] = response.get("linkedAddress")
        return response

    def ondergrondse_ledigingen(self, address_path):
        """Get ondergrondse ledigingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ondergrondse-ledigingen?fromDate=01%2F01%2F2010",
            f"[MIWAClient|{address_path}|ledigingen]",
            None,
            200,
            parse=True,
        )
        if not response or "dumpings" not in response:
            return False
        return response

    def mijn_aanrekeningen(self, address_path):
        """Get aanrekeningen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-aanrekeningen/overzicht",
            f"[MIWAClient|{address_path}|mijn_aanrekeningen]",
            None,
            200,
            parse=True,
        )
        if "invoices" in response:
            return response.get("invoices")
        return False

    def facturatie_instellingen(self, address_path):
        """Get facturatie instellingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-aanrekeningen/facturatie-instellingen",
            f"[MIWAClient|{address_path}|facturatie_instellingen]",
            None,
            200,
            parse=True,
        )
        return response

    def mijn_saldo(self, address_path):
        """Get payments."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-saldo",
            f"[MIWAClient|{address_path}|mijn_saldo]",
            None,
            200,
            parse=True,
            allow_redirects=False,
        )
        if not response or "payments" not in response:
            return False
        return response.get("payments")

    def mijn_producten(self, address_path):
        """Get producten."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-producten",
            f"[MIWAClient|{address_path}|mijn_producten]",
            None,
            200,
            parse=True,
        )
        return response.get("products")

    def ophaling_op_aanvraag(self, address_path):
        """Get ophalingen op aanvraag."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ophaling-op-aanvraag",
            f"[MIWAClient|{address_path}|ophaling_op_aanvraag]",
            None,
            200,
            parse=True,
        )
        return response.get("collectionsOnDemand", [])

    def fetch_data(self):
        """Fetch MIWA data."""
        data = {}
        user_info = self.login()
        if not user_info or "email" not in user_info:
            return False
        email = user_info.get("email")
        device_key = format_entity_name(f"user {email}")
        device_name = f"Account {email}"
        device_model = "MIWA Account"
        key = format_entity_name(f"{email} account")
        data[key] = MIWAItem(
            name="Account",
            key=key,
            type="info",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=email,
            extra_attributes=user_info,
        )

        for address in self.mijn_adressen():
            _LOGGER.debug(
                f"Address: {address.get('street_name')} {address.get('house_number')}, {address.get('zipcode')} {address.get('city')}"
            )
            address_id = address.get("id")
            address_path = "mijn-adressen/" + address_id

            device_key = format_entity_name(f"address_id {address_id}")
            device_name = f"{address.get('street_name')} {address.get('house_number')}, {address.get('zipcode')} {address.get('city')}"
            device_model = "Adres"
            key = format_entity_name(f"{address_id} adres")
            data[key] = MIWAItem(
                name="Adres",
                key=key,
                type="address",
                device_key=device_key,
                device_name=device_name,
                device_model=device_model,
                state=address.get("inhabitant_category"),
                extra_attributes=address,
            )

            if self.scope.get("view_emptyings"):
                ledigingen = self.ledigingen(address_path)
                if ledigingen:
                    _LOGGER.debug(
                        f"Huidige balans: {ledigingen.get('linkedAddress').get('current_balance')} EUR"
                    )
                    key = format_entity_name(f"{address_id} huidige balans ledigingen")
                    data[key] = MIWAItem(
                        name="Huidige balans ledigingen",
                        key=key,
                        type="euro",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=(
                            ledigingen.get("linkedAddress").get("current_balance") / 100
                        ),
                    )
                    key = format_entity_name(f"{address_id} totaal ledigingen gewicht")
                    data[key] = MIWAItem(
                        name="Totaal gewicht ledigingen",
                        key=key,
                        type="gewicht",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=(ledigingen.get("totalWeightOfEmptyings") / 1000),
                        extra_attributes={"ledigingen": ledigingen.get("emptyings")},
                    )
                    _LOGGER.debug(
                        f"Ledigingen van {ledigingen.get('fromDate')} tot heden ({ledigingen.get('totalWeightOfEmptyings') / 1000} kg)"
                    )
                    if len(ledigingen.get("emptyings")):
                        fractions = []
                        for emptying in ledigingen.get("emptyings"):
                            fraction = emptying.get("fraction")
                            if fraction not in fractions:
                                fractions.append(fraction)
                                emptied = datetime.strptime(
                                    emptying.get("emptied_on"), "%Y-%m-%dT%H:%M:%S.%fZ"
                                )
                                formatted_emptied = emptied.strftime("%d-%m")
                                key = format_entity_name(
                                    f"{address_id} laatste lediging {fraction}"
                                )
                                data[key] = MIWAItem(
                                    name=f"{fraction} Laatste lediging {formatted_emptied}",
                                    key=key,
                                    type="gewicht",
                                    device_key=device_key,
                                    device_name=device_name,
                                    device_model=device_model,
                                    state=(emptying.get("weight") / 1000),
                                    extra_attributes=emptying,
                                )
                                _LOGGER.debug(
                                    f"  - {emptying.get('emptied_on')}, {fraction} {emptying.get('type')} {emptying.get('volume')}L: {emptying.get('weight') / 1000} kg"
                                )

            if self.scope.get("view_dumpings"):
                dumpings = self.ondergrondse_ledigingen(address_path)
                if dumpings:
                    _LOGGER.debug(
                        f"Huidige balans: {dumpings.get('linkedAddress').get('current_balance')} EUR"
                    )
                    key = format_entity_name(
                        f"{address_id} huidige balans ondergrondse ledigingen"
                    )
                    data[key] = MIWAItem(
                        name="Huidige balans ondergrondse ledigingen",
                        key=key,
                        type="euro",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=(
                            dumpings.get("linkedAddress").get("current_balance") / 100
                        ),
                        extra_attributes={"ledigingen": dumpings.get("dumpings")},
                    )
                    if len(dumpings.get("dumpings")):
                        fractions = []
                        for dumping in dumpings.get("dumpings"):
                            fraction = dumping.get("fraction")
                            if fraction not in fractions:
                                fractions.append(fraction)
                                emptied = datetime.strptime(
                                    dumping.get("dumped_on"), "%Y-%m-%dT%H:%M:%S.%fZ"
                                )
                                formatted_emptied = emptied.strftime("%d-%m")
                                key = format_entity_name(
                                    f"{address_id} laatste ondergrondse lediging {fraction}"
                                )
                                data[key] = MIWAItem(
                                    name=f"{fraction} Laatste lediging {emptied}",
                                    key=key,
                                    type="dumping",
                                    device_key=device_key,
                                    device_name=device_name,
                                    device_model=device_model,
                                    state=(dumping.get("price") / 100),
                                    extra_attributes=dumping,
                                )
                                _LOGGER.debug(
                                    f"  - {dumping.get('emptied_on')}, {fraction} : {dumping.get('price') / 100} EUR"
                                )

            if self.scope.get("view_payments"):
                amount = 0
                payments = self.mijn_saldo(address_path)
                if payments and isinstance(payments, list):
                    for payment in payments:
                        amount += payment.get("amount")
                    key = format_entity_name(f"{address_id} payments")
                    data[key] = MIWAItem(
                        name="Payments",
                        key=key,
                        type="euro",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=(amount / 100),
                        extra_attributes={"betalingen": payments},
                    )

            if self.scope.get("view_invoices"):
                invoices = self.mijn_aanrekeningen(address_path)
                if invoices:
                    total_amount = 0
                    aanrekeningen_data = []
                    laatste_aanrekening = None

                    sorted_invoices = sorted(
                        invoices, key=lambda x: x.get("invoiced_on", ""), reverse=True
                    )

                    for invoice in sorted_invoices:
                        amount = invoice.get("amount_invoiced", 0) / 100
                        total_amount += amount

                        if laatste_aanrekening is None:
                            laatste_aanrekening = invoice

                        aanrekeningen_data.append(
                            {
                                "datum": invoice.get("invoiced_on"),
                                "bedrag": amount,
                                "status": invoice.get("status"),
                                "betaalmethode": invoice.get("billing_method"),
                                "factuurnummer": invoice.get("invoice_number"),
                                "omschrijving": invoice.get("description"),
                                "vervaldatum": invoice.get("due_date"),
                                "originele_data": invoice,
                            }
                        )

                        _LOGGER.debug(
                            f"  - {invoice.get('invoiced_on')}: {amount} EUR [{invoice.get('status')}|{invoice.get('billing_method')}]"
                        )

                    key = format_entity_name(f"{address_id} aanrekeningen")
                    data[key] = MIWAItem(
                        name="Aanrekeningen",
                        key=key,
                        type="euro",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=total_amount,
                        extra_attributes={"aanrekeningen": aanrekeningen_data},
                    )

                    if laatste_aanrekening:
                        laatste_amount = (
                            laatste_aanrekening.get("amount_invoiced", 0) / 100
                        )
                        laatste_datum = laatste_aanrekening.get("invoiced_on", "")

                        key = format_entity_name(f"{address_id} laatste aanrekening")
                        data[key] = MIWAItem(
                            name="Laatste aanrekening",
                            key=key,
                            type="euro",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=laatste_amount,
                            extra_attributes={
                                "datum": laatste_datum,
                                "bedrag": laatste_amount,
                                "status": laatste_aanrekening.get("status"),
                                "betaalmethode": laatste_aanrekening.get(
                                    "billing_method"
                                ),
                                "factuurnummer": laatste_aanrekening.get(
                                    "invoice_number"
                                ),
                                "omschrijving": laatste_aanrekening.get("description"),
                                "vervaldatum": laatste_aanrekening.get("due_date"),
                                "volledige_data": laatste_aanrekening,
                            },
                        )
                facturatie_instellingen = self.facturatie_instellingen(address_path)
                if (
                    facturatie_instellingen
                    and "deliveryMethod" in facturatie_instellingen
                ):
                    _LOGGER.debug("Verzend- en betaalmethoden:")
                    _LOGGER.debug(
                        f"  Methode: {facturatie_instellingen.get('deliveryMethod')}"
                    )
                    key = format_entity_name(f"{address_id} aanrekening methode")
                    data[key] = MIWAItem(
                        name="Verzendmethode aanrekening",
                        key=key,
                        type="verzending",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=facturatie_instellingen.get("deliveryMethod"),
                        extra_attributes={
                            "deliveryMethod": facturatie_instellingen.get(
                                "deliveryMethod"
                            ),
                            "email": facturatie_instellingen.get("email"),
                            "hasMandates": facturatie_instellingen.get("hasMandates"),
                            "invoiceAddress": facturatie_instellingen.get(
                                "invoiceAddress"
                            ),
                            "invoiceSenderEmail": facturatie_instellingen.get(
                                "invoiceSenderEmail"
                            ),
                            "doccleUrl": facturatie_instellingen.get("doccleUrl"),
                        },
                    )
            _LOGGER.debug("Producten:")
            if self.scope.get("view_products"):
                all_emptyings = (
                    ledigingen.get("emptyings", [])
                    if self.scope.get("view_emptyings") and ledigingen
                    else []
                )
                for product in self.mijn_producten(address_path):
                    _LOGGER.debug(
                        f"  - {product.get('name')} [sinds {product.get('active_since')}]"
                    )
                    product_id = product.get("id")
                    product_barcode = product.get("barcode", "").lstrip("0")
                    container_device_key = format_entity_name(
                        f"{address_id} container {product_id}"
                    )
                    container_device_name = product.get("name")
                    container_device_model = product.get("fraction", "Container")

                    key = format_entity_name(
                        f"{address_id} product {product.get('name')}"
                    )
                    data[key] = MIWAItem(
                        name="Status",
                        key=key,
                        type="product",
                        device_key=container_device_key,
                        device_name=container_device_name,
                        device_model=container_device_model,
                        device_parent_key=device_key,
                        state=product.get("status"),
                        extra_attributes=product,
                    )

                    if all_emptyings:
                        container_emptyings = [
                            e
                            for e in all_emptyings
                            if product_barcode.endswith(
                                e.get("barcode", "").lstrip("0")
                            )
                            or e.get("barcode", "").lstrip("0") == product_barcode
                        ]
                        if container_emptyings:
                            laatste = container_emptyings[0]
                            emptied = datetime.strptime(
                                laatste.get("emptied_on"), "%Y-%m-%dT%H:%M:%S.%fZ"
                            )
                            formatted_emptied = emptied.strftime("%d-%m")
                            key = format_entity_name(
                                f"{address_id} container lediging {product_id}"
                            )
                            data[key] = MIWAItem(
                                name=f"Laatste lediging {formatted_emptied}",
                                key=key,
                                type="container_lediging",
                                device_key=container_device_key,
                                device_name=container_device_name,
                                device_model=container_device_model,
                                device_parent_key=device_key,
                                state=(laatste.get("weight", 0) / 1000),
                                extra_attributes={
                                    "ledigingen": container_emptyings,
                                    "container": product,
                                },
                            )

            if self.scope.get("view_on_demand_collections"):
                collections_on_demand = self.ophaling_op_aanvraag(address_path)
                if collections_on_demand:
                    key = format_entity_name(f"{address_id} ophaling op aanvraag")
                    data[key] = MIWAItem(
                        name="Ophaling op aanvraag",
                        key=key,
                        type="ophaling",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=len(collections_on_demand),
                        extra_attributes={"ophalingen": collections_on_demand},
                    )
        _LOGGER.debug(f"Data returned in client.fetch_data: {data}")
        return data
