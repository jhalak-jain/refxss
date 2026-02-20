import os

from scanner.logger import info, warning


def load_urls(

    single_url,

    list_file

):

    urls = []

    if single_url:

        urls.append(

            single_url.strip()

        )

    if list_file:

        if not os.path.exists(

            list_file

        ):

            warning(

                f"URL list not found → {list_file}"

            )

            return urls

        info(

            f"Loading URL list → {list_file}"

        )

        with open(

            list_file

        ) as f:

            for line in f:

                line = line.strip()

                if line:

                    urls.append(

                        line

                    )

    return urls

