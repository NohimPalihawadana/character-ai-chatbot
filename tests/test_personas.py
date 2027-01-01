import pytest

from chatbot.personas import PERSONAS, get_persona


def test_persona_catalog_is_not_empty():
    assert len(PERSONAS) > 0


@pytest.mark.parametrize("name", list(PERSONAS.keys()))
def test_each_persona_has_required_fields(name):
    persona = get_persona(name)

    assert "description" in persona
    assert "system_prompt" in persona
    assert persona["description"]
    assert persona["system_prompt"]


def test_get_persona_returns_correct_persona():
    persona = get_persona("Sherlock Holmes")

    assert persona["description"] == (
        "An analytical and observant consulting detective."
    )


def test_unknown_persona_raises_error():
    with pytest.raises(ValueError, match="Unknown persona"):
        get_persona("Unknown Character")