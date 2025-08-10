from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import tempfile
import os
import json
from typing import Optional
import uvicorn

app = FastAPI(title="WD14 Tagger API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "WD14 Tagger API is running", "version": "1.0.0"}

@app.post("/tag-image/")
async def tag_image(
    file: UploadFile = File(...),
    threshold: Optional[float] = Form(0.35),
    model: Optional[str] = Form("wd14-convnextv2.v1"),
    raw: Optional[bool] = Form(False)
):
    """
    Tag an uploaded image using WD14 model
    """
    try:
        # Save uploaded file to temp directory
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_file_path = os.path.join(temp_dir, file.filename or "image.jpg")
            
            with open(temp_file_path, "wb") as buffer:
                content = await file.read()
                buffer.write(content)
            
            # Build command
            cmd = [
                "python", "run.py",
                "--file", temp_file_path,
                "--threshold", str(threshold),
                "--model", model
            ]
            
            if raw:
                cmd.append("--rawtag")
            
            # Run the tagger
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=".",  # Assuming run.py is in current directory
                timeout=60
            )
            
            if result.returncode != 0:
                return {
                    "error": "Tagger failed",
                    "stderr": result.stderr,
                    "stdout": result.stdout
                }
            
            # Parse output - the tagger creates a .txt file with the same name
            output_file = temp_file_path.rsplit('.', 1)[0] + '.txt'
            
            if os.path.exists(output_file):
                with open(output_file, 'r', encoding='utf-8') as f:
                    tags = f.read().strip()
                return {"tags": tags}
            else:
                # Fallback: try to parse stdout
                if result.stdout:
                    # Look for tags in stdout
                    lines = result.stdout.split('\n')
                    for line in lines:
                        if line.strip() and not line.startswith('Processing') and not line.startswith('Model'):
                            tags = line.strip()
                            return {"tags": tags}
                
                return {"error": "No tags found in output"}
                
    except subprocess.TimeoutExpired:
        return {"error": "Processing timeout"}
    except Exception as e:
        return {"error": str(e)}

@app.post("/update-settings/")
async def update_settings(
    threshold: Optional[float] = Form(0.35),
    model: Optional[str] = Form("wd14-convnextv2.v1")
):
    """
    Update default settings (for compatibility with existing code)
    """
    return {
        "message": "Settings updated",
        "threshold": threshold,
        "model": model
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8019)
