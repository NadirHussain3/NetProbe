import argparse
import sys
import logging
from ipaddress import ip_network

# Suppress Scapy warnings globally
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

from core.discovery import run_discovery
from core.scanner import run_port_scan
from core.enumerator import deep_scan
from core.reporter import save_csv

def main():
    parser = argparse.ArgumentParser(description="NetProbe: Fast, Modular Network Scanner")
    parser.add_argument("target", help="IP or CIDR notation (e.g., 192.168.1.0/24)")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range (e.g., 1-1024 or 22,80)")
    parser.add_argument("--no-stealth", action="store_true", help="Use standard TCP Connect instead of Stealth SYN")
    parser.add_argument("--deep", action="store_true", help="Run Nmap service/OS scan on open ports")
    args = parser.parse_args()

    # Process ports
    if "-" in args.ports:
        start, end = map(int, args.ports.split("-"))
        ports = list(range(start, end + 1))
    else:
        ports = [int(p.strip()) for p in args.ports.split(",")]

    stealth = not args.no_stealth
    print(f"\n[*] Starting NetProbe on {args.target} ...\n")
    
    # 1. Host Discovery
    try:
        hosts = list(ip_network(args.target, strict=False).hosts())
    except ValueError:
        print("[!] Invalid network format. Use CIDR notation (e.g., 192.168.1.0/24).")
        sys.exit(1)

    live_hosts = run_discovery(hosts)
    if not live_hosts:
        print("[-] No active hosts found. Exiting.")
        sys.exit(0)

    all_results = []

    # 2. Port Scanning & Enumeration
    for ip in live_hosts:
        print(f"\n[*] Scanning ports on {ip} ...")
        open_ports = run_port_scan(ip, ports, stealth)

        if not open_ports:
            continue

        if args.deep:
            print(f"[*] Running deep enumeration on {ip} ...")
            deep_data = deep_scan(ip, open_ports)
            all_results.extend(deep_data)
            
            for d in deep_data:
                print(f"    -> [Deep] Port {d['port']}: {d['service']} ({d['product']}) | OS: {d['os']}")
        else:
            for p in open_ports:
                all_results.append({'ip': ip, 'port': p, 'os': 'N/A', 'service': 'N/A', 'product': 'N/A'})

    # 3. Save Results
    save_csv("netprobe_results.csv", all_results)

if __name__ == "__main__":
    main()