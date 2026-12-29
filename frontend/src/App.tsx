import { useEffect, useState } from "react";

// The shape of one candidate, matching what the backend returns.
type Candidate = {
  id: number;
  name: string;
  // A list of text values, for example ["python", "sql"].
  skills: string[];
};

// The address of the backend API.
const API_URL = "http://127.0.0.1:8000";

// The main component: the page title and the list of candidates.
function App() {
  // The candidates shown on the page. Starts empty, then fille from the API.
  const [candidates, setCandidates] = useState<Candidate[]>([]);

  // What the recuiter has typed into the form so far
  const [newName, setNewName] = useState("");
  const [newEmail, setNewEmail] = useState("");
  const [newSkills, setNewSkills] = useState("");

  // What the recruiter has typed into the search box
  const [searchWord, setSearchWord] = useState("");



  // Runs once, after the page first appears: load the candidates.
  useEffect(() => {
    async function loadCandidates() {
      // Ask the backend for the list ("/candidates" endpoint).
      const response = await fetch(`${API_URL}/candidates`);

      // Turn the JSON answer into TypesScript objects
      const loadedCandidates: Candidate[] = await response.json();

      // Store them in state, so react draws the page again (function that change the state).
      setCandidates(loadedCandidates);

    }

    loadCandidates();
  }
, []);  // The empty list means: run this only once.

  // Send the form to the backend and show the new candidate in the list.
  async function createCandidate() {
    // "python, SQL" becomes ["python", "sql"]: split, clean up, drop empty item
    const skillList = newSkills
    .split(",")
    .map((skill) => skill.trim().toLowerCase())
    .filter((skill) => skill !== "");

    const response = await fetch(`${API_URL}/candidates`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name: newName, email: newEmail, skills: skillList }),
    });
      // The backend answers with the saved candidate, including its new id
      const createdCandidate: Candidate = await response.json();

      // A new list: the old candidates plus the new one.
      setCandidates([...candidates, createdCandidate]);

      // Empty form for the next candidate
      setNewName("");
      setNewEmail("");
      setNewSkills("");

  }

  // Ask the backend for the candidates that match the search word.
  async function searchCandidates() {
    // Start from the list endpoint. Add the filter only when something was typed.
    let requestUrl = `${API_URL}/candidates`;
    const cleanedSearchWord = searchWord.trim();

    if (cleanedSearchWord !== "") {
      // endcodeURIComponent makes the text safe to put in a URL.
      requestUrl += `?search_word=${encodeURIComponent(cleanedSearchWord)}`
    }

    const response = await fetch(requestUrl);
    const foundCandidates: Candidate[] = await response.json();

    // Replace the list on the page with the search result.
    setCandidates(foundCandidates);
  }

  return (
    <main>
      <h1>AI HR Assistant</h1>

      {/* The form to add a candidate by hand */}
      <form
        onSubmit={(submitEvent) => {
          // Stop the browser from reloading the page, which is its default for forms.
          submitEvent.preventDefault();
          createCandidate();
        }}
      >
        <input
          placeholder="Name"
          value={newName}
          onChange={(changeEvent) => setNewName(changeEvent.target.value)}
          required
        />
        <input
          placeholder="Email"
          type="email"
          value={newEmail}
          onChange={(changeEvent) => setNewEmail(changeEvent.target.value)}
          required
        />
        <input
          placeholder="Skills, separated by commas"
          value={newSkills}
          onChange={(changeEvent) => setNewSkills(changeEvent.target.value)}
        />
        <button type="submit">Add candidate</button>
      </form>

      {/* The search box: filter the candidates by one skill. */}
      <form 
        onSubmit={(SubmitEvent) => {
          // Stop the browser from reloading the page.
          SubmitEvent.preventDefault();
          searchCandidates();
        }}
      >
        <input
          placeholder="Search by skill, for example python"
          value={searchWord}
          onChange={(changeEvent) => setSearchWord(changeEvent.target.value)}
        />
        <button type="submit">Search</button>
      </form>

      <ul>
        {/* One list item per candidate. React needs a unique key for each. */}
        {candidates.map((candidate) => (
          <li key={candidate.id}>
            {/* The name, then the skills joined into one text: "python, sql". */}
            {candidate.name}: {candidate.skills.join(", ")}
          </li>
        ))}
      </ul>
      <p>{candidates.length} Candidates</p>
    </main>
  );
}

// Make the component available to main.tsx, which puts it on the page.
export default App;
