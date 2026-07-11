I cannot generate a downloadable `.md` file directly for you to save, but I can provide the exact, raw text block here so you can easily copy and paste it into a file named `README.md` in your project folder. 📁

```markdown
# Custom Multi-Threaded IP Sweeper & Port Scanner

A high-performance, custom network discovery and port scanning tool built in Python using the **Scapy** library. This tool combines Layer 2 host discovery with advanced Layer 4 stealth TCP and UDP scanning, optimized with multi-threading.

## 🌟 Features

- **Reliable Local Host Discovery:** Uses **ARP requests (Layer 2)** instead of standard ICMP pings, allowing it to discover live devices even if their built-in firewalls block standard ping requests.
- **Stealth TCP Scanning:** Implements an **Xmas Scan** (setting FIN, PSH, and URG flags) to probe TCP ports based on RFC 793 behavior.
- **UDP Scanning:** Robust UDP port discovery that analyzes incoming **ICMP Destination Unreachable** (Type 3, Code 3) error packets to determine port states.
- **Dynamic Multi-Threading:** Built-in speed thresholds via the `-T` flag using Python's `ThreadPoolExecutor` to drastically accelerate the network sweeping process.
- **Clean Output Matrix:** Tab-aligned terminal formatting that presents host statuses, ports, protocols, and discovery states in an easy-to-read table.

## 🛠️ Requirements

- Python 3.x
- Scapy library
- Root/Administrative privileges (required to craft raw Layer 2 Ethernet frames and custom TCP/UDP packets)

Install dependencies via pip:
```bash
pip install scapy

```

## 🚀 Usage

Since the script interacts directly with network layers, it **must** be executed with `sudo` or administrative privileges:

```bash
sudo python scanner.py -s <subnet> -T <speed_profile>

```

### Arguments:

* `-s`, `--subnet` (Required): The first three octets of the local network to scan (e.g., `192.168.29`).
* `-T`, `--Time` (Optional): The speed profile for the thread pool execution (`1` = Slow/10 threads, `5` = Balanced/50 threads, `10` = Aggressive/100 threads).

### Example:

```bash
sudo python scanner.py -s 192.168.29 -T 5

```

## 📊 Sample Output

```text
[+] Host 192.168.29.1 is UP!
[+] Host 192.168.29.195 is UP!

[+] Scan complete! Found 2 hosts online

========================================
HOST: 192.168.29.1 Status: UP
----------------------------------------
PORT      PROTOCOL   STATUS
22        TCP        OPEN/FILTERED (Xmas)
80        TCP        OPEN/FILTERED (Xmas)
53        UDP        OPEN
161       UDP        OPEN
========================================

```

## ⚠️ Disclaimer

This tool is developed strictly for educational purposes and authorized security auditing. Do not run network scans against environments you do not own or have explicit permission to test.
