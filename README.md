# JobConnect AI

## AI-Powered Recruitment Platform

JobConnect AI is an AI-powered recruitment platform developed using Flask and Python. The application enables users to register, log in securely, upload resumes, receive AI-based resume analysis, and view personalized job recommendations.

This project was developed as part of a Software Engineer technical assessment.

---

## Features

- User Registration and Login
- Secure Password Hashing
- Resume Upload (PDF & DOCX)
- AI Resume Analysis
- ATS Score Generation
- Skill Detection
- Missing Skills Recommendation
- Job Role Recommendation
- Resume Analysis History
- Dashboard Analytics
- GitHub Version Control
- GitHub Actions CI Pipeline
- Vercel Deployment

---

## Tech Stack

### Frontend
- HTML5
- CSS3
- Bootstrap 5

### Backend
- Python
- Flask

### Database
- SQLite

### AI Logic
- Rule-Based Resume Analysis
- Skill Matching
- ATS Score Calculation

### DevOps
- Git
- GitHub
- GitHub Actions
- Vercel

---

## Project Structure

```
JobConnect-AI/
│
├── app.py
├── resume_analyzer.py
├── requirements.txt
├── vercel.json
├── README.md
├── uploads/
├── templates/
├── static/
└── .github/
    └── workflows/
        └── deploy.yml
```

---

## Installation

Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project

```bash
cd JobConnect-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

## CI/CD Pipeline

This project uses GitHub Actions for Continuous Integration.

The pipeline automatically:

- Checks out the repository
- Installs Python dependencies
- Validates Python source files
- Runs automatically on every push to the main branch

---

## Deployment

The application is deployed using Vercel and connected directly to the GitHub repository.

Every new push to the main branch triggers an updated deployment.

---

## Future Improvements

- AI Resume Parsing using NLP
- Resume Ranking
- Job Matching using Machine Learning
- Recruiter Dashboard
- Email Notifications
- Interview Scheduling
- Cloud Database Integration

---

## Author

**Srujan Battula**

Software Engineer Candidate

GitHub:
https://github.com/Srujanbattula/JobConnect-AI