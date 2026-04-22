from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer


class VnPhoneRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese mobile phone numbers (10 digits).

    All current Vietnamese mobile numbers have 10 digits starting with 0
    (or +84 for international format). Valid operator prefixes (after trunk digit):

    - Viettel   : 32-39, 86, 96, 97, 98
    - Vinaphone : 81, 82, 83, 84, 85, 88, 91, 94
    - MobiFone  : 70, 76, 77, 78, 79, 89, 90, 93
    - Vietnamobile: 52, 56, 58, 92
    - Gmobile   : 59, 99
    - Wintel    : 55
    - Indochina : 87

    Grouped regex prefix (after 0 or +84): 3[2-9]|5[25689]|7[06-9]|8[1-9]|9[0-46-9]

    Reference: https://en.wikipedia.org/wiki/Telephone_numbers_in_Vietnam
    Circular No. 22/2014/TT-BTTTT (10-digit migration)
    """

    _PREFIX = r"(3[2-9]|5[25689]|7[06-9]|8[1-9]|9[0-46-9])"

    PATTERNS = [
        Pattern(
            name="VN_PHONE_LOCAL",
            regex=rf"\b0{_PREFIX}\d{{7}}\b",
            score=0.6,
        ),
        Pattern(
            name="VN_PHONE_INTL",
            regex=rf"\+84\s?{_PREFIX}\d{{7}}\b",
            score=0.7,
        ),
    ]

    CONTEXT = [
        "điện thoại", "dien thoai", "số điện thoại", "so dien thoai",
        "phone", "mobile", "di động", "di dong", "liên hệ", "lien he",
        "gọi", "goi", "sdt", "số dt",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_PHONE",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )
