```markdown
# 🛡️ Lightweight Client-Side Phishing Detector Extension

A fast, privacy-focused Google Chrome extension engineered to analyze active tab URLs against a trusted domain database and flag potential phishing heuristics entirely offline. 💻

## ✨ Core Architectures
* **Privacy-First Validation:** Performs all lookups locally within the extension environment using asynchronous promise flows, ensuring no browsing data is leaked to external APIs.
* **Dataset Footprint Reduction:** Powered by a companion Python script that filters massive raw tracking data down to the top 50,000 verified domains, compressing a 26 MB database into a 944 KB signature array (`safe_domains.json`).
* **Concurrent Flag Matrix:** Runs structural inspections simultaneously across independent layout alert blocks, checking for deep subfolder structures and direct IP address usage.
* **Dynamic Dashboard Interface:** Utilizes custom CSS layer classes that update target element nodes on the fly without breaking the layout flow.

---

## 📂 File Architecture
```text
├── manifest.json         # Extension permission parameters and resource scopes
├── popup.html            # Dashboard interface with modular hidden alert nodes
├── popup.js              # Asynchronous lookup core logic engine
└── filter_domains.py     # Custom data-trimming parsing script (Python)

```

---

## 🚀 Step-by-Step Installation

1. Clone or download this repository to your local machine.
2. Open Google Chrome and type `chrome://extensions/` into the URL bar.
3. Enable **Developer mode** using the toggle switch located in the top-right corner.
4. Click the **Load unpacked** button in the top-left corner.
5. Select the project directory folder containing your files.

---

## 🔍 How the Heuristic Suite Evaluates URLs

| Inspection Layer | Technical Target Profile | UI Presentation Impact |
| --- | --- | --- |
| **Verification Set** | Top 50,000 clean domain match | Updates global card to `Website is safe! 🟢` |
| **Directory Depth** | Path array configurations >= 5 splits | Displays `Warning: Excess directories detected! ⚠️` |
| **IP Routing Flags** | Hostname maps directly to `/^([0-9]{1,3}\.){3}[0-9]{1,3}$/` | Displays `Warning: Raw IP Address detected! ⚠️` |

---

## ⚠️ Legal & Security Disclaimer

This project is created strictly for academic research, personal portfolio development, and defensive application evaluation. Ensure proper compliance boundaries before using code profiles in live operational environments.

```
