# AI Career & Skill Development Agent

## Overview

The AI Career & Skill Development Agent is a Knowledge-Based Expert System designed to help students identify suitable technology career paths based on their interests and current skills.

The system analyzes a student's profile, recommends the most suitable career, identifies skill gaps, and generates a personalized learning roadmap along with portfolio project recommendations.

The project is implemented using Python and Streamlit and demonstrates the application of classical Artificial Intelligence concepts such as Intelligent Agents, Knowledge Representation, Expert Systems, Rule-Based Reasoning, and Forward Chaining.

---

## Problem Statement

Many students struggle to determine:

* Which technology career suits their interests.
* Which skills they currently possess.
* Which skills they need to acquire.
* How to build a structured learning plan.

This project addresses that challenge by providing an intelligent career advisory system that transforms student interests and skills into actionable career guidance.

---

## Objectives

* Recommend suitable career paths.
* Perform skill gap analysis.
* Generate personalized learning roadmaps.
* Suggest portfolio projects.
* Demonstrate AI Expert System concepts.

---

## SDGs Addressed

### SDG 4 – Quality Education

The system promotes accessible and personalized career guidance, helping students identify learning pathways and acquire relevant technical skills.

### SDG 8 – Decent Work and Economic Growth

The system helps students align their skills with industry requirements and improve employability through structured career planning.

---

## AI Concepts Used

### Intelligent Agent

The system acts as a Goal-Based Knowledge-Based Agent.

### Knowledge Representation

Career information, skills, and project recommendations are stored in a structured Knowledge Base.

### Expert System

The system uses predefined IF-THEN rules to evaluate user profiles and generate recommendations.

### Forward Chaining

The inference engine starts with user-provided facts and applies rules to derive conclusions.

### Heuristic Scoring

Each career path accumulates weighted scores based on interests and possessed skills.

---

## PEAS Analysis

### Performance Measure

* Recommendation accuracy
* Skill gap coverage
* Roadmap quality
* Career readiness

### Environment

* Student interests
* Academic profile
* Existing skills

### Actuators

* Career recommendations
* Score charts
* Skill-gap reports
* Learning roadmaps
* Project suggestions

### Sensors

* Streamlit sliders
* Skill checkboxes
* User profile inputs

---

## System Architecture

```text
User Input
     │
     ▼
Profile Collection Module
     │
     ▼
Knowledge Base
     │
     ▼
Inference Engine
     │
     ▼
Career Recommendation
     │
     ▼
Skill Gap Analyzer
     │
     ▼
Roadmap Generator
     │
     ▼
Project Recommendation Engine
     │
     ▼
Final Output
```

---

## Supported Career Paths

### AIML Engineer

Required Skills:

* Python
* Statistics
* Machine Learning
* SQL

### Data Scientist

Required Skills:

* Python
* Statistics
* SQL
* Data Analysis

### Cybersecurity Analyst

Required Skills:

* Networking
* Linux
* Security Fundamentals

### Web Developer

Required Skills:

* HTML/CSS
* JavaScript
* Python

### UI/UX Designer

Required Skills:

* Figma
* Design Thinking

---

## Core Modules

### 1. KnowledgeBase

Stores:

* Career descriptions
* Required skills
* Beginner projects
* Intermediate projects
* Advanced projects

### 2. InferenceEngine

Responsible for:

* Evaluating user interests
* Evaluating current skills
* Applying expert-system rules
* Calculating career scores
* Resolving score ties

### 3. SkillGapAnalyzer

Compares:

* Current skills
* Required career skills

Produces:

* Possessed skills
* Missing skills
* Readiness percentage

### 4. RoadmapGenerator

Creates:

* Monthly learning milestones
* Skill acquisition plans
* Project schedules
* Career readiness goals

---

## Algorithm

### Forward-Chaining Rule-Based Expert System

Example rule:

```python
if interests["Mathematics"] >= 4:
    scores["AIML Engineer"] += 2
```

The system:

1. Collects user interests and skills.
2. Fires applicable rules.
3. Updates career scores.
4. Selects the highest-scoring career.
5. Performs skill-gap analysis.
6. Generates a roadmap.

### Tie Breaking

If multiple careers have the same score:

* AIML Engineer → AI/ML Interest
* Data Scientist → Data Analysis Interest
* Cybersecurity Analyst → Cybersecurity Interest
* Web Developer → Programming Interest
* UI/UX Designer → Design Interest

The career with the highest primary-interest value is selected.

---

## Features

* Career recommendation engine
* Explainable AI reasoning
* Interactive score visualization
* Skill gap analysis
* Personalized roadmap generation
* Portfolio project recommendations
* SDG-aligned educational guidance

---

## Technologies Used

* Python 3.x
* Streamlit
* Pandas
* Plotly

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd ai-career-agent
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## Project Structure

```text
ai-career-agent/
│
├── app.py
├── agent.py
├── README.md
├── requirements.txt
│
└── assets/
```

---

## Future Enhancements

* Skill proficiency levels
* Real-time job market integration
* Progress tracking
* Adaptive learning roadmaps
* Collaborative filtering recommendations
* LLM-powered roadmap explanations

---

## Conclusion

The AI Career & Skill Development Agent demonstrates the practical application of classical Artificial Intelligence techniques in educational career guidance. By combining a structured Knowledge Base, a Forward-Chaining Inference Engine, Skill Gap Analysis, and Learning Roadmap Generation, the system provides students with personalized, explainable, and actionable career recommendations.

---

## Author

Shravan
Department of Machine Learning
B.M.S. College of Engineering
Academic Year 2025–2026
