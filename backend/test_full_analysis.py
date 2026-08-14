from analyze import analyze_documents


resume_path = "uploads/e4c274f1-c377-4cef-b7b8-5a4d494d8bcc.pdf"

jd_path = "uploads/jd_568122d6-00e2-4ab7-85fd-0d7b392fc223.pdf"


result = analyze_documents(
    resume_path,
    jd_path
)

print(result)