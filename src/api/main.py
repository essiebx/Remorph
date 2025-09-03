import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
# enhanced root route that returns:
# JSON metadata for tools
# HTML page with a clickable Swagger UI link for browser users
from fastapi import Request
from fastapi.responses import JSONResponse, HTMLResponse

from src.api.routes import analyze, health
from src.api.middleware import LoggingMiddleware, SecurityHeadersMiddleware
from src.config import OUTPUT_DIR, validate_config
from src.utils.logging import setup_logger

logger = setup_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    logger.info("Starting Remorph API...")
    
    try:
        # Validate configuration
        validate_config()
        logger.info("Configuration validation passed")
        
        # Ensure output directory exists
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        logger.info(f"Output directory ready: {OUTPUT_DIR}")
        
        # Initialize face detector (singleton)
        from src.models.face_detector import face_detector
        logger.info("Face detector initialized")

        logger.info("Remorph API startup complete")

    except Exception as e:
        logger.error(f"Startup failed: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down Remorph API...")

app = FastAPI(
    title="Remorph API",
    description="Deepfake Image Traceability - CPU-first forensic analysis",
    version="0.1.0",
    lifespan=lifespan
)

# Add middleware
app.add_middleware(LoggingMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(analyze.router, tags=["analyze"])

# Add stats router
from src.api.routes import stats
app.include_router(stats.router, tags=["stats"])

# Serve static files (heatmaps/overlays)
app.mount("/files", StaticFiles(directory=OUTPUT_DIR), name="files")

@app.get("/", include_in_schema=False)
async def root(request: Request):
    metadata = {
        "name": "Remorph API",
        "version": "0.1.0",
        "description": "Deepfake Image Traceability - CPU-first forensic analysis",
        "docs_url": "/docs",
        "endpoints": {
            "analyze": "POST /analyze - Analyze single image",
            "batch": "POST /analyze/batch - Analyze multiple images",
            "health": "GET /health - Health check",
            "stats": "GET /stats - System statistics",
            "families": "GET /families - Attribution families",
            "detailed_health": "GET /health/detailed - Detailed component health"
        }
    }

    if "text/html" in request.headers.get("accept", ""):
        # Generate HTML table rows for endpoints
        endpoint_rows = "\n".join(
            f"<tr><td>{name}</td><td><code>{path}</code></td></tr>"
            for name, path in metadata["endpoints"].items()
        )

        return HTMLResponse(content=f"""
            <html>
                <head>
                    <title>{metadata['name']}</title>
                    <style>
                        body {{ font-family: sans-serif; padding: 2rem; }}
                        table {{ border-collapse: collapse; width: 100%; margin-top: 1rem; }}
                        th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
                        th {{ background-color: #f5f5f5; }}
                        a.button {{
                            display: inline-block;
                            margin-top: 1rem;
                            padding: 10px 15px;
                            background-color: #007bff;
                            color: white;
                            text-decoration: none;
                            border-radius: 5px;
                        }}
                    </style>
                </head>
                <body>
                    <h1>👋 Welcome to {metadata['name']}</h1>
                    <p><strong>Description:</strong> {metadata['description']}</p>
                    <p><strong>Version:</strong> {metadata['version']}</p>
                    <a class="button" href="{metadata['docs_url']}">📘Visit The Swagger UI Remorph API Docs</a>

                    <h2>Available Endpoints</h2>
                    <table>
                        <thead>
                            <tr><th>Endpoint</th><th>Description</th></tr>
                        </thead>
                        <tbody>
                            {endpoint_rows}
                        </tbody>
                    </table>
                </body>
            </html>
        """)

    # Return JSON for API clients
    return JSONResponse(content=metadata)
