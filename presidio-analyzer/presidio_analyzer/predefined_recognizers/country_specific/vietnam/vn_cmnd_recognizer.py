from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer


class VnCmndRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese old People's Identity Card number (Chứng minh nhân dân - CMND).

    9-digit format issued before 2012. No longer valid since January 1, 2025,
    but still present in historical data.
    Score is kept low by default; context keywords raise confidence significantly.

    Reference: Circular 27/2012/TT-BCA
    """

    PATTERNS = [
        Pattern(
            name="CMND_9_digits",
            regex=r"(?<!\d)\d{9}(?!\d)",
            score=0.3,
        )
    ]

    CONTEXT = [
        "cmnd", "chứng minh nhân dân", "chung minh nhan dan",
        "số cmnd", "so cmnd", "cmt", "chứng minh thư",
        "giấy tờ tùy thân",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_CMND",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )
