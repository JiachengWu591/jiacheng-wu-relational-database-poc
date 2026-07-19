# -*- coding: utf-8 -*-

"""
Shared helpers for the example scripts.
=======================================

Why this file exists:
    Every example script wants to dump query results in a way that a human
    can actually read. Printing rows as raw tuples like
        (1, 'Alice', 30, 'alice@example.com')
    is fine for one or two columns, but quickly becomes hard to scan. The
    ``prettytable`` library renders rows as an ASCII table with column
    headers, which is much friendlier - especially for beginners who are
    still building a mental model of "rows and columns".

    Centralizing this helper means all example scripts produce visually
    consistent output, and each script stays focused on its CRUD topic
    instead of repeating boilerplate print loops.
"""

from prettytable import PrettyTable
from sqlalchemy import CursorResult

__all__ = ["print_table"]


def print_table(result: CursorResult, title: str = "") -> None:
    """Pretty-print a SQLAlchemy cursor result as an ASCII table.

    :param result: the object returned by ``connection.execute(select(...))``.
        It behaves like an iterator over rows and exposes ``.keys()`` for the
        column names. Note that it is *single-use*: once this helper iterates
        through it, the caller cannot read it again.
    :param title: optional human-readable label printed above the table so
        the reader knows which step they are looking at (e.g. "After insert",
        "Top 2 oldest"). Pass an empty string to skip the header line.
    """
    columns = list(result.keys())

    table = PrettyTable()
    table.field_names = columns
    table.align = "l"

    for row in result:
        table.add_row(list(row))

    if title:
        print(f"\n--- {title} ---")
    print(table)
