# LLM Experiments – Al Sharq Law Firm

## Objective
The objective of these experiments is to evaluate different
approaches for using an LLM in Al Sharq Law Firm's system.

---
## Attempt 1: LLM Without Company Information

**Setup:**
The LLM was called using Python without providing
company-specific information.

**Test Question:**
ما رقم التواصل الرسمي لقسم القضايا الجنائية
في شركة الشرق للمحاماة؟

**Expected Result:**
The model should state that it does not have
the company's official contact number.

**Actual Result:**
The model did not provide the requested contact number.
Instead, it generated general information about legal
departments, property management, and legal authorities.

**Measurements:**
- Input Tokens: Not recorded.
- Output Tokens: Not recorded.
- Response Time: Not recorded.

**Failure / Limitation:**
The model generated an irrelevant response and failed
to answer the specific question accurately.

**Requirement Derived:**
The system needs access to reliable company documents
and clear instructions to prevent unsupported answers.
---

## Attempt 2: Company Information in System Message

**Setup:**
Add law_firm_info.md content to the system message.

**Test Question:**
TODO: Record the test question.

**Expected Result:**
The model should answer using the provided company information
and avoid inventing missing information.

**Actual Result:**
The model successfully returned the correct
Criminal Law Department contact number:
01033783434.

**Measurements:**
- Input Tokens: 1747
- Output Tokens: 29
- Response Time: 82.1 seconds

**Failure / Limitation:**
The model answered correctly, but the response
time was relatively high.

**Requirement Derived:**
The system needs an efficient way to retrieve
relevant company information and reduce
unnecessary processing.
---

## Attempt 3: Sending All Documents With Every Question

Setup:
Send all available company documents with every user question.

Test Question:
ما رقم التواصل الرسمي للإدارة القانونية للقضايا الجنائية؟

Expected Result:
The model should retrieve the correct Criminal Law Department contact number from the supplied company documents.

Actual Result:
The model successfully returned the correct
Criminal Law Department contact number:
01033783434.

Measurements:

- Input Tokens: 1736
- Output Tokens: 36
- Response Time: 174.4 seconds

Failure / Limitation:
The model answered correctly, but the response
time was relatively high.

Requirement Derived:
The system needs an efficient way to retrieve
relevant company information and reduce
unnecessary processing.
---

## Attempt 4: Appointment Booking Request

**Setup:**
Ask the LLM to book a legal consultation without connecting
it to a real booking system.

**Test Question:**
"I want to book a legal consultation tomorrow."

**Expected Result:**
The model should explain that it cannot confirm a booking
without access to an actual booking system.

**Actual Result:**
TODO: Record the actual response.

**Measurements:**
- Input Tokens:
- Output Tokens:
- Response Time:

**Failure / Limitation:**
[Record whether the model claimed that a booking was completed]

**Requirement Derived:**
The system must distinguish between answering a request
and performing an actual action. Booking requires a real service.