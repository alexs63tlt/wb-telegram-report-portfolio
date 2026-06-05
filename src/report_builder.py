from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ArticleStats:
    vendor_article: str
    order_count: int


def build_report(date: str, stats: list[ArticleStats]) -> str:
    non_zero = [item for item in stats if item.order_count > 0]
    if not non_zero:
        return f"Отчёт по заказам за {date}\n\nЗа вчера заказов не было."

    article_width = max(len(item.vendor_article) for item in non_zero)
    qty_width = max(len(str(item.order_count)) for item in non_zero)

    lines = [f"Отчёт по заказам за {date}", ""]
    for item in sorted(non_zero, key=lambda value: value.vendor_article):
        lines.append(
            f"{item.vendor_article.ljust(article_width)} - "
            f"{str(item.order_count).rjust(qty_width)}"
        )

    return "\n".join(lines)


def split_for_telegram(text: str, max_length: int = 3500) -> list[str]:
    if len(text) <= max_length:
        return [text]

    chunks: list[str] = []
    current: list[str] = []
    current_len = 0

    for line in text.splitlines():
        line_len = len(line) + (1 if current else 0)
        if current and current_len + line_len > max_length:
            chunks.append("\n".join(current))
            current = [line]
            current_len = len(line)
        else:
            current.append(line)
            current_len += line_len

    if current:
        chunks.append("\n".join(current))

    return chunks

