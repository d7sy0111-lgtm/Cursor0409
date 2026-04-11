#!/usr/bin/env python3
"""2026 FIFA World Cup 出場48カ国からランダムに抽選する CLI。"""

from __future__ import annotations

import argparse
import sys

from worldcup_teams import TEAMS_JA, draw_unique


def main() -> int:
    p = argparse.ArgumentParser(
        description="2026 FIFA World Cup 出場国からくじ引き（暗号論的乱数）"
    )
    p.add_argument(
        "-n",
        "--count",
        type=int,
        default=1,
        metavar="N",
        help="一度に引く国数（重複なし、既定: 1）",
    )
    p.add_argument(
        "-l",
        "--list",
        action="store_true",
        help="48カ国を一覧表示して終了",
    )
    args = p.parse_args()

    if args.list:
        for i, name in enumerate(TEAMS_JA, start=1):
            print(f"{i:2}. {name}")
        return 0

    try:
        picks = draw_unique(args.count)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2

    for name in picks:
        print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
