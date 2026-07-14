# -*- coding: utf-8 -*-
"""
Session 2 demo — Form Đăng ký (target sinh test case theo chuẩn ISTQB).
Backend: FastAPI. Frontend: React (CDN) trong index.html.
Chạy:  pip install -r requirements.txt  &&  python main.py
Mở:    http://localhost:8002
"""
import re, pathlib
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Session 2 — Register Form")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

HTML = (pathlib.Path(__file__).parent / "index.html").read_text(encoding="utf-8")

# email đã tồn tại sẵn để test case "email trùng"
EXISTING_EMAILS = {"used@example.com", "qa@techvify.com"}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

class Register(BaseModel):
    fullname: str = ""
    email: str = ""
    password: str = ""
    confirm: str = ""

@app.get("/", response_class=HTMLResponse)
def index():
    return HTML

@app.post("/api/register")
def register(b: Register):
    errors = {}
    if not b.fullname.strip():
        errors["fullname"] = "Vui lòng nhập họ tên."
    if not b.email.strip():
        errors["email"] = "Vui lòng nhập email."
    elif not EMAIL_RE.match(b.email):
        errors["email"] = "Email không đúng định dạng."
    elif b.email.lower() in EXISTING_EMAILS:
        errors["email"] = "Email đã được sử dụng."
    if len(b.password) < 8:
        errors["password"] = "Mật khẩu phải có ít nhất 8 ký tự."
    if b.confirm != b.password:
        errors["confirm"] = "Xác nhận mật khẩu không khớp."
    if errors:
        return JSONResponse({"errors": errors}, status_code=400)
    EXISTING_EMAILS.add(b.email.lower())
    return {"message": f"Đăng ký thành công! Chào mừng {b.fullname}."}

if __name__ == "__main__":
    import os, uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8002)))
