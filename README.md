# refxss 🔥

**refxss** is a fast and accurate CLI tool for automated **Reflected Cross-Site Scripting (XSS) detection**.

Built for bug bounty hunters and penetration testers, refxss focuses only on reflected XSS using intelligent payload injection and response analysis.

No browser automation.

No unnecessary noise.

Just accurate findings.

---

## Features

- Async concurrent scanning
- Single and multiple URL scanning
- Context-aware severity analysis (HTML / Attribute / JavaScript)
- Reflection accuracy verification using payload markers
- HTML and URL decoded response matching
- Automatic payload encoding variants
- Professional progress display
- Early stop smart scanning
- JSON report export
- Custom payload list support
- Thread and rate limit control

---

## Installation

Clone repository
Move into project: cd refxss
Install dependencies: pip install -r requirements.txt



---

## Usage

### Scan Single URL


python main.py -u "https://example.com?id=1"



---

### Scan Multiple URLs

Create file:
urls.txt


Example:

https://example.com?id=1

https://example.com?search=test



Run:

python main.py -l urls.txt


---

### Export JSON Report

python main.py -u "https://example.com?id=1
" --json report.json


---

### Use Custom Payload List


python main.py -u URL --payloads payloads.txt


---

### Threads and Rate Limiting

python main.py -u URL --threads 20 --rate-limit 1


---

## Example Output
refxss starting ...

Total payload variants: 253
Scanning https://example.com?id=1

Fetching baseline response

Batch 1/1

Scanning...
████████████████████ 100%

[VULNERABLE] MEDIUM severity reflected XSS → id

Context:
... value="REFXSS123" autofocus ...

Findings: 1




---

## Requirements

Python 3.10+

Tested on:

- Kali Linux
- Ubuntu Linux

---

## Disclaimer

This tool is intended for educational and authorized security testing purposes only.

Do not scan targets without permission.

---

## License

MIT License.

---

## Author

Built for bug bounty workflows.

