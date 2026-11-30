1. Project overview
The Agentic AI Security Incident Triage Assistant is a Python-based cybersecurity application that analyzes reported security incidents, identifies their preliminary risk levels, and suggests suitable security actions.

It helps users understand whether a reported incident is low, medium, high, or critical risk.
2. Main objectives
- Identify possible cybersecurity threats.
- Classify incidents according to risk level.
- Assign a risk score out of 100.
- Recommend appropriate security actions.
- Provide a simple interface for reporting incidents.
3. Technologies used
Technology	Purpose
Python	Main programming language
Streamlit	Web application interface
Pandas	Data handling library
Rule-based logic	Incident classification

4. How the project works
Step 1: User reports an incident

Example: Suspicious phishing email received


Step 2: Python analyzes the description

Checks for security-related keywords


Step 3: Risk classification

LOW / MEDIUM / HIGH / CRITICAL


Step 4: Recommended action

Displays a suggested security response


5. Risk classification
Risk level	Example	Score
LOW	General security concern	20
MEDIUM	Phishing email	55
HIGH	Suspicious login	80
CRITICAL	Ransomware or data breach	95

6. Project files
- app.py – Creates the Streamlit web application.
- incident_engine.py – Contains incident analysis and classification logic.
- requirements.txt – Lists the required Python libraries.
- README.md – Explains the project.
- Week4_Agentic_AI_Security_Incident_Triage.ipynb – Google Colab notebook.
7. Advantages
1. Simple incident reporting.
2. Quick preliminary risk classification.
3. Easy-to-understand security recommendations.
4. Beginner-friendly cybersecurity prototype.
5. Can be extended with machine learning and real AI models.
8. Important limitation
Your current implementation uses keyword-based rules, not a fully autonomous AI agent or trained machine learning model. Its classifications are preliminary and require human review.
9. Short explanation for your internship presentation
You can use this:
My Week 4 project is Agentic AI Security Incident Triage Assistant.

The main purpose of this project is to identify and classify cybersecurity incidents based on their risk levels.

I developed this application using Python and Streamlit. Users can enter a security incident description, and the system analyzes it and classifies it into four categories: Low, Medium, High, and Critical.

It also provides a risk score and recommends suitable security actions.

This project helped me understand cybersecurity incident analysis, Python programming, and web application development.
