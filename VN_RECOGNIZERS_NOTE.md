# Vietnamese PII Recognizers — Ghi chú thêm vào Presidio

## Tổng quan

Đã thêm 6 recognizer nhận diện thông tin cá nhân theo định dạng Việt Nam vào Presidio.
Các recognizer được tích hợp trực tiếp vào cấu trúc source của `presidio-analyzer`,
tự động load khi khởi tạo `AnalyzerEngine()` — không cần cấu hình thêm.

---

## Vị trí file

```
presidio-analyzer/
└── presidio_analyzer/
    └── predefined_recognizers/
        └── country_specific/
            └── vietnam/                        ← thư mục mới
                ├── __init__.py
                ├── vn_cccd_recognizer.py
                ├── vn_cmnd_recognizer.py
                ├── vn_passport_recognizer.py
                ├── vn_phone_recognizer.py
                ├── vn_tax_id_recognizer.py
                └── vn_license_plate_recognizer.py
```

Đã chỉnh sửa thêm:
- `presidio_analyzer/predefined_recognizers/__init__.py` — thêm import và `__all__`

---

## Danh sách recognizer

| Class | Entity | Định dạng | Nguồn tham khảo |
|---|---|---|---|
| `VnCccdRecognizer` | `VN_CCCD` | 12 chữ số, validate mã tỉnh + giới tính/thế kỷ | Nghị định 137/2015/NĐ-CP |
| `VnCmndRecognizer` | `VN_CMND` | 9 chữ số (CMND cũ, không còn hiệu lực từ 1/1/2025) | Thông tư 27/2012/TT-BCA |
| `VnPassportRecognizer` | `VN_PASSPORT` | 1 chữ hoa + 8 chữ số (ví dụ: `B12345678`) | Wikipedia — Vietnamese passport |
| `VnPhoneRecognizer` | `VN_PHONE` | 10 số, đầu số đúng theo nhà mạng | Thông tư 22/2014/TT-BTTTT |
| `VnTaxIdRecognizer` | `VN_TAX_ID` | 10 số (cá nhân/DN) hoặc `10-số-3-số` (chi nhánh) | Luật Quản lý Thuế VN |
| `VnLicensePlateRecognizer` | `VN_LICENSE_PLATE` | `XX[A]-NNNNN` (ví dụ: `51G-12345`) | Thông tư 58/2020/TT-BCA |

---

## Cách hoạt động của score

Presidio dùng cơ chế **context-aware scoring**: score mặc định thấp, tự động tăng
khi văn bản xung quanh chứa từ khóa ngữ cảnh.

| Recognizer | Score mặc định | Score khi có context |
|---|---|---|
| VN_CCCD | 0.4 + validate tỉnh | Cao hơn |
| VN_CMND | 0.3 (thấp, tránh false positive) | Cao hơn |
| VN_PASSPORT | 0.4 | Cao hơn |
| VN_PHONE | 0.6 (local) / 0.7 (quốc tế) | Cao hơn |
| VN_TAX_ID | 0.4–0.7 | Cao hơn |
| VN_LICENSE_PLATE | 0.5 | Cao hơn |

---

## Cách dùng

```python
from presidio_analyzer import AnalyzerEngine

# Tất cả VN recognizer tự động được load, không cần làm gì thêm
analyzer = AnalyzerEngine()

results = analyzer.analyze(
    text="CCCD của tôi là 001012345678, SĐT: 0912345678, MST: 0123456789",
    language="vi",
    entities=["VN_CCCD", "VN_PHONE", "VN_TAX_ID"],
)

for r in results:
    print(r)
```

Kết hợp với anonymizer:

```python
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

text = "CCCD: 001012345678, SĐT: 0912345678"
results = analyzer.analyze(text=text, language="vi")
anonymized = anonymizer.anonymize(text=text, analyzer_results=results)
print(anonymized.text)
# Output: "CCCD: <VN_CCCD>, SĐT: <VN_PHONE>"
```

---

## Ghi chú kỹ thuật

### VN_CCCD — validation bổ sung

Ngoài regex, `VnCccdRecognizer` còn kiểm tra:
- 3 chữ số đầu phải là mã tỉnh/thành hợp lệ trong danh sách 40+ mã chính thức
- Chữ số thứ 4 phải là `0`, `1`, `2`, hoặc `3` (mã giới tính × thế kỷ)

Điều này giảm đáng kể false positive so với chỉ dùng `\d{12}`.

### VN_PHONE — đầu số di động hợp lệ

Chỉ nhận diện đầu số đang hoạt động (theo Thông tư 22/2014):
- Viettel: `032–039`, `086`, `096–098`
- Vinaphone: `081–085`, `088`, `091`, `094`
- MobiFone: `070`, `076–079`, `089`, `090`, `093`
- Vietnamobile: `052`, `056`, `058`, `092`
- Gmobile: `059`, `099`
- Khác: `055` (Wintel), `087` (Indochina)

Số cũ 11 chữ số và đầu số đã ngưng (`095`, ...) **không** được nhận diện.

### VN_TAX_ID — ưu tiên match 13 ký tự

Pattern 13 ký tự (`XXXXXXXXXX-XXX`) được đặt trước pattern 10 ký tự trong danh sách,
để tránh match nhầm phần đầu của mã chi nhánh thành mã 10 số.

---

## Hạn chế hiện tại

- Chưa có recognizer cho **mã BHXH** (Bảo hiểm xã hội) — 10 số, khó phân biệt với MST
- Chưa hỗ trợ **tên người Việt Nam** — cần NLP model tiếng Việt (Stanza `vi` hoặc HuggingFace)
- Chưa có **unit test** — nên bổ sung trước khi dùng production

---

## Lộ trình tiếp theo (nếu cần)

1. Thêm Stanza model tiếng Việt để nhận diện tên người / địa danh
2. Viết unit test cho từng recognizer
3. Thêm recognizer BHXH (cần thêm context mạnh để tránh trùng với MST)
