import requests
from datetime import datetime

def print_header(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

def test_bash_ws():
    url = "https://bash.ws/dnsleak/test/json"
    resp = requests.get(url, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    servers = []
    for entry in data:
        if entry.get("type") == "dns":
            servers.append({
                "ip": entry.get("ip"),
                "country": entry.get("country_name"),
                "asn": entry.get("asn"),
                "provider": entry.get("desc")
            })
    return servers

def test_ip_api():
    url = "http://ip-api.com/json"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return {
        "ip": data.get("query"),
        "country": data.get("country"),
        "isp": data.get("isp"),
        "org": data.get("org"),
        "asn": data.get("as")
    }

def run_leak_test(label):
    print_header(f"DNS Leak Test - {label}")
    print(f"Timestamp: {datetime.utcnow().isoformat()}Z")

    try:
        dns_servers = test_bash_ws()
        if not dns_servers:
            print("No DNS servers reported from bash.ws backend.")
        else:
            print("\nDNS servers observed:")
            for i, s in enumerate(dns_servers, start=1):
                print(f"  [{i}] {s['ip']} "
                      f"- Country: {s['country']}, ASN: {s['asn']}, Provider: {s['provider']}")
    except Exception as e:
        print(f"Error while querying bash.ws DNS leak API: {e}")

    try:
        ext = test_ip_api()
        print("\nConnection context (external IP):")
        print(f"  IP: {ext['ip']}")
        print(f"  Country: {ext['country']}")
        print(f"  ISP: {ext['isp']}")
        print(f"  Org/ASN: {ext['org']} / {ext['asn']}")
    except Exception as e:
        print(f"Error while querying external IP API: {e}")

    print("\n(Record these results in your table as:")
    print("  - Condition:", label)
    print("  - DNS server IPs, country, ASN, provider")
    print("  - External IP + ISP/ASN for context )")

if __name__ == "__main__":
    print("DNS Leak Detection Prototype")
    print("Run this script once with VPN OFF and once with VPN ON.")
    print("You will manually compare the outputs.\n")

    mode = input("Enter test label (e.g., 'VPN OFF' or 'VPN ON'): ").strip() or "UNLABELED"
    run_leak_test(mode)
