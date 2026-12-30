"""MIWA API Client."""

from __future__ import annotations

import copy
from datetime import datetime
import json
import logging
import urllib.parse

from bs4 import BeautifulSoup
from requests import Response, Session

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
        verify_ssl: bool = True,
    ) -> None:
        """Initialize MIWAClient."""
        self.session = session if session else Session()
        self.email = email
        self.password = password
        self.environment = environment
        if headers:
            self.session.headers.update(headers)
        self.scope: dict = {}
        self.addresses: list[dict] = []
        self.request_error: dict = {}
        self.verify = verify_ssl

    def _sync_xsrf_header(self) -> None:
        token = self.session.cookies.get("XSRF-TOKEN")
        if token:
            self.session.headers["X-XSRF-TOKEN"] = urllib.parse.unquote(
                token,
                encoding="utf-8",
                errors="replace",
            )

    def _extract_inertia_props(self, response: Response, caller: str) -> dict:
        soup = BeautifulSoup(response.text, "html.parser")

        for script in soup.find_all("script"):
            content = (script.string or "").strip()
            if content.startswith('{"component"'):
                data_props = json.loads(content).get("props")
                _LOGGER.debug(
                    "%s props keys: %s",
                    caller,
                    list(data_props.keys()) if isinstance(data_props, dict) else None,
                )
                return data_props or {}

        tag = soup.find("div", {"id": "app"})
        if tag is None:
            raise MIWAServiceException(
                f"[{caller}] App ID not found in response (url: {response.url})"
            )

        data_page = tag.get("data-page")
        if data_page is None:
            raise MIWAServiceException(
                f"[{caller}] data-page attribute missing on #app div (url: {response.url})"
            )

        data_props = json.loads(data_page).get("props")
        _LOGGER.debug(
            "%s props keys: %s",
            caller,
            list(data_props.keys()) if isinstance(data_props, dict) else None,
        )
        return data_props or {}

    def request(
        self,
        url: str,
        caller: str = "Not set",
        data: dict | None = None,
        expected: int | None = 200,
        parse: bool = False,
        log: bool = False,
        retrying: bool = False,
        connection_retry_left: int = CONNECTION_RETRY,
        allow_redirects: bool = True,
    ) -> dict | Response | bool:
        """Send a request to MIWA."""
        if data is None:
            _LOGGER.debug("%s Calling GET %s", caller, url)
            response = self.session.get(
                url,
                timeout=REQUEST_TIMEOUT,
                verify=self.verify,
                allow_redirects=allow_redirects,
            )
        else:
            data_copy = copy.deepcopy(data)
            mask_fields(data_copy, ["password"])
            _LOGGER.debug("%s Calling POST %s with %s", caller, url, data_copy)
            response = self.session.post(
                url,
                data=data,
                timeout=REQUEST_TIMEOUT,
                verify=self.verify,
                allow_redirects=allow_redirects,
            )

        self._sync_xsrf_header()

        _LOGGER.debug(
            "%s http status code = %s (expecting %s)",
            caller,
            response.status_code,
            expected,
        )
        if log:
            _LOGGER.debug("%s response length=%d", caller, len(response.text))

        if expected is not None and response.status_code != expected:
            if response.status_code in (301, 302, 303, 307, 308):
                return False
            if response.status_code == 404:
                try:
                    self.request_error = response.json()
                except ValueError:
                    self.request_error = {"detail": response.text[:500]}
                return False
            if response.status_code == 401:
                raise BadCredentialsException(response.text)
            raise MIWAServiceException(
                f"[{caller}] Expecting HTTP {expected} | response HTTP {response.status_code}, Url: {response.url}"
            )

        if parse:
            return self._extract_inertia_props(response, caller)
        return response

    def login(self) -> dict | bool:
        """Start a new MIWA session with a user & password."""
        self.session = Session()
        if BASE_HEADERS:
            self.session.headers.update(BASE_HEADERS)
        self.addresses = []
        self.scope = {}
        _LOGGER.debug("[MIWAClient|login|start]")

        if not self.email or not self.password:
            return False

        self.request(
            f"{self.environment.api_endpoint}/login",
            "[MIWAClient|login|get csrf]",
            None,
            200,
        )
        response = self.request(
            f"{self.environment.api_endpoint}/login",
            "[MIWAClient|login|authenticate]",
            {"email": self.email, "password": self.password},
            expected=None,
            parse=False,
            allow_redirects=False,
        )
        if not isinstance(response, Response):
            raise BadCredentialsException("Login failed: unexpected response type")

        _LOGGER.debug(
            "[MIWAClient|login|authenticate] status=%s location=%s",
            response.status_code,
            response.headers.get("location", "none"),
        )
        if response.status_code not in (302, 303):
            raise BadCredentialsException(
                f"Login failed, unexpected status {response.status_code}"
            )

        auth_props = self.request(
            f"{self.environment.api_endpoint}/mijn-adressen",
            "[MIWAClient|login|get auth props]",
            None,
            200,
            parse=True,
        )
        if not isinstance(auth_props, dict):
            raise BadCredentialsException("Login failed: missing auth props")

        auth = auth_props.get("auth") or {}
        if not auth.get("loggedIn"):
            raise BadCredentialsException("Login failed: not logged in after redirect")

        self.addresses = auth_props.get("addresses") or []
        self.scope = auth.get("can") or {}
        if not self.scope and self.addresses:
            addr_id = self.addresses[0].get("id")
            if addr_id:
                scope_response = self.request(
                    f"{self.environment.api_endpoint}/mijn-adressen/{addr_id}/mijn-verbruik/ledigingen?fromDate=01%2F01%2F2010",
                    "[MIWAClient|login|get scope]",
                    None,
                    200,
                    parse=True,
                )
                if isinstance(scope_response, dict):
                    self.scope = (scope_response.get("auth") or {}).get("can") or {}

        _LOGGER.debug("[MIWAClient|login] scope: %s", self.scope)
        return auth.get("user") or {}

    def mijn_adressen(self, refresh: bool = False) -> list[dict]:
        """Get adressen (cached na login tenzij refresh=True)."""
        if self.addresses and not refresh:
            return self.addresses
        response = self.request(
            f"{self.environment.api_endpoint}/mijn-adressen",
            "[MIWAClient|mijn_adressen]",
            None,
            200,
            parse=True,
        )
        self.addresses = (
            (response.get("addresses") or []) if isinstance(response, dict) else []
        )
        return self.addresses

    def ledigingen(self, address_path: str) -> dict | bool:
        """Get ledigingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ledigingen?fromDate=01%2F01%2F2010",
            f"[MIWAClient|{address_path}|ledigingen]",
            None,
            200,
            parse=True,
        )
        if not isinstance(response, dict) or "emptyings" not in response:
            return False
        return response

    def ondergrondse_ledigingen(self, address_path: str) -> dict | bool:
        """Get ondergrondse ledigingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ondergrondse-ledigingen?fromDate=01%2F01%2F2010",
            f"[MIWAClient|{address_path}|ondergrondse_ledigingen]",
            None,
            200,
            parse=True,
        )
        if not isinstance(response, dict) or "dumpings" not in response:
            return False
        return response

    def mijn_aanrekeningen(self, address_path: str) -> dict | bool:
        """Get aanrekeningen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-aanrekeningen/overzicht",
            f"[MIWAClient|{address_path}|mijn_aanrekeningen]",
            None,
            200,
            parse=True,
        )
        if isinstance(response, dict) and "invoices" in response:
            return {
                "invoices": response.get("invoices") or [],
                "paymentLinks": response.get("paymentLinks") or [],
            }
        return False

    def facturatie_instellingen(self, address_path: str) -> dict:
        """Get facturatie instellingen."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-aanrekeningen/facturatie-instellingen",
            f"[MIWAClient|{address_path}|facturatie_instellingen]",
            None,
            200,
            parse=True,
        )
        return response if isinstance(response, dict) else {}

    def mijn_saldo(self, address_path: str) -> list | bool:
        """Get payments."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-saldo",
            f"[MIWAClient|{address_path}|mijn_saldo]",
            None,
            200,
            parse=True,
            allow_redirects=False,
        )
        if not isinstance(response, dict) or "payments" not in response:
            return False
        return response.get("payments")

    def mijn_producten(self, address_path: str) -> list[dict]:
        """Get producten."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-producten",
            f"[MIWAClient|{address_path}|mijn_producten]",
            None,
            200,
            parse=True,
        )
        return (response.get("products") or []) if isinstance(response, dict) else []

    def ophaling_op_aanvraag(self, address_path: str) -> dict:
        """Get ophalingen op aanvraag."""
        response = self.request(
            f"{self.environment.api_endpoint}/{address_path}/mijn-verbruik/ophaling-op-aanvraag",
            f"[MIWAClient|{address_path}|ophaling_op_aanvraag]",
            None,
            200,
            parse=True,
        )
        return response if isinstance(response, dict) else {}

    def fetch_data(self) -> dict[str, MIWAItem] | bool:
        """Fetch MIWA data."""
        data: dict[str, MIWAItem] = {}
        user_info = self.login()
        if not isinstance(user_info, dict) or not user_info.get("email"):
            return False

        email = user_info["email"]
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
            address_id = address.get("id")
            if not address_id:
                continue
            address_path = f"mijn-adressen/{address_id}"

            device_key = format_entity_name(f"address_id {address_id}")
            device_name = (
                f"{address.get('street_name')} {address.get('house_number')}, "
                f"{address.get('zipcode')} {address.get('city')}"
            )
            device_model = "Adres"
            key = format_entity_name(f"{address_id} adres")
            data[key] = MIWAItem(
                name="Adres",
                key=key,
                type="address",
                device_key=device_key,
                device_name=device_name,
                device_model=device_model,
                state=address.get("inhabitant_category") or "",
                extra_attributes=address,
            )

            ledigingen: dict | bool = False
            if self.scope.get("view_emptyings"):
                ledigingen = self.ledigingen(address_path)
                if isinstance(ledigingen, dict):
                    linked_address = ledigingen.get("linkedAddress") or {}
                    balance_cents = linked_address.get("current_balance")
                    if balance_cents is not None:
                        key = format_entity_name(
                            f"{address_id} huidige balans ledigingen"
                        )
                        data[key] = MIWAItem(
                            name="Huidige balans ledigingen",
                            key=key,
                            type="euro",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=balance_cents / 100,
                        )

                    total_weight = ledigingen.get("totalWeightOfEmptyings")
                    emptyings = ledigingen.get("emptyings") or []
                    if total_weight is not None:
                        key = format_entity_name(
                            f"{address_id} totaal ledigingen gewicht"
                        )
                        data[key] = MIWAItem(
                            name="Totaal gewicht ledigingen",
                            key=key,
                            type="gewicht",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=total_weight / 1000,
                            extra_attributes={"ledigingen": emptyings},
                        )

                    seen_fractions: set[str] = set()
                    for emptying in emptyings:
                        fraction = emptying.get("fraction")
                        if not fraction or fraction in seen_fractions:
                            continue
                        seen_fractions.add(fraction)
                        emptied_raw = emptying.get("emptied_on")
                        formatted_emptied = ""
                        if emptied_raw:
                            emptied = datetime.strptime(
                                emptied_raw, "%Y-%m-%dT%H:%M:%S.%fZ"
                            )
                            formatted_emptied = emptied.strftime("%d-%m")
                        key = format_entity_name(
                            f"{address_id} laatste lediging {fraction}"
                        )
                        data[key] = MIWAItem(
                            name=f"{fraction} Laatste lediging {formatted_emptied}".strip(),
                            key=key,
                            type="gewicht",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=(emptying.get("weight") or 0) / 1000,
                            extra_attributes=emptying,
                        )

            if self.scope.get("view_dumpings"):
                dumpings_resp = self.ondergrondse_ledigingen(address_path)
                if isinstance(dumpings_resp, dict):
                    linked_address = dumpings_resp.get("linkedAddress") or {}
                    balance_cents = linked_address.get("current_balance")
                    dumpings = dumpings_resp.get("dumpings") or []
                    if balance_cents is not None:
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
                            state=balance_cents / 100,
                            extra_attributes={"ledigingen": dumpings},
                        )

                    seen_fractions: set[str] = set()
                    for dumping in dumpings:
                        fraction = dumping.get("fraction")
                        if not fraction or fraction in seen_fractions:
                            continue
                        seen_fractions.add(fraction)
                        key = format_entity_name(
                            f"{address_id} laatste ondergrondse lediging {fraction}"
                        )
                        data[key] = MIWAItem(
                            name=f"{fraction} Laatste lediging",
                            key=key,
                            type="dumping",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=(dumping.get("price") or 0) / 100,
                            extra_attributes=dumping,
                        )

            if self.scope.get("view_payments"):
                payments = self.mijn_saldo(address_path)
                if isinstance(payments, list):
                    amount = sum(p.get("amount") or 0 for p in payments)
                    key = format_entity_name(f"{address_id} payments")
                    data[key] = MIWAItem(
                        name="Payments",
                        key=key,
                        type="euro",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=amount / 100,
                        extra_attributes={"betalingen": payments},
                    )

            if self.scope.get("view_invoices"):
                invoices_resp = self.mijn_aanrekeningen(address_path)
                if isinstance(invoices_resp, dict):
                    invoices = invoices_resp.get("invoices") or []
                    payment_links = invoices_resp.get("paymentLinks") or []
                    if invoices:
                        sorted_invoices = sorted(
                            invoices,
                            key=lambda x: x.get("invoiced_on", ""),
                            reverse=True,
                        )
                        total_amount = 0.0
                        aanrekeningen_data = []
                        for invoice in sorted_invoices:
                            amount = (invoice.get("amount_invoiced") or 0) / 100
                            total_amount += amount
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

                        key = format_entity_name(f"{address_id} aanrekeningen")
                        data[key] = MIWAItem(
                            name="Aanrekeningen",
                            key=key,
                            type="euro",
                            device_key=device_key,
                            device_name=device_name,
                            device_model=device_model,
                            state=total_amount,
                            extra_attributes={
                                "aanrekeningen": aanrekeningen_data,
                                "paymentLinks": payment_links,
                            },
                        )

                        laatste = sorted_invoices[0]
                        laatste_amount = (laatste.get("amount_invoiced") or 0) / 100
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
                                "datum": laatste.get("invoiced_on", ""),
                                "bedrag": laatste_amount,
                                "status": laatste.get("status"),
                                "betaalmethode": laatste.get("billing_method"),
                                "factuurnummer": laatste.get("invoice_number"),
                                "omschrijving": laatste.get("description"),
                                "vervaldatum": laatste.get("due_date"),
                                "volledige_data": laatste,
                            },
                        )

                facturatie = self.facturatie_instellingen(address_path)
                if "deliveryMethod" in facturatie:
                    key = format_entity_name(f"{address_id} aanrekening methode")
                    data[key] = MIWAItem(
                        name="Verzendmethode aanrekening",
                        key=key,
                        type="verzending",
                        device_key=device_key,
                        device_name=device_name,
                        device_model=device_model,
                        state=facturatie.get("deliveryMethod") or "",
                        extra_attributes={
                            "deliveryMethod": facturatie.get("deliveryMethod"),
                            "email": facturatie.get("email"),
                            "hasMandates": facturatie.get("hasMandates"),
                            "invoiceAddress": facturatie.get("invoiceAddress"),
                            "invoiceSenderEmail": facturatie.get("invoiceSenderEmail"),
                            "doccleUrl": facturatie.get("doccleUrl"),
                        },
                    )

            if self.scope.get("view_products"):
                all_emptyings = (
                    ledigingen.get("emptyings") or []
                    if isinstance(ledigingen, dict)
                    else []
                )
                for product in self.mijn_producten(address_path):
                    product_id = product.get("id")
                    product_barcode = (product.get("barcode") or "").lstrip("0")
                    container_device_key = format_entity_name(
                        f"{address_id} container {product_id}"
                    )
                    container_device_name = product.get("name") or ""
                    container_device_model = product.get("fraction") or "Container"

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
                        state=product.get("status") or "",
                        extra_attributes=product,
                    )

                    if all_emptyings and product_barcode:
                        container_emptyings = [
                            e
                            for e in all_emptyings
                            if (e.get("barcode") or "").lstrip("0")
                            and (
                                product_barcode.endswith(
                                    (e.get("barcode") or "").lstrip("0")
                                )
                                or (e.get("barcode") or "").lstrip("0")
                                == product_barcode
                            )
                        ]
                        if container_emptyings:
                            laatste = container_emptyings[0]
                            emptied_raw = laatste.get("emptied_on")
                            formatted_emptied = ""
                            if emptied_raw:
                                emptied = datetime.strptime(
                                    emptied_raw, "%Y-%m-%dT%H:%M:%S.%fZ"
                                )
                                formatted_emptied = emptied.strftime("%d-%m")
                            key = format_entity_name(
                                f"{address_id} container lediging {product_id}"
                            )
                            data[key] = MIWAItem(
                                name=f"Laatste lediging {formatted_emptied}".strip(),
                                key=key,
                                type="container_lediging",
                                device_key=container_device_key,
                                device_name=container_device_name,
                                device_model=container_device_model,
                                device_parent_key=device_key,
                                state=(laatste.get("weight") or 0) / 1000,
                                extra_attributes={
                                    "ledigingen": container_emptyings,
                                    "container": product,
                                },
                            )

            if self.scope.get("view_on_demand_collections"):
                on_demand_props = self.ophaling_op_aanvraag(address_path)
                collections_on_demand = on_demand_props.get("collectionsOnDemand") or []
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
                        extra_attributes={
                            "ophalingen": collections_on_demand,
                            "gftEmptyings": on_demand_props.get("gftEmptyings") or [],
                            "dumpings": on_demand_props.get("dumpings") or [],
                        },
                    )

        return data
