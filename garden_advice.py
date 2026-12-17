"""
Garden Advice Program

Determines gardening advice based on a user-entered season and plant type.
"""

# Advice stored in dictionaries for multiple plants and seasons
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.\n",
    "winter": "Protect your plants from frost with covers.\n",
}

PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}


def get_season_advice(season):
    """Return gardening advice based on the given season."""
    return SEASON_ADVICE.get(season, "No advice for this season.\n")


def get_plant_advice(plant_type):
    """Return gardening advice based on the given plant type."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def generate_advice(season, plant_type):
    """Generate complete gardening advice for the given season and plant."""
    advice = ""
    advice += get_season_advice(season)
    advice += get_plant_advice(plant_type)
    return advice


def main():
    """Run the program, prompting the user for season and plant type."""
    season = input("Enter the season (summer/winter): ").strip().lower()
    plant_type = input("Enter the plant type (flower/vegetable): ").strip().lower()
    print(generate_advice(season, plant_type))


if __name__ == "__main__":
    main()

# TODO: Examples of possible features to add:
# - Recommend plants based on the entered season.
