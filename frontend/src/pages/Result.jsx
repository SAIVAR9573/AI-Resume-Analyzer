function Result() {
  return (
    <div style={{ width: "70%", margin: "40px auto" }}>
      <h1>Analysis Result</h1>

      <h2>Resume Score: 85%</h2>

      <h2>ATS Score: 80%</h2>

      <h3>Matching Skills</h3>

      <ul>
        <li>Python</li>
        <li>FastAPI</li>
        <li>MongoDB</li>
      </ul>

      <h3>Missing Skills</h3>

      <ul>
        <li>Docker</li>
        <li>AWS</li>
      </ul>

      <h3>Suggestions</h3>

      <ul>
        <li>Add more projects</li>
        <li>Include achievements</li>
        <li>Improve keywords</li>
      </ul>
    </div>
  );
}

export default Result;