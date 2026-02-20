import os

from scanner.encoding import (
    generate_variants
)

from scanner.logger import info


MARKER = "REFXSS123"


def inject_marker(payload: str):

    if "alert" in payload:

        return payload.replace(
            "alert(1)",
            MARKER
        )

    return payload + MARKER


def load_file(path: str):

    payloads = []

    if not os.path.exists(path):

        return payloads

    with open(path, "r") as f:

        for line in f:

            line = line.strip()

            if line:

                payloads.append(line)

    return payloads


def load_payloads(custom=None):

    default_path = "payloads/default.txt"

    payloads = load_file(
        default_path
    )

    if custom:

        info(
            f"Loading custom payloads {custom}"
        )

        payloads += load_file(custom)

    final_payloads = []

    for payload in payloads:

        marked = inject_marker(
            payload
        )

        variants = generate_variants(
            marked
        )

        final_payloads.extend(
            variants
        )

    info(
        f"Total payload variants: {len(final_payloads)}"
    )

    return final_payloads

