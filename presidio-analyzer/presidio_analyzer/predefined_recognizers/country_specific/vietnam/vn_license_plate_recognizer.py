from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer


class VnLicensePlateRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese vehicle license plates (Biển số xe).

    Format per Circular 58/2020/TT-BCA (Ministry of Public Security):
    - 2 digits   : Province/city code (01-99)
    - 1-2 letters: Vehicle type / series code
    - Separator  : dash (-) or space
    - 4-5 digits : Serial number (may include a dot separator, e.g. 123.45)

    Examples: 51G-12345  |  30A-123.45  |  29B1-12345  |  43LD-12345
    """

    PATTERNS = [
        Pattern(
            name="VN_BIEN_SO",
            regex=r"\b\d{2}[A-Z]{1,2}[-\s]\d{3,5}(?:\.\d{2})?\b",
            score=0.5,
        ),
    ]

    CONTEXT = [
        "biển số", "bien so", "biển kiểm soát", "bien kiem soat",
        "bks", "số xe", "so xe", "đăng ký xe", "dang ky xe",
        "xe máy", "xe may", "ô tô", "o to", "phương tiện",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_LICENSE_PLATE",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )
