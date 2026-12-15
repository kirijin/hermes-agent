"""Invariant: inline backgrounding is caught with or without trailing whitespace.

``cmd1 & cmd2`` backgrounds only cmd1; the guard must catch it whether or not
whitespace follows the ampersand, while ``&&`` chains and URL ampersands stay
legitimate.
"""

from tools.terminal_tool_guards import (
    _INLINE_BACKGROUND_AMP_RE,
    _TRAILING_BACKGROUND_AMP_RE,
)


def test_inline_amp_with_space_caught():
    assert _INLINE_BACKGROUND_AMP_RE.search("sleep 5 & next-step")


def test_inline_amp_without_trailing_space_caught():
    assert _INLINE_BACKGROUND_AMP_RE.search("sleep 5 &next-step")


def test_double_amp_not_flagged():
    assert _INLINE_BACKGROUND_AMP_RE.search("grep a && grep b") is None


def test_url_amp_not_flagged():
    assert _INLINE_BACKGROUND_AMP_RE.search("curl 'https://x/api?a=1&b=2'") is None


def test_trailing_amp_still_caught():
    assert _TRAILING_BACKGROUND_AMP_RE.search("sleep 5 &")


def test_trailing_amp_with_comment_caught():
    assert _TRAILING_BACKGROUND_AMP_RE.search("sleep 5 & # warm the cache")


def test_plain_command_not_flagged():
    assert _TRAILING_BACKGROUND_AMP_RE.search("sleep 5") is None
