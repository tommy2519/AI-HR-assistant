"""
Main entry point of the AI HR Assistant backend.

This module creates the FastAPI application object. Uvicorn (the web server)
imports this object and uses it to answer HTTP requests.
"""
from fastapi.middleware.cors import CORSMiddleware
##################################  FastAPI ##############################################

# FastAPI is the web framework: it turns Python functions into web endpoints.
from fastapi import FastAPI

# Create the application object. Uvicorn finds it by name: "app.main:app"
# means "in the module app/main.py, use the variable called app".
# The title appears at the top of the automatic documentation page (/docs).
app = FastAPI(title="AI HR Assistant API")

# Allow the frontend's development server to call this API from the browser.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

##################################  Candidates routers ##############################################
from app.routers import candidates
app.include_router(candidates.router)

##################################  Health tests    ##############################################

# The decorator registers the function below as the handler for
# GET requests to the URL path "/health".
@app.get("/health")
def health_check() -> dict[str, str]:
    """
    Tell callers that the API is running.

    Cloud platforms (like Azure, later in this project) call this endpoint
    every few seconds. If it stops answering, they restart the app.
    """
    # FastAPI converts this dictionary to JSON automatically:
    # {"status": "ok"}, sent with HTTP status code 200 (OK).
    return {"status": "ok"}


@app.get("/version")    # This create a get path where returns the version
def version() -> dict[str, str]:

    return {"version": "0.1.0"}
