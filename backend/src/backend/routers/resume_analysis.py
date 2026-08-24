from typing import Annotated

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pypdf import PdfReader

from backend.schemas.resume_analysis import ResumeAnalysisResponse
from backend.services.gemini import analyze_resume_gemini

router = APIRouter()


@router.post(
    "/resume-analysis", 
    tags=["Resume Analysis"],
    response_model=ResumeAnalysisResponse,
)
    
async def resume_analysis(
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
            
    analysis = analyze_resume_gemini(
        resume_text=resume_text,
        target_position=target_position,
    )

    #回傳給前端的資料
    return {
        "filename": file.filename,
        "target_position": target_position,
        "score": analysis.score,
        "overview": analysis.overview,
        "scores": analysis.scores,
        "issues": analysis.issues,
    }