"""Vietnam-specific recognizers."""

from .vn_cccd_recognizer import VnCccdRecognizer
from .vn_cmnd_recognizer import VnCmndRecognizer
from .vn_license_plate_recognizer import VnLicensePlateRecognizer
from .vn_passport_recognizer import VnPassportRecognizer
from .vn_phone_recognizer import VnPhoneRecognizer
from .vn_tax_id_recognizer import VnTaxIdRecognizer

__all__ = [
    "VnCccdRecognizer",
    "VnCmndRecognizer",
    "VnPassportRecognizer",
    "VnPhoneRecognizer",
    "VnTaxIdRecognizer",
    "VnLicensePlateRecognizer",
]
