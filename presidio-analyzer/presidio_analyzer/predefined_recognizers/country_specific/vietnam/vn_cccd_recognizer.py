from typing import List, Optional

from presidio_analyzer import Pattern, PatternRecognizer

# Mã tỉnh/thành phố hợp lệ theo Nghị định 137/2015/NĐ-CP
# Nguồn: https://en.wikipedia.org/wiki/Vietnamese_identity_card
_VALID_PROVINCE_CODES = {
    "001", "002", "004", "006", "008",
    "010", "011", "012", "014", "015", "017", "019",
    "020", "022", "024", "025", "026", "027",
    "030", "031", "033", "034", "035", "036", "037", "038",
    "040", "042", "044", "045", "046", "048", "049",
    "051", "052", "054", "056", "058",
    "060", "062", "064", "066", "067", "068",
    "070", "072", "074", "075", "077", "079",
    "080", "082", "083", "084", "086", "087", "089",
    "091", "092", "094", "095", "096",
}


class VnCccdRecognizer(PatternRecognizer):
    """
    Recognizes Vietnamese Citizen Identity Card number (Căn cước công dân - CCCD).

    Structure per Decree 137/2015/NĐ-CP:
    - Digits 1-3 : Province/city code
    - Digit 4    : Gender + birth century (0=male 1901-2000, 1=female 1901-2000,
                   2=male 2001-2100, 3=female 2001-2100)
    - Digits 5-6 : Last 2 digits of birth year
    - Digits 7-12: Random sequence 000001-999999

    Reference: https://en.wikipedia.org/wiki/Vietnamese_identity_card
    """

    PATTERNS = [
        Pattern(
            name="CCCD_12_digits",
            regex=r"(?<!\d)\d{12}(?!\d)",
            score=0.4,
        )
    ]

    CONTEXT = [
        "cccd", "căn cước", "can cuoc", "chứng minh", "chung minh",
        "cmnd", "số định danh", "so dinh danh", "mã định danh",
        "ma dinh danh", "định danh cá nhân", "id card",
        "số cccd", "so cccd", "số cmnd", "so cmnd",
    ]

    def __init__(
        self,
        patterns: Optional[List[Pattern]] = None,
        context: Optional[List[str]] = None,
        supported_language: str = "vi",
        supported_entity: str = "VN_CCCD",
    ):
        patterns = patterns or self.PATTERNS
        context = context or self.CONTEXT
        super().__init__(
            supported_entity=supported_entity,
            patterns=patterns,
            context=context,
            supported_language=supported_language,
        )

    def validate_result(self, pattern_text: str):
        """Validate province code and gender/century digit."""
        if len(pattern_text) != 12 or not pattern_text.isdigit():
            return False
        province_code = pattern_text[:3]
        gender_century = pattern_text[3]
        if province_code not in _VALID_PROVINCE_CODES:
            return False
        if gender_century not in {"0", "1", "2", "3"}:
            return False
        return True
