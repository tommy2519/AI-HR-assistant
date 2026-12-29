##################################  DATA SHAPE MODEL ##############################################

# Pydantic schemas: the shape of the data the API receives and returns.
from pydantic import BaseModel

##################################  CANDIDATE FORM ##############################################
#   The form a caller sends to create a candidate.
class CreateCandidate(BaseModel):

    name: str
    years_of_experience: int | None = None
    email: str
    city: str | None = None
    skills: list[str] = []
    summary: str | None = None

################################################################################