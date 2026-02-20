import html
import urllib.parse


# ----------------------------
# Reflection Detection
# ----------------------------

def is_reflected(

    baseline: str,
    response: str,
    marker="REFXSS123"

):

    if not response:

        return False

    # decode HTML entities

    decoded = html.unescape(

        response

    )

    # decode URL encoding

    decoded = urllib.parse.unquote(

        decoded

    )

    # payload marker must exist

    if marker not in decoded:

        return False

    # prevent baseline false positives

    if baseline:

        base_decoded = html.unescape(

            baseline

        )

        base_decoded = urllib.parse.unquote(

            base_decoded

        )

        if marker in base_decoded:

            return False

    return True


# ----------------------------
# Reflection Snippet Extractor
# ----------------------------

def extract_snippet(

    response: str,
    marker="REFXSS123"

):

    if not response:

        return ""

    decoded = html.unescape(

        response

    )

    decoded = urllib.parse.unquote(

        decoded

    )

    index = decoded.find(

        marker

    )

    if index == -1:

        return ""

    # grab nearby context

    start = max(

        0,

        index - 40

    )

    end = index + 40

    snippet = decoded[

        start:end

    ]

    # clean output

    snippet = snippet.replace(

        "\n",

        " "

    )

    snippet = snippet.replace(

        "\r",

        " "

    )

    return snippet.strip()

