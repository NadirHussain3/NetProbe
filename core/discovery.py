from scapy.all import IP, ICMP, sr1
from concurrent.futures import ThreadPoolExecutor

def check_ping(host):
    """Pings a host and prints instantly if it is online."""
    resp = sr1(IP(dst=str(host))/ICMP(), timeout=1, verbose=0)
    if resp:
        print(f"[+] Host online: {host}")
        return str(host)
    return None

def run_discovery(hosts, max_threads=100):
    """Uses thread mapping for zero-complexity concurrency."""
    with ThreadPoolExecutor(max_workers=max_threads) as ex:
        # map() automatically handles the threading pool and returns results
        return [h for h in ex.map(check_ping, hosts) if h]