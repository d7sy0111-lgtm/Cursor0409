"""2026 FIFA World Cup 出場国データと抽選ロジック。"""

from __future__ import annotations

import secrets

# 2026 北米大会の出場国（48チーム）。FIFA / 各メディアの確定リストに基づく。
TEAMS_JA: tuple[str, ...] = (
    "アメリカ合衆国",
    "カナダ",
    "メキシコ",
    "オーストラリア",
    "イラン",
    "イラク",
    "日本",
    "ヨルダン",
    "韓国",
    "カタール",
    "サウジアラビア",
    "ウズベキスタン",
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
    "キュラソー",
    "ハイチ",
    "パナマ",
    "アルゼンチン",
    "ブラジル",
    "コロンビア",
    "エクアドル",
    "パラグアイ",
    "ウルグアイ",
    "ニュージーランド",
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
