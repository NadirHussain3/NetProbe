import socket
from scapy.all import IP, TCP, sr1
from concurrent.futures import ThreadPoolExecutor

def check_port(args):
    """Checks a single port. args = (ip, port, stealth_boolean)"""
    ip, port, stealth = args
    is_open = False
    
    if stealth:
        resp = sr1(IP(dst=ip)/TCP(dport=port, flags="S"), timeout=1, verbose=0)
        if resp and resp.haslayer(TCP) and resp[TCP].flags == "SA":
            is_open = True
    else:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(1)
                if s.connect_ex((ip, port)) == 0:
                    is_open = True
        except:
            pass
            
    if is_open:
        print(f"    -> Port {port} is Open")
        return port
    return None

def run_port_scan(ip, ports, stealth, max_threads=100):
    """Maps the port list to the thread pool efficiently."""
    port_args = [(ip, p, stealth) for p in ports]
    with ThreadPoolExecutor(max_workers=max_threads) as ex:
        return [p for p in ex.map(check_port, port_args) if p]