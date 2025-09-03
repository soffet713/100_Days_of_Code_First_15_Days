def format_name(f_name, l_name):
    """Adding an explanation for this function. Takes in two names and converts them both
    to title format, then returns them both as a formatted string."""
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


formatted_name = format_name("AnGeLa", "YU")

length = len(formatted_name)



