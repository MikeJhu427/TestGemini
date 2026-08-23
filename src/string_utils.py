import re

def to_snake_case(text: str) -> str:
    """
    Converts a string from CamelCase (or PascalCase) to snake_case.

    Examples:
        - "CamelCase" -> "camel_case"
        - "HTTPRequest" -> "http_request"
        - "SingleWord" -> "single_word"
        - "already_snake_case" -> "already_snake_case"
        - "WithNumbers123" -> "with_numbers123"
        - "IDontKnow" -> "i_dont_know"
        - "MyURL" -> "my_url"
        - "FOOBar" -> "foo_bar"

    Args:
        text: The input string in CamelCase or similar format.

    Returns:
        The converted string in snake_case.
    """
    if not text:
        return ""
    # Insert an underscore before any uppercase letter that is followed by a lowercase letter
    # (e.g., CamelCase -> Camel_Case, HTTPRequest -> HTTP_Request)
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', text)
    # Insert an underscore before any uppercase letter that is preceded by a lowercase letter or a digit
    # (e.g., HTTP_Request -> HTTP_Request, MyURL -> My_URL, WithNumbers123 -> With_Numbers123)
    s2 = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.lower()

def is_valid_email(email: str) -> bool:
    """
    Validates if a string conforms to a standard email format.

    This function uses a regular expression to check for a common email pattern:
    `name@domain.tld`. It allows for various characters in the name and domain parts.

    Args:
        email: The string to validate as an email address.

    Returns:
        True if the string is a valid email format, False otherwise.
    """
    if not email:
        return False
    # A relatively robust regex for email validation.
    # It covers most common valid email formats without being overly strict
    # or overly permissive.
    # - ^[a-zA-Z0-9._%+-]+: Start with one or more alphanumeric, dot, underscore, percent, plus, or hyphen.
    # - @: Followed by an '@' symbol.
    # - [a-zA-Z0-9.-]+: Followed by one or more alphanumeric, dot, or hyphen for the domain name.
    # - \.: Followed by a dot.
    # - [a-zA-Z]{2,}$ : Ends with 2 or more letters for the top-level domain.
    email_regex = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    return bool(email_regex.match(email))

def mask_phone_number(phone: str) -> str:
    """
    Masks the middle 3 digits of a 10-digit phone number.

    If the input string is not exactly 10 digits or contains non-digit characters,
    it returns the original string unchanged.

    Args:
        phone: The 10-digit phone number string (e.g., "0912345678").

    Returns:
        The masked phone number (e.g., "0912***678") or the original string
        if it's not a valid 10-digit number.
    """
    if not isinstance(phone, str) or not phone.isdigit() or len(phone) != 10:
        return phone
    # Mask digits from index 4 to 6 (inclusive)
    return phone[:4] + "***" + phone[7:]
