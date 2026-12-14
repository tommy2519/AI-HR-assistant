"""Endpoints for candidates."""

from fastapi import APIRouter, HTTPException
from app.fake_data import FAKE_CANDIDATES
from app.schemas import CreateCandidate

# prefix: every route in this file starts with /candidates.
# tags: groups these endpoints under one heading on the /docs page.
router = APIRouter(prefix="/candidates", tags=["candidates"])

#################################   CANDIDATE ENDIPOINTS    ###############################################

# Get list of candidates
@router.get("")
def list_candidates(search_word: str | None = None, limit: int = 10) -> list[dict]:
    """
    List candidates, optionally filtered by a skill.

    - search_word: optional skill to search for, for example "python"
    - limit: maximum number of candidates to return
    """
    # Query to get all the candidates

    results = FAKE_CANDIDATES
    
    # Only filter when the caller sent a search word.
    if search_word is not None:
        search_word = search_word.lower()
        results = [
            candidate for candidate in results
            if search_word in candidate["skills"]
        ]

    # Slicing keeps at most `limit` items.
    return results[:limit]

# Get candidates by ID
@router.get("/{candidate_id}")
def get_candidates_by_id(candidate_id: int) -> dict:
    # Return one candidate by id
    # Answers with 404 if no candidate has this id

    # Search the id candidate in the list
    for candidate in FAKE_CANDIDATES:
        if candidate["id"] == candidate_id:
            return candidate

    # The loop finished without finding a match.
    raise HTTPException(status_code=404, detail="Candidate not found")

#   Create a new candidate
@router.post("", status_code=201)
async def post_create_candidate(candidate_form: CreateCandidate):

    # Preper data to append it into the FACK_CANDIDATES
    #   preper ID
    highest_id = max(candidate["id"] for candidate in FAKE_CANDIDATES)
    new_id = highest_id + 1
    # model_dump() turns the Pydantic form(candidate_form) into a normal dictionary.
    new_candidate = {"id": new_id, **candidate_form.model_dump()}

    # Add to the fake dictionery
    FAKE_CANDIDATES.append(new_candidate)

    return new_candidate

#   Update a candidate by ID
@router.put("/{candidate_id}")
async def update_candidate(candidate_id: int, candidate_form: CreateCandidate) -> dict:
    """
    Replace candidate's data with the submitted form.

    Answer with 404 if no candidate has this id.
    """
    for position, candidate in enumerate(FAKE_CANDIDATES):
        if candidate["id"] == candidate_id:
            # Keep the id; everithing else comes from the form.
            updated_candidate = {"id": candidate_id, **candidate_form.model_dump()}

            FAKE_CANDIDATES[position] = updated_candidate
            return updated_candidate

    #   The loop finished without finding a match
    raise HTTPException(status_code=404, detail="Candidate not found")

#   Delete candidate by ID
@router.delete("/{candidate_id}", status_code=204)
async def delete_candidate(candidate_id: int) -> None:
    """
    Delete candidate by ID

    Answer with 404 if no candidate has this ID
    """
    #   Search candidate by id
    for position, candidate in enumerate(FAKE_CANDIDATES):
        if candidate["id"] == candidate_id:
            #   Remove candidate from the list
            FAKE_CANDIDATES.pop(position)
            return



    #   The loop finished without finding a match
    raise HTTPException(status_code=404, detail="Candidate not found")
################################################################################
