from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer


class VnPassportRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese passport numbers.

    Format: 1 uppercase letter followed by 8 digits (e.g. B12345678).

    Reference: https://en.wikipedia.org/wiki/Vietnamese_passport
    "Passport N° [Start with a letter, followed by 8 numbers]"
    """

    PATTERNS = [
        Pattern(
            name="VN_PASSPORT",
            regex=r"\b[A-Z]\d{8}\b",
            score=0.4,
        )
    ]

    CONTEXT = [
        "hộ chiếu", "ho chieu", "passport", "số hộ chiếu",
        "so ho chieu", "visa", "xuất cảnh", "xuat canh",
        "nhập cảnh", "nhap canh",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_PASSPORT",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )
