# -*- coding: utf-8 -*-

"""
Shared helpers for the example scripts.
=======================================

Re-exports ``print_table`` from the ``jiacheng_wu_relational_database_poc``
package so every example script can keep writing ``from utils import
print_table`` without depending on the package's import path directly.
"""

from jiacheng_wu_relational_database_poc import print_table

__all__ = ["print_table"]
