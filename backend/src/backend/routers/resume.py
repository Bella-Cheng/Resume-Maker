from typing import Annotated

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pypdf import PdfReader

router = APIRouter()


@router.post("/resume-analysis", tags=["Resume Analysis"])
async def analyze_resume(
    # 表示必填
    file: Annotated[UploadFile, File(...)],
    # 表示非必填
    target_position: Annotated[str | None, Form()] = None,
):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="只允許上傳 PDF 檔案",
        )

    reader = PdfReader(file.file)

    # 讀取 PDF 內容
    resume_text = ""
    
    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    #回傳給前端的資料
    return {
        "filename": file.filename,
        "target_position": target_position,
        "resume_text": resume_text,
    }