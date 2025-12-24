import requests

def check_subdomain(subdomain):
    url = f"http://{subdomain}"
    try:
        response = requests.get(url, timeout=3)
        return response.status_code
    except requests.exceptions.RequestException:
        return None


def main():
    print("=" * 50)
    print("     PYTHON SUBDOMAIN ENUMERATOR")
    print("=" * 50)

    domain = input("Enter domain (example.com): ").strip()

    try:
        with open("subdomains.txt", "r") as file:
            subdomains = file.read().splitlines()
    except FileNotFoundError:
        print("subdomains.txt not found.")
        return

    print("\nStarting subdomain enumeration...\n")

    for sub in subdomains:
        full_domain = f"{sub}.{domain}"
        status = check_subdomain(full_domain)

        if status:
            print(f"[+] Found: {full_domain} (Status: {status})")

    print("\nEnumeration completed.")


if __name__ == "__main__":
    main()
