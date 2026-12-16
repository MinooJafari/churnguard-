import pytest
from text_cleaner import clean_text


def test_cleans_spaces_and_case():
    assert clean_text("  Hello   WORLD ") == "hello world"


def test_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        clean_text("   ")


def test_non_string_raises_type_error():
    with pytest.raises(TypeError):
        clean_text(123)