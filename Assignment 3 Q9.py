import re

# I. Extract all email addresses from text
def extract_emails(text):
    """
    Extracts all email addresses from the given text using regex.
    """
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)


# II. Validate a date in the format YYYY-MM-DD
def validate_date(date_str):
    """
    Validates if the string matches YYYY-MM-DD format.
    """
    pattern = r'^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$'
    return bool(re.match(pattern, date_str))


# III. Replace all occurrences of a word with another word
def replace_word(text, old_word, new_word):
    """
    Replaces all occurrences of old_word with new_word in the given text.
    """
    pattern = rf'\b{old_word}\b'   # \b ensures whole word matching
    return re.sub(pattern, new_word, text)


# IV. Split string by all non-alphanumeric characters
def split_non_alphanumeric(text):
    """
    Splits the string by any character that is not a letter or digit.
    """
    return re.split(r'[^a-zA-Z0-9]+', text)


# ---------------- Example Usage ----------------
sample_text = "Contact us at support@example.com or admin@mail.org."
emails = extract_emails(sample_text)
print("Extracted emails:", emails)

print("Date validation:")
print("2025-09-12 ->", validate_date("2025-09-12"))   # Valid
print("25-09-12   ->", validate_date("25-09-12"))     # Invalid

text = "Python is great. I love Python programming!"
replaced_text = replace_word(text, "Python", "Java")
print("Replaced text:", replaced_text)

split_text = split_non_alphanumeric("Hello, world! 123_test")
print("Split result:", split_text)