"""
Main entry point of the AI HR Assistant backend.

This module creates the FastAPI application object. Uvicorn (the web server)
imports this object and uses it to answer HTTP requests.
"""

# FastAPI is the web framework: it turns Python functions into web endpoints.
from fastapi import FastAPI

# Create the application object. Uvicorn finds it by name: "app.main:app"
# means "in the module app/main.py, use the variable called app".
# The title appears at the top of the automatic documentation page (/docs).
app = FastAPI(title="AI HR Assistant API")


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


# Get list of candidates
@app.get("/candidates")
def get_candidates() -> dict[str, str]:

    # Query to get all the candidates
    return {"candidates": "candidates"}


# Get candidate by id
@app.get("/candidates/{id}")
def get_candidates_by_id(id: int) -> dict[str, str]:

    # Do the query by id to candidate
    return {"candidate": "candidate_name"}


# Query parameters to candidates
@app.get("/candidates/")
async def get_candidates_by_query(skip: int = 0, limit: int = 100) -> dict[str, str]:

    # Do the search by query parameter
    return {"results_query": "candidates"}
