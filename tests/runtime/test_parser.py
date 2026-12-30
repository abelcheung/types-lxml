from __future__ import annotations

import sys

import pytest
from lxml.etree import (
    LXML_VERSION,
    ETCompatXMLParser,
    HTMLParser,
    HTMLPullParser,
    XMLParser,
    XMLPullParser,
    _Element as _Element,
)
from lxml.objectify import ObjectifiedElement as ObjectifiedElement, makeparser

if sys.version_info >= (3, 11):
    from typing import reveal_type
else:
    from typing_extensions import reveal_type


@pytest.mark.skipif(
    LXML_VERSION < (6, 0), reason="decompress argument was added in lxml 6.0"
)
class TestDecompressArg:
    def test_etree_parsers(self) -> None:
        reveal_type(XMLParser(decompress=True))
        reveal_type(HTMLParser(decompress=True))
        reveal_type(XMLPullParser(decompress=True))
        reveal_type(HTMLPullParser(decompress=True))
        reveal_type(ETCompatXMLParser(decompress=True))

    def test_objectify_parser(self) -> None:
        reveal_type(makeparser(decompress=True))
