def detect_context(

    response: str,
    marker="REFXSS123"

):

    if not response:

        return "LOW"

    index = response.find(

        marker

    )

    if index == -1:

        return "LOW"

    # check surrounding window

    start = max(

        0,

        index - 120

    )

    end = index + 120

    window = response[

        start:end

    ].lower()

    # -------------------
    # JavaScript Context
    # -------------------

    if "<script" in window:

        return "CRITICAL"

    # -------------------
    # Attribute Context
    # -------------------

    if "=\"" in window or "='" in window:

        return "MEDIUM"

    # -------------------
    # HTML Encoded
    # -------------------

    if "&lt;" in window or "&gt;" in window:

        return "LOW"

    # -------------------
    # HTML body
    # -------------------

    if "<div" in window or "<p" in window:

        return "HIGH"

    return "LOW"

