import asyncio

from rich.progress import Progress

from scanner.httpclient import HTTPClient
from scanner.diffing import is_reflected, extract_snippet
from scanner.context import detect_context
from scanner.logger import info, success
from scanner.batching import chunk_list


async def scan_url(

    url: str,
    injections: list,
    threads=10,
    rate_limit=0

):

    info(

        "Fetching baseline response"

    )

    client = HTTPClient(

        threads=threads,
        rate_limit=rate_limit

    )

    baseline = await client.fetch(

        url

    )

    findings = {}

    reported = set()

    # GOD MODE tracking
    vulnerable_params = set()

    batch_size = 50

    total_batches = (

        len(injections) + batch_size - 1

    ) // batch_size

    batch_number = 1

    async def test_one(

        param,
        injected_url,
        progress,
        task_id

    ):

        # ----------------------------
        # GOD MODE EARLY STOP
        # ----------------------------

        if param in vulnerable_params:

            progress.update(

                task_id,

                advance=1

            )

            return

        response = await client.fetch(

            injected_url

        )

        progress.update(

            task_id,

            advance=1

        )

        if is_reflected(

            baseline,
            response

        ):

            severity = detect_context(

                response

               
            )

            "REFXSS123"

            key = (

                param,
                severity

            )

            if key not in reported:

                reported.add(

                    key

                )

                vulnerable_params.add(

                    param

                )

                snippet = extract_snippet(

                    response

                )

                findings[param] = {

                   "payload_url": injected_url,

                   "severity": severity,

                   "snippet": snippet

                }  

    # ----------------------------
    # Batch Processing
    # ----------------------------

    for batch in chunk_list(

        injections,

        batch_size

    ):

        info(

            f"Batch {batch_number}/{total_batches}"

        )

        with Progress() as progress:

            task_id = progress.add_task(

                "[cyan]Scanning...",

                total=len(batch)

            )

            tasks = [

                test_one(

                    param,
                    inj,
                    progress,
                    task_id

                )

                for param, inj in batch

            ]

            await asyncio.gather(

                *tasks

            )

        batch_number += 1

    # ----------------------------
    # Print Findings AFTER Progress
    # ----------------------------

    for param, result in findings.items():

        success(

            f"{result['severity']} severity reflected XSS → {param}"

        )

        if result.get("snippet"):

            info(

                 f"Context: {result['snippet']}"

            )   


    await client.close()

    return findings

