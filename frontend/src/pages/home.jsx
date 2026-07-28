import { useState } from "react";
import API from "../services/api";

function Home() {
    const [resume, setResume] = useState(null);
    const [jobDescription, setJobDescription] = useState("");
    const [result, setResult] = useState("");

    const analyzeResume = async () => {
        if (!resume) {
            alert("Please upload a resume.");
            return;
        }

        const formData = new FormData();
        formData.append("file", resume);
        formData.append("job_description", jobDescription);

        try {
            const response = await API.post("/analyze", formData);

            setResult(response.data.analysis);

        } catch (error) {
            console.error(error);
            alert("Analysis failed.");
        }
    };

    return (
        <div style={{ width: "70%", margin: "40px auto" }}>
            <h1>AI Resume Analyzer</h1>

            <h3>Upload Resume</h3>

            <input
                type="file"
                accept=".pdf"
                onChange={(e) => setResume(e.target.files[0])}
            />

            <br /><br />

            <h3>Job Description</h3>

            <textarea
                rows="10"
                cols="70"
                value={jobDescription}
                onChange={(e) => setJobDescription(e.target.value)}
            />

            <br /><br />

            <button onClick={analyzeResume}>
                Analyze Resume
            </button>

            <br /><br />

            {result && (
                <div>
                    <h2>Analysis Result</h2>

                    <pre>{result}</pre>
                </div>
            )}

        </div>
    );
}

export default Home;