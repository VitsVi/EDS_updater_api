import subprocess
from fastapi import UploadFile, File, HTTPException, Depends, APIRouter, Body, BackgroundTasks
from http import HTTPStatus
from app.core.config import settings
from app.core.secur import verify_token
from pathlib import Path

UPLOAD_DIR = settings.upload_dir
SCRIPT_PATH = settings.script_path

router = APIRouter(
    prefix='/api',
    tags=['api'],
    dependencies=[Depends(verify_token)]
)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    if file.filename == '':
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail={"message": "Файл не передан"}
        )
    file_path = UPLOAD_DIR / file.filename

    try:
        with file_path.open("wb") as f:
            content = await file.read()
            f.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "status": "ok",
        "filename": file.filename,
        "path": str(file_path),
    }


@router.post("/run-script")
async def run_script(background_tasks: BackgroundTasks):
    """
    Берёт единственный файл из uploads/ и запускает скрипт bash
    """
    files = list(UPLOAD_DIR.iterdir())
    if not files:
        raise HTTPException(status_code=404, detail="No config file uploaded")

    config_path = files[0]

    def _run_script(path: Path):
        try:
            result = subprocess.run(
                ["bash", str(SCRIPT_PATH), str(path)],
                capture_output=True,
                text=True,
                check=True,
            )
            print("Script stdout:", result.stdout, flush=True)
            print("Script stderr:", result.stderr, flush=True)
        except subprocess.CalledProcessError as e:
            print("Script failed")
            print("stdout:", e.stdout, flush=True)
            print("stderr:", e.stderr, flush=True)

    background_tasks.add_task(_run_script, config_path)

    return {"status": "ok", "message": f"Script started for {config_path.name}"}