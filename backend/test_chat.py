from chat_service import chat_with_resume


resume_text = """
Parepally Saivarshith
B.Tech Computer Science
CGPA: 9.6/10

Technical Skills:
Java, C, SQL, MySQL, JDBC, Git, Power BI,
TensorFlow, Pandas, NumPy

Projects:
Banking Management System using Java, JDBC and MySQL.
CNN Optimizer Comparison using Python and TensorFlow.
"""


jd_text = """
Looking for candidates with:
C#, .NET, SQL Server, XML,
Data Structures and Algorithms,
GenAI/LLM concepts,
RAG pipelines,
Cloud platforms,
Git,
and strong problem solving skills.
"""


analysis = {
    "match_score": 55,
    "matched_skills": [
        "OOP Concepts",
        "SQL Programming",
        "Data Structures and Algorithms",
        "Pandas",
        "NumPy",
        "TensorFlow",
        "Power BI",
        "MySQL",
        "JDBC"
    ],
    "partial_skills": [
        "AI/ML Experience"
    ],
    "missing_skills": [
        "C#",
        ".NET",
        "SQL Server",
        "XML",
        "GenAI / LLM",
        "RAG",
        "Cloud"
    ]
}


question = "What skills am I missing for this job?"

answer = chat_with_resume(
    resume_text,
    jd_text,
    analysis,
    question
)

print("\nCareerMate AI:")
print(answer)