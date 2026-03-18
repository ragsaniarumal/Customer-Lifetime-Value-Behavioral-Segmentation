#!/usr/bin/env python3
from __future__ import annotations

import argparse
from io import BytesIO
from pathlib import Path
import zipfile
import requests

URL = "https://archive.ics.uci.edu/static/public/502/online%2Bretail%2Bii.zip"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="data/raw")
    args = parser.parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    response = requests.get(URL, timeout=120)
    response.raise_for_status()
    with zipfile.ZipFile(BytesIO(response.content)) as zf:
        names = [n for n in zf.namelist() if n.lower().endswith((".xlsx", ".xls"))]
        if not names:
            raise RuntimeError("No Excel file found in UCI archive")
        for name in names:
            target = out / Path(name).name
            target.write_bytes(zf.read(name))
            print(target)


if __name__ == "__main__":
    main()
