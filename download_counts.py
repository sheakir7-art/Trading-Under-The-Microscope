"""Display download counts for the AScalper ZIPs on a public GitHub release."""
import argparse
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="GitHub OWNER/REPOSITORY")
    parser.add_argument("tag", nargs="?", default="ascalper-v1.0.0")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", args.repository):
        parser.error("repository must be OWNER/REPOSITORY")

    endpoint = f"https://api.github.com/repos/{args.repository}/releases/tags/{quote(args.tag, safe='')}"
    request = Request(endpoint, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Trading-Under-The-Microscope",
    })
    try:
        with urlopen(request, timeout=15) as response:
            release = json.load(response)
    except HTTPError as error:
        parser.exit(1, f"GitHub returned HTTP {error.code}. Check that the repository and release tag are public.\n")
    except (URLError, TimeoutError, ValueError) as error:
        parser.exit(1, f"Could not read GitHub release: {error}\n")

    for platform in ("NinjaTrader", "TradingView"):
        assets = [asset for asset in release["assets"]
                  if platform.lower() in asset["name"].lower() and asset["name"].lower().endswith(".zip")]
        if not assets:
            print(f"{platform}: no matching ZIP on {args.tag}")
        for asset in assets:
            print(f'{platform}: {asset["download_count"]:,} downloads ({asset["name"]})')


if __name__ == "__main__":
    main()
