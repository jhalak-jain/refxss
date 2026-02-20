import json

from scanner.logger import info


def export_json(

    findings,

    output_file

):

    if not output_file:

        return

    with open(

        output_file,

        "w"

    ) as f:

        json.dump(

            findings,

            f,

            indent=4

        )

    info(

        f"JSON report saved → {output_file}"

    )

