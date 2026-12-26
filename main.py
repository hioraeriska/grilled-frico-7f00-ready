"""One-line grilled cheese entry: Parmesan-mayo frico crust."""

ENTRY = (
    "Mayo 5g + Parmesan 5g on each outer face of two 50g sourdough "
    "slices; fill 40g fontina, 35g Gruyère, 25g mozzarella (1:1), "
    "145°C 4min/side, 120°C if darkening, rest 60s—frico crust, "
    "long pull."
)


def check(text):
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    for token in ("145°C", "120°C", "1:1", "4min/side", "frico"):
        assert token in text, token
    # Consistency: 100g bread : 100g cheese = 1:1, crust fat both faces.
    assert 50 + 50 == 40 + 35 + 25
    assert "each outer face" in text
    return text


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(check(ENTRY))
