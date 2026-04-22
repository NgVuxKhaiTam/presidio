from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer


class VnTaxIdRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese Tax Identification Number (Mã số thuế - MST).

    Two formats:
    - 10 digits         : Individual taxpayers and enterprises
    - 10 digits + '-' + 3 digits (13 chars total) : Branch / sub-unit of an enterprise

    Reference: Law on Tax Administration (Luật Quản lý Thuế), Vietnam
    """

    PATTERNS = [
        Pattern(
            name="VN_MST_13",
            regex=r"(?<!\d)\d{10}-\d{3}(?!\d)",
            score=0.7,
        ),
        Pattern(
            name="VN_MST_10",
            regex=r"(?<!\d)\d{10}(?!\d)",
            score=0.4,
        ),
    ]

    CONTEXT = [
        "mã số thuế", "ma so thue", "mst", "số thuế", "so thue",
        "tax id", "tax code", "mã thuế", "ma thue",
        "đăng ký thuế", "dang ky thue",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_TAX_ID",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )
