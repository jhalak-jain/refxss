import asyncio

from cli import run_cli

from scanner.logger import info

from scanner.payloads import load_payloads

from scanner.injector import generate_injections

from scanner.analyzer import scan_url

from scanner.exporter import export_json

from scanner.urlloader import load_urls


async def start_scan():

    # ----------------------------
    # CLI Arguments
    # ----------------------------

    args = run_cli()

    # ----------------------------
    # Load URLs
    # ----------------------------

    urls = load_urls(

        args.url,

        args.list

    )

    if not urls:

        info(

            "No valid URLs found."

        )

        return

    # ----------------------------
    # Load Payloads
    # ----------------------------

    payloads = load_payloads(

        args.payloads

    )

    # store ALL findings across URLs
    all_findings = []

    # ----------------------------
    # Scan Each URL
    # ----------------------------

    for url in urls:

        info(

            f"Scanning {url}"

        )

        injections = generate_injections(

            url,

            payloads[:10]   # safety limit (remove later)

        )

        if not injections:

            info(

                "No injectable parameters found."

            )

            continue

        info(

            f"Total injections: {len(injections)}"

        )

        findings = await scan_url(

            url,

            injections,

            threads=args.threads,

            rate_limit=args.rate_limit

        )

        info(

            f"Findings: {len(findings)}"

        )

        # ----------------------------
        # Merge Findings Safely
        # ----------------------------

        for param, result in findings.items():

            all_findings.append(

                {

                    "target": url,

                    "parameter": param,

                    "payload_url": result["payload_url"],

                    "severity": result["severity"]

                }

            )

    # ----------------------------
    # Export JSON Report
    # ----------------------------

    export_json(

        all_findings,

        args.json

    )


# ----------------------------
# Entry Point
# ----------------------------

if __name__ == "__main__":

    asyncio.run(

        start_scan()

    )

