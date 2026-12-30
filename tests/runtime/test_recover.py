from __future__ import annotations

import io
import sys

import pytest
from lxml import objectify
from lxml.etree import (
    XML,
    ElementTree,
    XMLParser,
    _Element as _Element,
    fromstring,
    fromstringlist,
    parse,
)
from lxml.objectify import ObjectifiedElement as ObjectifiedElement

if sys.version_info >= (3, 11):
    from typing import reveal_type
else:
    from typing_extensions import reveal_type

# A recovering parser produces no root element for input without any element,
# and still returns the root of broken or valid input.
_inputs = pytest.mark.parametrize(
    "text",
    [b"   ", b"not XML", b"<a><b></a>", b"<a/>"],
    ids=["whitespace", "not-xml", "broken", "valid"],
)


class TestRecoverParser:
    @_inputs
    def test_from_string(self, text: bytes) -> None:
        parser = XMLParser(recover=True)
        reveal_type(fromstring(text, parser))
        reveal_type(XML(text, parser))
        reveal_type(fromstringlist([text], parser))

    @_inputs
    def test_feed(self, text: bytes) -> None:
        parser = XMLParser(recover=True)
        parser.feed(text)
        reveal_type(parser.close())

    @_inputs
    def test_tree(self, text: bytes) -> None:
        parser = XMLParser(recover=True)
        reveal_type(parse(io.BytesIO(text), parser).getroot())
        reveal_type(ElementTree(file=io.BytesIO(text), parser=parser).getroot())
        tree = ElementTree(XML(b"<doc/>"))
        reveal_type(tree.parse(io.BytesIO(text), parser))

    @_inputs
    def test_objectify_parser(self, text: bytes) -> None:
        parser = objectify.makeparser(recover=True)
        reveal_type(fromstring(text, parser))
        reveal_type(parse(io.BytesIO(text), parser).getroot())

    def test_no_root(self) -> None:
        parser = XMLParser(recover=True)
        assert fromstring(b"not XML", parser) is None
        assert parse(io.BytesIO(b"not XML"), parser).getroot() is None
