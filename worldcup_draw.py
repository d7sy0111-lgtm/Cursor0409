#!/usr/bin/env python3
"""2026 FIFA World Cup 出場48カ国からランダムに抽選する CLI。"""

from __future__ import annotations

import argparse
import secrets
import sys

# 2026 北米大会の出場国（48チーム）。FIFA / 各メディアの確定リストに基づく。
TEAMS_JA: tuple[str, ...] = (
    # 共同開催
    "アメリカ合衆国",
    "カナダ",
    "メキシコ",
    # AFC
    "オーストラリア",
    "イラン",
    "イラク",
    "日本",
    "ヨルダン",
    "韓国",
    "カタール",
    "サウジアラビア",
    "ウズベキスタン",
    # CAF
    "アルジェリア",
    "カーボベルデ",
    "コンゴ民主共和国",
    "コートジボワール",
    "エジプト",
    "ガーナ",
    "モロッコ",
    "セネガル",
    "南アフリカ",
    "チュニジア",
    # CONCACAF（ホスト除く）
    "キュラソー",
    "ハイチ",
    "パナマ",
    # CONMEBOL
    "アルゼンチン",
    "ブラジル",
    "コロンビア",
    "エクアドル",
    "パラグアイ",
    "ウルグアイ",
    # OFC
    "ニュージーランド",
    # UEFA
    "オーストリア",
    "ベルギー",
    "ボスニア・ヘルツェゴビナ",
    "クロアチア",
    "チェコ",
    "イングランド",
    "フランス",
    "ドイツ",
    "オランダ",
    "ノルウェー",
    "ポルトガル",
    "スコットランド",
    "スペイン",
    "スウェーデン",
    "スイス",
    "トルコ",
)


def draw_unique(n: int) -> list[str]:
    if n < 1:
        raise ValueError("n は 1 以上である必要があります")
    if n > len(TEAMS_JA):
        raise ValueError(f"重複なしで引けるのは最大 {len(TEAMS_JA)} カ国までです")
    indices = list(range(len(TEAMS_JA)))
    out: list[str] = []
    for _ in range(n):
        j = secrets.randbelow(len(indices))
        i = indices.pop(j)
        out.append(TEAMS_JA[i])
    return out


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
