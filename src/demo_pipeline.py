from __future__ import annotations

import json
from pathlib import Path

from report_builder import ArticleStats, build_report


ROOT = Path(__file__).resolve().parents[1]


def load_demo_stats() -> list[ArticleStats]:
    data = json.loads((ROOT / "demo" / "mock_wb_analytics.json").read_text())
    return [
        ArticleStats(
            vendor_article=item["vendorArticle"],
            order_count=int(item["orderCount"]),
        )
        for item in data["items"]
    ]


def main() -> None:
    data = json.loads((ROOT / "demo" / "mock_wb_analytics.json").read_text())
    print(build_report(data["date"], load_demo_stats()))


if __name__ == "__main__":
    main()

