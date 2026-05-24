
"""
    pretty-exception
    ~~~~~~~~~~~~~~~~

    Common exception ancestor to print pretty exception to use instead of
    Exception.

    :copyright: (c) 2013 Jeong YunWon
    :license: 2-clause BSD.
"""

import pkgutil

try:
    VERSION = pkgutil.get_data('prettyexc', 'version.txt').strip()
except Exception:
    VERSION = None

from .environment import Environment
from .core import PrettyException
from .patch import patch

__all__ = 'Environment', 'PrettyException', 'patch'
