# Session 2 — Form Đăng ký (target sinh test case ISTQB)

App thực hành cho **Session 2: Dùng Claude để Generate Test Case**.
Backend **FastAPI (Python)** + Frontend **React** (CDN).

## Chạy app

```bash
cd session2-register-form
pip install -r requirements.txt
python main.py
```

Mở: **http://localhost:8002**

## Quy tắc nghiệp vụ (để thiết kế test case)

| Trường | Ràng buộc |
|--------|-----------|
| Họ tên | Bắt buộc, không để trống |
| Email | Bắt buộc · đúng định dạng · **duy nhất** (đã có `used@example.com`, `qa@techvify.com`) |
| Mật khẩu | **≥ 8 ký tự** |
| Xác nhận mật khẩu | Phải **khớp** mật khẩu |

→ Rất hợp để áp dụng **Equivalence Partitioning** và **Boundary Value Analysis** (biên 7/8 ký tự mật khẩu), **Decision Table** (tổ hợp lỗi).

## data-testid có sẵn

| Phần tử | testid |
|---------|--------|
| Ô nhập | `fullname` · `email` · `password` · `confirm` |
| Nút đăng ký | `register-button` |
| Lỗi từng trường | `err-fullname` · `err-email` · `err-password` · `err-confirm` |
| Thông báo thành công | `success-message` |

## Gắn với handout

- **Ví dụ thực tiễn:** viết prompt (Role/Context/Task/Format) cho Claude sinh test case theo ISTQB cho chính form này.
- **Bài tập 1:** sinh bộ test case (≥ 2 kỹ thuật ISTQB) cho form.
- **Bài tập 2:** review đối kháng bằng AI theo rubric, ra bản v2.

Gợi ý case biên mật khẩu: `1234567` (7 ký tự → lỗi) vs `12345678` (8 ký tự → hợp lệ).
