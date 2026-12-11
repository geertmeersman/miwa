<img src="https://github.com/geertmeersman/miwa/raw/main/custom_components/miwa/brand/logo.png"
     alt="MIWA Logo"
     align="right"
     style="width: 200px; margin-right: 10px;" />

# MIWA for Home Assistant

A Home Assistant integration to monitor your **Mijn MIWA** waste collection account.

Make sure you use the credentials from the website https://mijnmiwa.be/login

## Features

- 🗑️ Emptying sensors
- 📈 Invoice sensors
- 👤 User account information

---

[![Maintainer](https://img.shields.io/badge/maintainer-Geert%20Meersman-green?style=for-the-badge&logo=github)](https://github.com/geertmeersman)
[![Buy me an Omer](https://img.shields.io/badge/Buy%20me%20an%20Omer-donate-yellow?style=for-the-badge&logo=buymeacoffee)](https://www.buymeacoffee.com/geertmeersman)

[![MIT License](https://img.shields.io/github/license/geertmeersman/miwa?style=flat-square)](https://github.com/geertmeersman/miwa/blob/master/LICENSE)
[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=miwa&category=integration)

[![GitHub Issues](https://img.shields.io/github/issues/geertmeersman/miwa)](https://github.com/geertmeersman/miwa/issues)
[![Resolve Time](http://isitmaintained.com/badge/resolution/geertmeersman/miwa.svg)](http://isitmaintained.com/project/geertmeersman/miwa)
[![Open Issues](http://isitmaintained.com/badge/open/geertmeersman/miwa.svg)](http://isitmaintained.com/project/geertmeersman/miwa)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](https://github.com/geertmeersman/miwa/pulls)

[![Validation Status](https://github.com/geertmeersman/miwa/actions/workflows/validate.yml/badge.svg)](https://github.com/geertmeersman/miwa/actions/workflows/validate.yml)
[![Python](https://img.shields.io/badge/Python-FFD43B?logo=python)](https://github.com/geertmeersman/miwa/search?l=python)
[![Latest Release](https://img.shields.io/github/v/release/geertmeersman/miwa?logo=github)](https://github.com/geertmeersman/miwa/releases)
[![Downloads (latest release)](https://img.shields.io/github/downloads/geertmeersman/miwa/latest/total)](https://github.com/geertmeersman/miwa/releases/latest)
[![Last Commit](https://img.shields.io/github/last-commit/geertmeersman/miwa)](https://github.com/geertmeersman/miwa/commits)

---

## Table of contents

- [MIWA for Home Assistant](#miwa-for-home-assistant)
  - [Features](#features)
  - [Table of contents](#table-of-contents)
  - [Installation](#installation)
    - [Using the Home Assistant Marketplace (recommended)](#using-the-home-assistant-marketplace-recommended)
    - [Manual](#manual)
  - [Lovelace examples](#lovelace-examples)
  - [Contributions](#contributions)
  - [Troubleshooting](#troubleshooting)
  - [Code origin](#code-origin)
  - [License](#license)

## Installation

### Using the [Home Assistant Marketplace](https://www.home-assistant.io/integrations/marketplace/) (recommended)

**Click on this button:**

[![Open your Home Assistant instance and open the repository inside the Home Assistant Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=miwa&category=integration)

**or follow these steps:**

1. Simply search for `MIWA` in the Home Assistant Marketplace and install it easily.
2. Restart Home Assistant
3. Go to **Settings > Devices & Services > Integrations** and add `MIWA`.
4. Enter your MIWA username and password.

### Manual Installation

1. Copy the `custom_components/miwa` directory to `config/custom_components/miwa` in your Home Assistant setup.
2. Restart Home Assistant.
3. Follow steps 3 and 4 from the Marketplace installation.

---

## Lovelace examples

Looking for dashboard card examples? Check out the [Lovelace Examples](MIWA_Lovelace_Invoices_Examples.md) for ready-to-use card configurations.

---

## Contributions

Contributions are welcome! Please read the [Contribution Guidelines](CONTRIBUTING.md) before submitting a PR.

---

## Troubleshooting

→ Full troubleshooting guide: [docs/troubleshooting.md](docs/troubleshooting.md)

---

## Code origin

This integration was developed by analyzing network requests made by the MIWA website. The goal is to automate and monitor MIWA usage efficiently.

🚨 **Disclaimer:** This project is not affiliated with MIWA.

---

## License

[MIT](LICENSE) © [Geert Meersman](https://github.com/geertmeersman)
