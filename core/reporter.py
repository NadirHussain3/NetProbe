import csv

def save_csv(filename, data):
    """Writes the flat list of dictionary results to a CSV."""
    if not data:
        return
        
    with open(filename, "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['ip', 'port', 'os', 'service', 'product'])
        writer.writeheader()
        writer.writerows(data)
        
    print(f"\n[+] Scan complete! Data saved to {filename}")