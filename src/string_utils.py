import re

def to_snake_case(text: str) -> str:
    """
    將駝峰式 (CamelCase)、PascalCase 或含空格的字串轉換為蛇形命名法 (snake_case)。

    此函式能正確處理連續大寫字母（如 HTTPResponse -> http_response）
    及避免因空格或特殊符號產生多餘的底線。

    Args:
        text (str): 待轉換的輸入字串。

    Returns:
        str: 轉換後的蛇形命名法字串。

    Raises:
        TypeError: 如果輸入不是字串。
        ValueError: 如果輸入字串為空。
    """
    if not isinstance(text, str):
        raise TypeError("輸入必須是字串。")
    if not text:
        raise ValueError("輸入字串不能為空。")

    s = text
    # 1. 處理連續大寫字母組，例如 HTTPResponse -> HTTP_Response
    s = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1_\2', s)
    # 2. 處理小寫/數字後接大寫字母，例如 MyName -> My_Name, MyHTTP_Request -> My_HTTP_Request
    s = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s)
    # 3. 轉換為小寫
    s = s.lower()
    # 4. 將空格、連字號替換為底線
    s = re.sub(r'[\s-]+', '_', s)
    # 5. 移除重複的底線
    s = re.sub(r'_+', '_', s)
    # 6. 移除開頭和結尾的底線
    s = s.strip('_')

    return s

def is_valid_email(email: str) -> bool:
    """
    檢查給定的字串是否為有效的電子郵件地址。

    使用更嚴謹標準的 Email 正則表達式，嚴格排除無效網域名稱、
    連續點號、使用者名稱或網域名稱首尾點號、無 @ 符號等非標準 Email。

    Args:
        email (str): 待檢查的電子郵件地址字串。

    Returns:
        bool: 如果是有效的電子郵件地址則回傳 True，否則回傳 False。

    Raises:
        TypeError: 如果輸入不是字串。
        ValueError: 如果輸入字串為空。
    """
    if not isinstance(email, str):
        raise TypeError("輸入必須是字串。")
    if not email:
        raise ValueError("輸入字串不能為空。")

    # 嚴謹的 Email 正規表達式，參考 RFC 5322 的實用型標準
    # 使用者名稱部分：
    #   - 必須以字母或數字開頭
    #   - 允許字母、數字、點、底線、百分比、加號、連字號
    #   - 不允許連續的特殊符號 (如 ..)
    #   - 不允許特殊符號在開頭或結尾
    # 網域名稱部分：
    #   - 允許字母、數字、點、連字號
    #   - 不允許連字號在開頭或結尾
    #   - 不允許連續的點號
    # 頂級域名 (TLD)：
    #   - 至少兩個字母
    email_regex = re.compile(
        r"""^
        [a-zA-Z0-9]+(?:[._%+-][a-zA-Z0-9]+)*  # 使用者名稱部分：開頭為字母數字，後續可接單一特殊符號+字母數字
        @                                      # 必須包含 @ 符號
        [a-zA-Z0-9](?:[.-]?[a-zA-Z0-9]+)*      # 網域名稱部分：開頭為字母數字，後續可接單一 . 或 - + 字母數字
        \.[a-zA-Z]{2,}$
        """, re.VERBOSE
    )
    return bool(email_regex.match(email))
