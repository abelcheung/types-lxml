from __future__ import annotations

import sys

import pytest
from lxml.etree import LXML_VERSION
from lxml.html import HTMLParser, XHTMLParser

if sys.version_info >= (3, 11):
    from typing import reveal_type
else:
    from typing_extensions import reveal_type


@pytest.mark.skipif(
    LXML_VERSION < (6, 0), reason="decompress argument was added in lxml 6.0"
)
class TestDecompressArg:
    def test_html_parsers(self) -> None:
        reveal_type(HTMLParser(decompress=True))
        reveal_type(XHTMLParser(decompress=True))
