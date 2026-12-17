Al Sharq Law Firm – AI Assistant

An AI-powered virtual assistant designed for Al Sharq Law Firm to help clients access legal department information, identify the appropriate legal department, and receive accurate responses based on the firm's internal information.

Project Overview

The Al Sharq AI Assistant is a Python-based project that integrates a Large Language Model (LLM) through an API to provide an intelligent conversational experience.

The assistant uses the law firm's internal knowledge document as a reference to answer user questions about the firm's organizational structure, legal departments, services, contact information, and working hours.

The main goal is to make accessing legal information easier, faster, and more organized.

Project Objectives

- Develop an intelligent AI assistant for a law firm.
- Provide accurate information about the firm's legal departments.
- Help users identify the appropriate department for their legal inquiries.
- Retrieve official contact information and working hours.
- Evaluate the model's accuracy, response time, and token consumption.
- Identify system limitations and requirements for future improvements.

Key Features

- AI-Powered Responses: Uses an LLM to understand and respond to user questions.
- Firm Knowledge Integration: Provides the model with internal company information through a system prompt.
- Department Information: Retrieves information about the firm's specialized legal departments.
- Contact Information: Provides official department contact numbers.
- Working Hours: Answers questions about the firm's official working hours.
- Model Evaluation: Measures input tokens, output tokens, and response time.
- Booking Request Evaluation: Tests the model's ability to understand consultation booking requests and identifies limitations in actual booking execution.

Law Firm Departments

The knowledge base includes eight specialized departments:

1. Criminal Law Department
2. Civil Law Department
3. Commercial Law Department
4. Family Law Department
5. Labor Law Department
6. Administrative Law Department
7. Real Estate Law Department
8. Corporate & Legal Consultancy Department

Technologies Used

- Python – Main programming language.
- OpenAI Python SDK – Communication with the LLM API.
- Large Language Models (LLMs) – Natural language understanding and response generation.
- Pydantic Settings – Application configuration management.
- Python-dotenv – Environment variable management.
- UV – Python project and dependency management.
- PyCharm – Development environment.
- Git & GitHub – Version control and project hosting.

Project Structure

AL_Sharq_AI_Assistant/
│
├── docs/
├── ask.py
├── attempt_3.py
├── attempt_4.py
├── law_firm_info.md
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md

Testing & Evaluation

The project includes multiple experimental attempts to evaluate the AI model's performance.

The evaluation focuses on:

- Response accuracy.
- Information retrieval.
- Understanding user requests.
- Input and output token consumption.
- Response time.
- Identifying limitations in the model's capabilities.

Each experiment documents the actual result, measurements, failures or limitations, and requirements derived from the test.

Current Limitations

The current prototype has some limitations:

- The model depends on the information provided in its knowledge document.
- Response time may vary depending on the LLM API.
- The consultation booking process is not yet connected to a persistent booking database.
- The model can understand booking requests but cannot independently confirm or register appointments in the current implementation.

Future Improvements

- Integrate a database for storing and managing consultation appointments.
- Implement real-time appointment availability checking.
- Add an automated booking confirmation mechanism.
- Improve response speed and accuracy.
- Develop a user-friendly interface.
- Improve knowledge retrieval and information management.
---

This project is developed as part of an AI training project, focusing on integrating Large Language Models into practical business applicat
