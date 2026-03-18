#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
from customer_value.cleaning import clean_transactions
from customer_value.clv import fit_bgnbd_gamma_gamma
from customer_value.io import read_transactions


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--months", type=int, default=12)
    args = parser.parse_args()
    tx = clean_transactions(read_transactions(args.input))
    result = fit_bgnbd_gamma_gamma(tx, months=args.months)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    result.customers.to_csv(out, index=False)
    print(out)


if __name__ == "__main__":
    main()
