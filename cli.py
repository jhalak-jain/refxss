import argparse

from scanner.logger import info, warning


def run_cli():

    parser = argparse.ArgumentParser(

        prog="refxss",

        description="refxss - Automated Reflected XSS Scanner"

    )

    # ----------------------------
    # TARGET INPUT
    # ----------------------------

    parser.add_argument(

        "-u",
        "--url",

        help="Single target URL"

    )

    parser.add_argument(

        "-l",
        "--list",

        help="File containing multiple URLs"

    )

    # ----------------------------
    # PAYLOADS
    # ----------------------------

    parser.add_argument(

        "--payloads",

        help="Custom payload file"

    )

    # ----------------------------
    # PERFORMANCE
    # ----------------------------

    parser.add_argument(

        "--threads",

        type=int,

        default=10,

        help="Concurrent requests (default: 10)"

    )

    parser.add_argument(

        "--rate-limit",

        type=float,

        default=0,

        help="Delay between requests in seconds"

    )

    # ----------------------------
    # OUTPUT OPTIONS
    # ----------------------------

    parser.add_argument(

        "--only-reflected",

        action="store_true",

        help="Show only reflected findings"

    )

    parser.add_argument(

        "--json",

        help="Export findings to JSON file"

    )

    # ----------------------------
    # SSL OPTIONS
    # ----------------------------

    parser.add_argument(

        "--insecure",

        action="store_true",

        help="Disable SSL verification"

    )

    # ----------------------------
    # PARSE
    # ----------------------------

    args = parser.parse_args()

    # ----------------------------
    # VALIDATION
    # ----------------------------

    if not args.url and not args.list:

        warning(

            "You must provide -u or -l"

        )

        parser.print_help()

        exit(1)

    info("refxss starting...")

    return args

