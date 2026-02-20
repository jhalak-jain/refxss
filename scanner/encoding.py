import urllib.parse
import html


def url_encode(payload: str):

    return urllib.parse.quote(payload)


def double_url_encode(payload: str):

    first = urllib.parse.quote(payload)

    return urllib.parse.quote(first)


def html_encode(payload: str):

    return html.escape(payload)


def generate_variants(payload: str):

    variants = set()

    variants.add(payload)

    variants.add(
        url_encode(payload)
    )

    variants.add(
        double_url_encode(payload)
    )

    variants.add(
        html_encode(payload)
    )

    return list(variants)

