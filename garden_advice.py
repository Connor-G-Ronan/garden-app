"""
Garden Advice Application.

Provides gardening tips and advice based on the month and season.
"""

# TODO: Refactor the repetitive conditional logic into reusable functions.
# TODO: Add docstrings and comments to explain what each function does.
# TODO: Replace the hardcoded lists of months with a cleaner dictionary mapping.
# TODO: Add input validation to handle invalid months and hemispheres gracefully.

month = input("Enter the month (e.g., January): ").strip().lower()
hemisphere = input("Enter your hemisphere (northern/southern): ").strip().lower()

if hemisphere == "northern":
    if month in ["december", "january", "february"]:
        print("It is winter. Protect plants from frost.")
    elif month in ["march", "april", "may"]:
        print("It is spring. Great time to plant seeds.")
    elif month in ["june", "july", "august"]:
        print("It is summer. Water plants regularly.")
    elif month in ["september", "october", "november"]:
        print("It is autumn. Clear fallen leaves and prepare soil.")
    else:
        print("Invalid month.")
elif hemisphere == "southern":
    if month in ["december", "january", "february"]:
        print("It is summer. Water plants regularly.")
    elif month in ["march", "april", "may"]:
        print("It is autumn. Clear fallen leaves and prepare soil.")
    elif month in ["june", "july", "august"]:
        print("It is winter. Protect plants from frost.")
    elif month in ["september", "october", "november"]:
        print("It is spring. Great time to plant seeds.")
    else:
        print("Invalid month.")
else:
    print("Invalid hemisphere. Please enter 'northern' or 'southern'.")
