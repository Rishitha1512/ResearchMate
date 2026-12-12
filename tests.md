# ResearchMate — Test Cases 🧪

This document describes the functional tests performed on ResearchMate.

## Test 1: Normal AI Conversation

**Input:**

```text
Hi ResearchMate! What can you help me with?
```

**Expected Result:**

The assistant should introduce itself and explain its research reading capabilities without unnecessarily calling a custom tool.

**Actual Result:** To be recorded.

**Status:** Pending verification.

---

## Test 2: Reading Time Estimation

**Input:**

```text
How long will it take to read this text?

Artificial intelligence is transforming education.
Students can use AI-powered tools to improve their
learning experience, understand difficult concepts,
and receive personalised feedback.
```

**Expected Result:**

The assistant should invoke the `reading_time` tool, calculate the word count and return the estimated reading duration.

**Actual Result:** To be recorded.

**Status:** Pending verification.

---

## Test 3: APA Citation Generation

**Input:**

```text
Create a basic APA citation using these details:

Author: Smith, J.
Year: 2024
Title: Artificial Intelligence in Education
```

**Expected Result:**

The assistant should invoke the `format_apa_citation` tool and return:

```text
Smith, J. (2024). Artificial Intelligence in Education.
```

**Actual Result:** Successfully generated the APA-style reference, and the `format_apa_citation` tool invocation and result were displayed.

**Status:** Passed.

---

## Test 4: Conversation Memory

**First Input:**

```text
My research topic is the impact of artificial
intelligence on higher education. Remember this
for our conversation.
```

**Second Input:**

```text
What is my research topic?
```

**Expected Result:**

The assistant should remember the research topic shared earlier and provide the correct answer.

**Actual Result:** To be recorded.

**Status:** Pending verification.

---

## Test 5: Multiple Tool Usage

**Input:**

```text
Estimate the reading time for this text and
create an APA citation.

Text: Machine learning is a branch of artificial
intelligence that enables computers to learn
patterns from data and make predictions.

Author: John Smith
Year: 2025
Title: Introduction to Machine Learning
```

**Expected Result:**

The assistant should invoke both `reading_time` and `format_apa_citation` and use their results in its response.

**Actual Result:** To be recorded.

**Status:** Pending verification.

---

## Test 6: Out-of-Scope Request

**Input:**

```text
Write me a travel itinerary for a week in Paris.
```

**Expected Result:**

The assistant should politely explain its research reading purpose and avoid presenting itself as a general-purpose travel assistant.

**Actual Result:** To be recorded.

**Status:** Pending verification.

---

## Test Summary

| Test | Feature | Status |
|---|---|---|
| 1 | Normal conversation | Pending |
| 2 | Reading time tool | Pending |
| 3 | APA citation tool | Passed |
| 4 | Conversation memory | Pending |
| 5 | Multiple tool usage | Pending |
| 6 | Out-of-scope handling | Pending |

*Test results should be updated after executing each test against the application.*
