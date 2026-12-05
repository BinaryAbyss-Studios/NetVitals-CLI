<div align="center">

![NetVitals Banner](./image.png)

[![Release](https://img.shields.io/badge/release-1.7.3.4-96f1f1?labelColor=101418&logo=github&logoColor=white)](https://github.com/BinaryAbyss-Studios/NetVitals-CLI/releases)
[![Platforms](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-8A2BE2)](https://github.com/BinaryAbyss-Studios/NetVitals-CLI/releases)
[![License](https://img.shields.io/badge/license-GPL--3.0-blue)](./LICENSE)
[![Discord](https://img.shields.io/badge/discord_server-96f1f1?labelColor=101418&logo=discord&logoColor=white)](https://discord.gg/A2HGSGVhey)
[![Last Commit](https://img.shields.io/github/last-commit/BinaryAbyss-Studios/NetVitals-CLI?label=last%20commit&labelColor=101418&color=9ccbfb&logo=git&logoColor=white)](https://github.com/BinaryAbyss-Studios/NetVitals-CLI/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/BinaryAbyss-Studios/NetVitals-CLI?label=repo%20size&labelColor=101418&color=d3bfe6&logo=github&logoColor=white)](https://github.com/BinaryAbyss-Studios/NetVitals-CLI)

**A command-line toolkit for network reconnaissance, diagnostics, and wireless security testing.**

</div>

---

> [ ! WARNING ]
> **For authorized testing and educational use only.** NetVitals includes tools capable of intercepting or disrupting network traffic (ARP spoofing) and testing WiFi credentials. Only use these features on networks and devices you own or have explicit permission to test. You are solely responsible for how you use this software.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
  - [Windows](#windows)
  - [Linux & macOS](#linux-all-distros--macos)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

---

## Features

NetVitals is organized into three tool categories: **Network Discovery**, **Network Analysis**, and **Network Utilities**.

### 🔎 Network Discovery

| Tool | What it does |
|---|---|
| **IP Lookup** | Resolve an IP address to its approximate geolocation and related info |
| **URL Lookup** | Pull metadata and details about a given URL |
| **Whois Lookup** | Retrieve domain registration details (registrar, owner, creation date, etc.) |
| **Nmap Simplified** | Streamlined wrapper around Nmap for quick port/host scanning |
| **Subdomain Enumerator** | Discover forgotten or hidden subdomains using a built-in wordlist |
| **Discord ID Lookup** | Look up public information tied to a Discord user ID |

### 📡 Network Analysis

| Tool | What it does |
|---|---|
| **Network BruteForcer** | Attempts to brute-force network credentials against a target |
| **Password Generator** | Generates custom password lists / wordlists for testing |
| **Deauth Attack** | Sends WiFi deauthentication frames to disconnect devices from a network |
| **Sniffer** | Captures and inspects live network traffic |
| **ARP Spoof** | Man-in-the-middle testing via ARP spoofing |
| **Handshake WiFi Attack** | Captures WPA/WPA2 handshakes for offline password testing |

### 🛠️ Network Utilities

| Tool | What it does |
|---|---|
| **HotSpot** | Spin up a WiFi hotspot from your machine |

Officially supported on **Linux** (all distributions), **macOS**, and **Windows**.

---

## Installation

The easiest way to get started is to download the prebuilt executable from [Releases](https://github.com/BinaryAbyss-Studios/NetVitals-CLI/releases) and run it directly — no setup required.

To run from source instead, follow the steps for your OS below.

### Windows

Run directly from source:

**PowerShell**
```powershell
git clone https://github.com/BinaryAbyss-Studios/NetVitals-CLI.git
cd NetVitals-CLI/
py setup.py
py src/main.py  # Entry point
```

**Command Prompt**
```cmd
git clone https://github.com/BinaryAbyss-Studios/NetVitals-CLI.git
cd NetVitals-CLI/
py setup.py
py src/main.py  :: Entry point
```

To run again later from the same folder:
```powershell
cd NetVitals-CLI/
.venv\Scripts\activate          # PowerShell: ./.venv/Scripts/Activate.ps1
py src/main.py                  # Entry point
```

### Linux *(All Distros)* & macOS

Clone and run directly from source:
```bash
git clone https://github.com/BinaryAbyss-Studios/NetVitals-CLI.git
cd NetVitals-CLI/
python3 setup.py
python3 src/main.py  # Entry point
```

To run again later from the same folder:
```bash
cd NetVitals-CLI/
source .venv/bin/activate       # Activate virtual environment (add .fish for fish shell)
python3 src/main.py             # Entry point
```

> **Manual install without `setup.py`:** run `pip install -r requirements.txt` instead.

---

## Usage

Launch NetVitals with `py src/main.py` (Windows) or `python3 src/main.py` (Linux/macOS) to open the interactive menu, then select the tool you want from the list:

![Preview](./Preview.png)