from analyzer import analyze_resume_with_jd


resume = """
Parepally Saivarshith

Technical Skills:
Java, C, SQL, MySQL, JDBC, Git

Projects:
Banking Management System using Java, JDBC and MySQL.
CNN Optimizer Comparison using Python and TensorFlow.
"""


jd = """
Software Engineer

Requirements:
Java
Spring Boot
REST APIs
SQL
AWS
Docker
Git
MySQL
"""


result = analyze_resume_with_jd(resume, jd)

print(result)