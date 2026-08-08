import nmap

def deep_scan(ip, ports):
    """Runs Nmap on known open ports to extract service and OS data."""
    nm = nmap.PortScanner()
    try:
        nm.scan(ip, ",".join(map(str, ports)), arguments='-sV -O')
        results = []
        if ip in nm.all_hosts():
            for proto in nm[ip].all_protocols():
                for port in nm[ip][proto]:
                    data = nm[ip][proto][port]
                    
                    # Safely extract OS data, defaulting to 'Unknown'
                    os_info = "Unknown"
                    if nm[ip].get('osmatch'):
                        os_info = nm[ip]['osmatch'][0].get('osclass', [{}])[0].get('osfamily', 'Unknown')
                    
                    results.append({
                        'ip': ip, 'port': port, 'os': os_info,
                        'service': data.get('name', 'Unknown'),
                        'product': f"{data.get('product', '')} {data.get('version', '')}".strip()
                    })
        return results
    except Exception as e:
        print(f"[!] Deep scan failed on {ip}: {e}")
        return []