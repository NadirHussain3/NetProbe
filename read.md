# NetProbe

**NetProbe** is a fast, modular network reconnaissance tool built in Python. Designed with a clean multi-module architecture (`core/`), it combines low-level packet crafting via Scapy with deep service fingerprinting powered by Nmap.

---

## Key Features

* **Multithreaded Host Discovery:** Rapidly sweeps IP ranges using mapped ICMP echo requests to identify live hosts.
* **Flexible Port Scanning:** Supports both **Stealth TCP SYN** scans (using Scapy raw packets) and standard **TCP Connect** scans.
* **Deep Enumeration:** Leverages Nmap integration to detect service versions, software products, and operating systems on open ports.
* **Zero-Complexity Execution:** Built around thread mapping (`ThreadPoolExecutor.map`) for high throughput without lock contention.
* **CSV Reporting:** Automatically logs discovered assets and service details into `netprobe_results.csv`.

---

## Repository Layout

```text
NetProbe/
│
├── core/
│   ├── __init__.py         # Core package initializer
│   ├── discovery.py        # ICMP ping sweep engine
│   ├── scanner.py          # TCP SYN and Connect port scanner
│   ├── enumerator.py       # Nmap service and OS fingerprinting
│   └── reporter.py         # CSV logging utility
│
├── netprobe.py             # Main command-line interface
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
PrerequisitesPython 3.8+Nmap System Binary: Must be installed on your host system (e.g., sudo apt install nmap on Debian/Ubuntu).Root / Administrator Privileges: Required for Scapy raw socket packet creation and Nmap OS fingerprinting (-O).InstallationClone the repository:Bashgit clone [https://github.com/Nadirhussain3/NetProbe.git](https://github.com/Nadirhussain3/NetProbe.git)
cd NetProbe
Install the required Python packages:Bashpip install -r requirements.txt
UsageRun netprobe.py using sudo or as Administrator to enable raw socket operations.Basic Stealth ScanScans default ports (1-1024) on a target subnet using TCP SYN packets:Bashsudo python netprobe.py 192.168.1.0/24
Non-Stealth TCP Connect ScanUses standard socket connections (does not require root privileges for basic port checks):Bashpython netprobe.py 192.168.1.0/24 --no-stealth
Specific Ports with Deep Nmap EnumerationPerforms host discovery, port checks on specified ports, and runs deep service/OS fingerprinting:Bashsudo python netprobe.py 192.168.1.0/24 -p 21,22,80,443,8080 --deep
Custom Port RangeScan a specific range of ports:Bashsudo python netprobe.py 192.168.1.100 -p 1-5000
Command Line OptionsOptionFlagDescriptionDefaultTargettargetTarget IP address or CIDR network blockRequiredPorts-p, --portsPort range (e.g., 1-1024) or comma-separated list1-1024Connect Scan--no-stealthUse standard TCP Connect instead of Stealth SYNFalseDeep Scan--deepExecute Nmap service versioning & OS detectionFalseOutput SchemaResults are written to netprobe_results.csv with the following structure:ColumnDescriptionipTarget IP addressportOpen TCP port numberosIdentified Operating System familyserviceService name (e.g., http, ssh)productDetected product software name and versionLicense & DisclaimerThis tool is intended strictly for educational purposes and authorized security assessments on networks you own or have explicit permission to test.