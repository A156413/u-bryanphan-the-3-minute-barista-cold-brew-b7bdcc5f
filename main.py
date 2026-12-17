"""Print one cold brew concentrate formula (<=180 characters)."""

RECIPE = (
    "100g coarse (sea-salt) coffee + 1000g cold filtered water; "
    "stir in jar, cover 16h room temp; strain, don't squeeze; "
    "dilute 1:2. Secret: cold water only: never hot, no bitterness."
)

if __name__ == "__main__":
    assert len(RECIPE) <= 180, len(RECIPE)
    print(RECIPE)
