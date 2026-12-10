"""
Main entry point of the AI HR Assistant backend.

This module creates the FastAPI application object. Uvicorn (the web server)
imports this object and uses it to answer HTTP requests.
"""
################################################################################

# FastAPI is the web framework: it turns Python functions into web endpoints.
from fastapi import FastAPI

# Create the application object. Uvicorn finds it by name: "app.main:app"
# means "in the module app/main.py, use the variable called app".
# The title appears at the top of the automatic documentation page (/docs).
app = FastAPI(title="AI HR Assistant API")

################################################################################
# Temporary fake data, until the real database exists (step 1b).
FAKE_CANDIDATES = [
    {"id": 1, "name": "Ana Souza", "skills": ["python", "sql"]},
    {"id": 2, "name": "Daan Visser", "skills": ["typescript", "react"]},
    {"id": 3, "name": "Lena Bakker", "skills": ["python", "docker"]},
]
################################################################################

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


#################################   CANDIDATE ENDIPOINTS    ###############################################

# Get list of candidates
@app.get("/candidates")
def list_candidates(q: str | None = None, limit: int = 10) -> list[dict]:
    """
    List candidates, optionally filtered by a skill.

    - q: optional skill to search for, for example "python"
    - limit: maximum number of candidates to return
    """
    # Query to get all the candidates

    results = FAKE_CANDIDATES
    
    # Only filter when the caller sent a search word.
    if q is not None:
        results = [c for c in results if q.lower() in c["skills"]]

    # Slicing keeps at most `limit` items.
    return results[:limit]

################################################################################
