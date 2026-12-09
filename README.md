# AI-HR-assistant
# HR CV Agent

An AI assistant for recruiters: it reads CVs from email, fills in the candidate form, and lets you search candidates by skills.

## What it does

- **Collects CVs:** an AI agent checks the HR inbox, finds emails with a CV attached, and saves the PDF.
- **Fills in the form:** an LLM extracts the candidate's details (contact, skills, experience, education) and writes a short summary. If a value is not in the CV, the form says "not available" instead of guessing.
- **Keeps a human in control:** the recruiter reviews and approves every form before the candidate is saved. The AI never ranks or rejects candidates.
- **Finds candidates:** search by skills, for example "python". The search understands meaning, not only exact words, and shows the part of the CV that matched.

## Planned features

- [x] Repository and workflow (feature branches and pull requests)
- [ ] Backend API (Python, FastAPI, PostgreSQL)
- [ ] Frontend (TypeScript, React)
- [ ] CV extraction with an LLM, with an evaluation set to measure accuracy
- [ ] Intake agent that reads the inbox and saves CVs (tool calling, logged actions)
- [ ] Candidate search with embeddings and vector search (RAG)
- [ ] Safety and CI: prompt-injection tests, automated tests in GitHub Actions, Docker Compose
- [ ] Deployment to Azure
- [ ] Demo and architecture diagram

## Status

Planning stage. The project scope and architecture are defined; development starts with the backend API.

## Data and privacy

The project uses only fictional CVs. No real personal data is stored in this repository.

## About

Built by Tommy.

