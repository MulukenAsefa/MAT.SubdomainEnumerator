# Python Subdomain Enumerator

The Python Subdomain Enumerator is a reconnaissance tool designed to identify active subdomains associated with a target domain. It works by validating common subdomains against HTTP and HTTPS services, helping security analysts understand the exposed web attack surface of an organization.
This demonstrates practical cybersecurity concepts such as reconnaissance, OSINT techniques, and automation using Python.

## Objectives
- Understand the role of subdomain enumeration in penetration testing
- Automate reconnaissance tasks using Python
- Apply ethical and responsible security testing practices

## How the Tool Works
1. The user provides a target domain (e.g., example.com).
2. The tool appends common subdomain names from a wordlist.
3. Each generated subdomain is tested over HTTP and HTTPS.
4. Reachable subdomains are displayed directly in the terminal.
5. Subdomains that do not expose web services are ignored.

> Note: This tool checks **web availability**, not DNS-only existence.


## Requirements
- Python 3.x
- `requests` library

Install dependency:
```bash
pip install requests
Disclaimer
```

This tool is intended for educational purposes only.
Use it only on systems you own or have explicit permission to test.
The author is not responsible for any misuse of this tool.
