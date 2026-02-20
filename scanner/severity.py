from scanner.payloads import MARKER


def detect_context(
    response: str
):

    if not response:

        return "NONE"

    lower = response.lower()

    # HIGH risk
    if "<script" in lower and MARKER in lower:

        return "HIGH"

    # attribute injection
    if f'"{MARKER}' in response or f"'{MARKER}" in response:

        return "MEDIUM"

    # reflected text
    if MARKER in response:

        return "LOW"

    return "NONE"

