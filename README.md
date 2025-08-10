# WD14 Tagger API Server

A FastAPI wrapper around the [corkborg/wd14-tagger-standalone](https://github.com/corkborg/wd14-tagger-standalone) CLI tool.

## Features

- **Multiple WD14 Models**: Supports all models from the standalone tagger
- **FastAPI Interface**: RESTful API for image tagging
- **Docker Ready**: Easy deployment with Docker
- **CORS Enabled**: Works with web applications

## Quick Start (Local)

```bash
# Clone this repo
git clone <your-repo>
cd wd14-api-server

# Install dependencies
pip install -r requirements.txt

# Clone the tagger
git clone https://github.com/corkborg/wd14-tagger-standalone.git tagger

# Install tagger dependencies
cd tagger
pip install -r requirements.txt
cd ..

# Run the server
python app.py
```

Server will be available at `http://localhost:8019`

## Docker Deployment

```bash
# Build the image
docker build -t wd14-api .

# Run locally
docker run -p 8019:8019 wd14-api

# Or deploy to cloud platforms
```

## API Endpoints

### POST `/tag-image/`
Upload an image and get tags.

**Form Data:**
- `file`: Image file (required)
- `threshold`: Confidence threshold (default: 0.35)
- `model`: Model name (default: wd14-convnextv2.v1)
- `raw`: Return raw tags (default: false)

**Response:**
```json
{
  "tags": "1girl, long_hair, blue_eyes, dress, standing"
}
```

### POST `/update-settings/`
Update default settings (for compatibility).

### GET `/health`
Health check endpoint.

## Supported Models

- `wd14-convnextv2.v1` (default)
- `wd14-convnext.v1`
- `wd14-vit.v1`
- `wd-v1-4-vit-tagger.v3`
- `wd-v1-4-convnext-tagger.v3`
- And many more from the [corkborg repository](https://github.com/corkborg/wd14-tagger-standalone)

## Deployment Options

### Render
1. Connect your GitHub repo
2. Set build command: `docker build -t wd14-api .`
3. Set start command: `docker run -p $PORT:8019 wd14-api`

### Railway
1. Connect your GitHub repo
2. Railway will auto-detect Dockerfile
3. Set port to 8019

### Fly.io
```bash
fly launch
fly deploy
```

## Environment Variables

- `PORT`: Port to run on (default: 8019)

## Testing

```bash
# Test with curl
curl -X POST "http://localhost:8019/tag-image/" \
  -F "file=@test.jpg" \
  -F "threshold=0.35" \
  -F "model=wd14-convnextv2.v1"
```
