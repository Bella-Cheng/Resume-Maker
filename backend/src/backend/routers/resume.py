from fastapi import APIRouter, UploadFile, File, Form, HTTPException

router = APIRouter()


@router.post("/resume-analysis", tags=["Resume Analysis"])
async def analyze_resume(
    file: UploadFile = File(...), #表示必填
    target_position: str | None = Form(None), #表示非必填
):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="只允許上傳 PDF 檔案",
        )
    #回傳給前端的資料
    return {
        "filename": file.filename,
        "target_position": target_position,
    }