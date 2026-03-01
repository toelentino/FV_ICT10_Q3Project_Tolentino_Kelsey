"""
ICT 10 Intramurals - Python logic (Skills Test & Seatwork 2).
Conditionals and loops follow rubric: clear, logical, all cases handled.
PEP 8 style; meaningful names; concise comments.
"""

# Skills Test: Account verification (conditionals)

def verify_account(username, password):
    """
    Validate username and password.
    Returns a list of errors if rules are not met.
    """
    errors = []  # List to store all validation errors

    # Check if username meets minimum length requirement
    if len(username) < 7:
        errors.append("Username must be at least 7 letters.")

    # Check if password meets minimum length requirement
    if len(password) < 7:
        errors.append("Password must be at least 7 letters.")

    # Check if password contains at least one alphabet letter
    if not any(ch.isalpha() for ch in password):
        errors.append("Password must contain at least ONE LETTER.")

    # Check if password contains at least one digit
    if not any(ch.isdigit() for ch in password):
        errors.append("Password must contain at least ONE NUMBER.")

    return errors  # Return all collected errors (empty if valid)


# Seatwork 2: Team checker (nested conditionals)

def check_team(registration, medical, grade_level, section):
    """
    Determine eligibility and team assignment.
    Returns (success, message, team).
    """

    # Must complete online registration first
    if registration != "yes":
        return False, "Please complete your online registration.", None

    # Must have medical clearance
    if medical != "yes":
        return False, "Please secure your medical clearance.", None

    # Only Grades 7–10 are allowed
    if grade_level not in ["7", "8", "9", "10"]:
        return False, "Only Grades 7–10 can join.", None

    team = None  # Variable to store assigned team

    # Determine team based on grade level and section
    if grade_level == "7":
        if section == "Emerald":
            team = "Blue Bears"
        elif section == "Ruby":
            team = "Red Bulldogs"
        elif section == "Sapphire":
            team = "Yellow Tigers"
        elif section in ("Topaz", "Jade"):
            team = "Green Hornets"

    elif grade_level == "8":
        if section == "Emerald":
            team = "Yellow Tigers"
        elif section == "Ruby":
            team = "Blue Bears"
        elif section == "Sapphire":
            team = "Green Hornets"
        elif section == "Topaz":
            team = "Red Bulldogs"
        elif section == "Jade":
            team = "Blue Bears"

    elif grade_level == "9":
        if section == "Emerald":
            team = "Green Hornets"
        elif section == "Ruby":
            team = "Yellow Tigers"
        elif section == "Sapphire":
            team = "Red Bulldogs"
        elif section in ("Topaz", "Jade"):
            team = "Blue Bears"

    elif grade_level == "10":
        if section == "Emerald":
            team = "Red Bulldogs"
        elif section == "Ruby":
            team = "Green Hornets"
        elif section == "Sapphire":
            team = "Blue Bears"
        elif section in ("Topaz", "Jade"):
            team = "Yellow Tigers"

    # If a valid team was assigned, return success
    if team:
        return True, f"You are part of the {team}.", team

    # If no team matched, return invalid case
    return False, "Invalid grade or section.", None


# List of players using Python loops 

# Constant list storing all player names
PLAYER_NAMES = [
    'Balagat', 'Bernardo', 'Caguiron', 'Calida', 'Chan', 'Cruz', 'David',
    'De Guzman, U.', 'De Guzman, N.', 'Francisco', 'Kaur', 'Laconsay', 'Lepasana', 'Lopez',
    'Lucman', 'Malapitan', 'Manahan', 'Manuel', 'Mendoza', 'Palafox',
    'Ramirez', 'Reynoso', 'Santos, C.', 'Santos, R.', 'Tolentino', 'Toribio', 'Valdez'
]


def get_players_list_html():
    """
    Build a numbered string list of players.
    Uses enumerate for automatic numbering.
    """
    lines = []  # List to store formatted player names

    # Loop through each name with automatic numbering starting at 1
    for i, name in enumerate(PLAYER_NAMES, start=1):
        lines.append(f"{i}. {name}")  # Format: "1. Name"

    return "\n".join(lines)  # Combine all lines into one string