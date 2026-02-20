from urllib.parse import (
    urlparse,
    parse_qs,
    urlencode,
    urlunparse
)

from scanner.logger import info


def extract_parameters(url: str):

    parsed = urlparse(url)

    params = parse_qs(
        parsed.query
    )

    return params


def build_injected_url(
    original_url: str,
    param: str,
    payload: str
):

    parsed = urlparse(
        original_url
    )

    query = parse_qs(
        parsed.query
    )

    # replace only one parameter
    query[param] = [payload]

    new_query = urlencode(
        query,
        doseq=True
    )

    injected = parsed._replace(
        query=new_query
    )

    return urlunparse(
        injected
    )


def generate_injections(
    url: str,
    payloads: list
):

    params = extract_parameters(
        url
    )

    if not params:

        info(
            "No GET parameters found."
        )

        return []

    injected_urls = []

    for param in params:

        info(
            f"Testing parameter: {param}"
        )

        for payload in payloads:

            injected_urls.append(

                (
                    param,
                    build_injected_url(
                        url,
                        param,
                        payload
                    )
                )

            )

    return injected_urls

