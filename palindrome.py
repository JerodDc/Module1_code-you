def is_palindrome(text):
    # Step 1: make all letters lowercase
    text = text.lower()

    # Step 2: build a new string with only letters and numbers
    normalized = ""
    for char in text:
        if char.isalnum():   # keep letters and numbers only
            normalized += char

    # Step 3: reverse the string
    reversed_text = ""
    for char in normalized:
        reversed_text = char + reversed_text

    # Step 4: compare the normalized string with its reverse
    if normalized == reversed_text:
        return True
    else:
        return False


# Examples
print(is_palindrome("Racecar"))                   # True
print(is_palindrome("A man a plan a canal Panama")) # True
print(is_palindrome("Hello"))                     # False
