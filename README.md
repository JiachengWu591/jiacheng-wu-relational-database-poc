# Relational Database Basics in SQLite

I built this project to teach Python developers the fundamentals of SQL and relational databases. It's a hands-on walkthrough of basic CRUD operations (Create, Read, Update, Delete) using SQLite and SQLAlchemy, with two parallel teaching series: raw SQL first, then the same operations using SQLAlchemy's Core Expression API. The goal is to see *what* SQL looks like before learning *how* to abstract it in Python — so by the end you understand both the raw SQL and the Python API that builds it.

## Install & run

Install `mise` first (see [mise.sh](https://mise.jdx.dev)). Then from the repo root:

```bash
mise install                                                    # installs Python 3.12 and uv
mise run venv-create                                           # creates .venv
mise run inst                                                  # installs SQLAlchemy and prettytable
uv run python examples/01-crud-two-styles/s11_create_table.py  # run the first example
```

Start with `s11_create_table.py` — it's the simplest: just CREATE TABLE with no INSERT/SELECT/UPDATE/DELETE yet. Watch the output to see the table schema and understand what "creating a table" actually does before moving to the next script.

## What I learned

What struck me most is how a minimal set of scripts covers the most fundamental SQL operations — once you can run them, you can write SQL from scratch. The methodology here is different from textbook learning: instead of "read chapter, then do exercises," you run code first and then reverse-engineer it to understand *how* and *why*. That inquisitive approach stuck with me more than passive reading ever would. The hardest part to internalize was moving from "calling library functions" to "being fluent with them" — now I understand SQLAlchemy's layers well enough to pick the right tool for the problem.

---

JiachengWu
