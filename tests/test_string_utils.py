import pytest
from src.string_utils import to_snake_case, is_valid_email

# --- Tests for to_snake_case ---

def test_to_snake_case_happy_path() -> None:
    """
    測試 to_snake_case 函式在正常情況下的轉換。
    """
    assert to_snake_case("HelloWorld") == "hello_world"
    assert to_snake_case("helloWorld") == "hello_world"
    assert to_snake_case("hello_world") == "hello_world"
    assert to_snake_case("Hello_World") == "hello_world"
    assert to_snake_case("HTTPResponse") == "http_response"
    assert to_snake_case("MyHTTPRequest") == "my_http_request"
    assert to_snake_case("with space") == "with_space"
    assert to_snake_case("Another String With Spaces") == "another_string_with_spaces"
    assert to_snake_case("already-kebab-case") == "already_kebab_case"
    assert to_snake_case("Some_Mixed-Case String") == "some_mixed_case_string"
    assert to_snake_case("IDontKnow") == "i_dont_know"
    assert to_snake_case("APIKey") == "api_key"
    assert to_snake_case("JSONData") == "json_data"

def test_to_snake_case_edge_cases() -> None:
    """
    測試 to_snake_case 函式在邊界條件下的轉換。
    """
    assert to_snake_case("singleword") == "singleword"
    assert to_snake_case("SingleWord") == "single_word"
    assert to_snake_case("A") == "a"
    assert to_snake_case("a") == "a"
    assert to_snake_case("  leading and trailing spaces  ") == "leading_and_trailing_spaces"
    assert to_snake_case("multiple   spaces") == "multiple_spaces"
    assert to_snake_case("with-hyphens-and spaces") == "with_hyphens_and_spaces"
    assert to_snake_case("ALLCAPS") == "allcaps"
    assert to_snake_case("ALLCAPSWord") == "allcaps_word"
    assert to_snake_case("ALLCAPS_WORD") == "allcaps_word"
    assert to_snake_case("123Test") == "123_test"
    assert to_snake_case("test123Word") == "test123_word"

def test_to_snake_case_invalid_input() -> None:
    """
    測試 to_snake_case 函式處理無效輸入時是否拋出預期例外。
    """
    with pytest.raises(TypeError, match="輸入必須是字串。"):
        to_snake_case(123)  # type: ignore
    with pytest.raises(TypeError, match="輸入必須是字串。"):
        to_snake_case(None) # type: ignore
    with pytest.raises(ValueError, match="輸入字串不能為空。"):
        to_snake_case("")

# --- Tests for is_valid_email ---

def test_is_valid_email_happy_path() -> None:
    """
    測試 is_valid_email 函式在正常情況下判斷有效 Email。
    """
    assert is_valid_email("test@example.com") is True
    assert is_valid_email("john.doe@sub.domain.co.uk") is True
    assert is_valid_email("user+tag@example.com") is True
    assert is_valid_email("12345@domain.net") is True
    assert is_valid_email("a@b.co") is True
    assert is_valid_email("firstname.lastname@example.com") is True
    assert is_valid_email("email@subdomain.example.com") is True
    assert is_valid_email("email@example-domain.com") is True
    assert is_valid_email("email@example.co.jp") is True
    assert is_valid_email("email@123.com") is True
    assert is_valid_email("email_name@domain.com") is True
    assert is_valid_email("email%name@domain.com") is True

def test_is_valid_email_invalid_cases() -> None:
    """
    測試 is_valid_email 函式在異常情況下判斷無效 Email。
    """
    assert is_valid_email("invalid-email") is False  # 缺少 @ 符號
    assert is_valid_email("user@.com") is False      # 網域名稱開頭為點號
    assert is_valid_email("user@domain..com") is False # 網域名稱包含連續點號
    assert is_valid_email("user@domain") is False    # 缺少頂級域名 (TLD)
    assert is_valid_email("user@domain.c") is False  # TLD 過短 (至少 2 個字母)
    assert is_valid_email("@example.com") is False   # 缺少使用者名稱
    assert is_valid_email("user@example.com.") is False # 網域名稱結尾為點號
    assert is_valid_email("user@example_domain.com") is False # 網域名稱包含底線 (不符合嚴謹標準)
    assert is_valid_email("user@-example.com") is False # 網域名稱開頭為連字號
    assert is_valid_email("user@example-.com") is False # 網域名稱部分結尾為連字號
    assert is_valid_email("user@example.123") is False # TLD 必須是字母
    assert is_valid_email("user@example.com@") is False # 多個 @ 符號
    assert is_valid_email("user..name@example.com") is False # 使用者名稱包含連續點號
    assert is_valid_email(".username@example.com") is False # 使用者名稱開頭為點號
    assert is_valid_email("username.@example.com") is False # 使用者名稱結尾為點號
    assert is_valid_email("user@domain.com ") is False # 包含尾隨空白
    assert is_valid_email(" user@domain.com") is False # 包含開頭空白
    assert is_valid_email("user@domain.c0m") is False # TLD 包含數字

def test_is_valid_email_invalid_input() -> None:
    """
    測試 is_valid_email 函式處理無效輸入時是否拋出預期例外。
    """
    with pytest.raises(TypeError, match="輸入必須是字串。"):
        is_valid_email(123)  # type: ignore
    with pytest.raises(TypeError, match="輸入必須是字串。"):
        is_valid_email(None) # type: ignore
    with pytest.raises(ValueError, match="輸入字串不能為空。"):
        is_valid_email("")
