#!/usr/bin/env python3
"""2026 ワールドカップ出場国くじ — Flask ウェブアプリ。"""

from __future__ import annotations

import os

from flask import Flask, flash, redirect, render_template, request, url_for

from worldcup_teams import TEAMS_JA, draw_unique

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-change-in-production")


@app.get("/")
def index():
    return render_template(
        "index.html",
        teams=TEAMS_JA,
        team_count=len(TEAMS_JA),
    )


@app.post("/draw")
def draw():
    raw = request.form.get("count", "1").strip()
    try:
        n = int(raw)
    except ValueError:
        flash("人数は整数で入力してください。", "error")
        return redirect(url_for("index"))
    try:
        picks = draw_unique(n)
    except ValueError as e:
        flash(str(e), "error")
        return redirect(url_for("index"))
    return render_template(
        "index.html",
        teams=TEAMS_JA,
        team_count=len(TEAMS_JA),
        picks=picks,
        count=n,
    )


def main() -> None:
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG") == "1")


if __name__ == "__main__":
    main()
