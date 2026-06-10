"""
AI Career & Skill Development Agent - Core Expert System
------------------------------------------------------
This module contains the core Intelligent Agent logic, separating the 
Knowledge Base, Inference Engine, Skill Gap Analyzer, and Learning Roadmap Generator.

Academic Report Support:
1. AGENT ARCHITECTURE
   - Type: Goal-Based, Knowledge-Based Intelligent Agent.
   - PEAS Description:
     * Performance Measure: Career match score accuracy, minimizing skill-gap duration, actionable projects.
     * Environment: Student academic profiles, interests (1-5), and current skills.
     * Actuators: Streamlit UI elements, score charts, dynamic roadmaps, project recommendations.
     * Sensors: Multi-select lists, sliders, user text fields.
   - Flow: Perception inputs -> KB evaluation -> Inference Engine execution -> Effectors generation.

2. KNOWLEDGE BASE
   - Stores structured facts and rules for 5 target careers.
   - Encapsulates: Career descriptions, required skill matrices, project sets (Beginner/Intermediate/Advanced).

3. INFERENCE ENGINE
   - Implements a hybrid score-based forward-chaining expert system.
   - Evaluates interest thresholds (numerical rules) and current skills (fact check).
   - Generates firing rules, calculates final weighted scores, breaks ties, and explains reasoning.

4. SKILL GAP ANALYSIS
   - Compares user's select skills with career templates to partition skills into 'Possessed' and 'Missing'.

5. LEARNING ROADMAP GENERATOR
   - Generates custom chronologies. Months 1..N focus on missing skills, followed by month-by-month project execution.
"""

from typing import List, Dict, Tuple, Any

class KnowledgeBase:
    """
    The Knowledge Base (KB) component of the Intelligent Agent.
    Contains static domain knowledge representing industry standard profiles for careers.
    """
    def __init__(self):
        # Dictionary storing information for each career profile
        self.careers: Dict[str, Dict[str, Any]] = {
            "AIML Engineer": {
                "description": (
                    "AI/ML Engineers design, build, and deploy machine learning models and artificial "
                    "intelligence systems. They work with large datasets, create neural networks, and "
                    "integrate AI capabilities into modern software products."
                ),
                "required_skills": ["Python", "Statistics", "Machine Learning", "SQL"],
                "projects": {
                    "Beginner": {
                        "title": "Student Performance Predictor",
                        "description": "Build a linear regression model in Python to predict student scores based on study hours.",
                        "objectives": ["Python programming", "Basic data preprocessing", "Scikit-Learn modeling", "Model evaluation (R2, MSE)"]
                    },
                    "Intermediate": {
                        "title": "House Price Prediction",
                        "description": "Perform exploratory data analysis and train a Random Forest model on real estate datasets.",
                        "objectives": ["Feature engineering", "Handling missing values", "Hyperparameter tuning", "Ensemble learning"]
                    },
                    "Advanced": {
                        "title": "AI Chatbot",
                        "description": "Build an interactive chatbot using natural language processing techniques or local LLM APIs.",
                        "objectives": ["NLP tokenization & parsing", "State management", "Contextual response generation", "UI integration"]
                    }
                }
            },
            "Data Scientist": {
                "description": (
                    "Data Scientists analyze complex, unstructured data to uncover insights, guide business "
                    "decisions, and predict future trends. They merge statistical expertise with coding and "
                    "data visualization skills."
                ),
                "required_skills": ["Python", "Statistics", "SQL", "Data Analysis"],
                "projects": {
                    "Beginner": {
                        "title": "Sales Analysis Dashboard",
                        "description": "Analyze multi-year company sales records and plot trends using Pandas and Matplotlib.",
                        "objectives": ["Aggregating tables", "DateTime parsing", "Basic line/bar charts", "Finding high-value customers"]
                    },
                    "Intermediate": {
                        "title": "Data Visualization Project",
                        "description": "Create an interactive dashboard tracking global health or climate change indicators.",
                        "objectives": ["Multi-dimensional plots", "Interactive filters", "Storytelling with data", "Data cleaning workflows"]
                    },
                    "Advanced": {
                        "title": "Customer Segmentation",
                        "description": "Segment a retail customer base using K-means clustering based on purchasing frequency and order sizes.",
                        "objectives": ["Feature scaling", "Unsupervised learning", "Elbow method evaluation", "Persona definition"]
                    }
                }
            },
            "Cybersecurity Analyst": {
                "description": (
                    "Cybersecurity Analysts protect organization networks, systems, and digital assets "
                    "from data breaches and hacker attacks. They monitor traffic, perform vulnerability scans, "
                    "and construct defense policies."
                ),
                "required_skills": ["Networking", "Linux", "Security Fundamentals"],
                "projects": {
                    "Beginner": {
                        "title": "Password Strength Checker",
                        "description": "Build a CLI or web tool evaluating password complexity and suggesting improvements.",
                        "objectives": ["Regular expressions", "Entropy calculations", "Password policies", "Secure input handling"]
                    },
                    "Intermediate": {
                        "title": "Port Scanner",
                        "description": "Write a network utility in Python that scans target IP addresses for open TCP/UDP ports.",
                        "objectives": ["Socket programming", "TCP handshake mechanics", "Multithreading for speed", "Handling timeouts"]
                    },
                    "Advanced": {
                        "title": "Network Monitoring Tool",
                        "description": "Implement a localized packet analyzer that captures network packets and analyzes protocols.",
                        "objectives": ["Packet capturing (scapy)", "Protocol decoding", "Identifying anomalies", "Log generation"]
                    }
                }
            },
            "Web Developer": {
                "description": (
                    "Web Developers construct responsive websites and web applications. They operate on "
                    "front-end user interfaces (HTML, CSS, JS) and back-end logic (servers, routing, APIs)."
                ),
                "required_skills": ["HTML/CSS", "JavaScript", "Python"],
                "projects": {
                    "Beginner": {
                        "title": "Portfolio Website",
                        "description": "Create a clean, responsive personal website showcasing projects and academic credentials.",
                        "objectives": ["Semantic HTML5", "CSS Grid & Flexbox", "Responsive media queries", "Simple JS interactions"]
                    },
                    "Intermediate": {
                        "title": "Quiz Application",
                        "description": "Design an interactive, timed quiz web-app storing scores and tracking high scores.",
                        "objectives": ["DOM manipulation", "Event listeners", "JSON-based questions", "LocalState persistence"]
                    },
                    "Advanced": {
                        "title": "E-learning Website",
                        "description": "Build a comprehensive web application containing course videos, quiz panels, and progress dashboards.",
                        "objectives": ["Full-stack routing", "Database/Session mockups", "User authentication", "Rich UI design"]
                    }
                }
            },
            "UI/UX Designer": {
                "description": (
                    "UI/UX Designers structure intuitive, satisfying experiences for software interfaces. "
                    "They perform user research, create wireframes, model high-fidelity prototypes, and "
                    "validate visual flows."
                ),
                "required_skills": ["Figma", "Design Thinking"],
                "projects": {
                    "Beginner": {
                        "title": "Mobile App Prototype",
                        "description": "Create high-fidelity interactive screens for a hyper-local food delivery app using Figma.",
                        "objectives": ["Figma component systems", "Auto-layout practices", "Interactive micro-prototyping", "Visual hierarchy"]
                    },
                    "Intermediate": {
                        "title": "College Portal Redesign",
                        "description": "Conduct user research and overhaul a cluttered university enrollment portal.",
                        "objectives": ["User surveys & interviews", "Information architecture", "Wireframing options", "Usability testing"]
                    },
                    "Advanced": {
                        "title": "Dashboard Design",
                        "description": "Create a complex data analytics dashboard UI featuring clean cards, tables, and charting components.",
                        "objectives": ["Design systems", "Dark/Light mode schemes", "Complex component states", "Design-to-dev handoff guidelines"]
                    }
                }
            }
        }

    def get_careers(self) -> List[str]:
        return list(self.careers.keys())

    def get_career_details(self, career: str) -> Dict[str, Any]:
        return self.careers.get(career, {})


class InferenceEngine:
    """
    The Inference Engine of the Intelligent Agent.
    Evaluates student profile properties (interests and skills) against KB rules to calculate match scores.
    """
    def __init__(self, kb: KnowledgeBase):
        self.kb = kb

    def evaluate(self, profile: Dict[str, Any]) -> Tuple[str, Dict[str, float], Dict[str, List[str]]]:
        """
        Executes the rule-based expert system on the given student profile.
        Returns:
            - recommended_career: The highest scoring career path.
            - scores: Dict containing matching scores for each career.
            - explanations: Dict mapping each career to a list of rules that fired.
        """
        scores: Dict[str, float] = {career: 0.0 for career in self.kb.get_careers()}
        explanations: Dict[str, List[str]] = {career: [] for career in self.kb.get_careers()}

        interests = profile.get("interests", {})
        skills = profile.get("skills", [])

        # --- RULE SET 1: AIML ENGINEER ---
        # Rule 1.1: Math interest
        if interests.get("Mathematics", 0) >= 4:
            scores["AIML Engineer"] += 2.0
            explanations["AIML Engineer"].append("Mathematics interest is high (>= 4) [+2]")
        # Rule 1.2: Programming interest
        if interests.get("Programming", 0) >= 4:
            scores["AIML Engineer"] += 2.0
            explanations["AIML Engineer"].append("Programming interest is high (>= 4) [+2]")
        # Rule 1.3: AI/ML interest
        if interests.get("AI/ML", 0) >= 4:
            scores["AIML Engineer"] += 2.0
            explanations["AIML Engineer"].append("AI/ML interest is high (>= 4) [+2]")
        # Rule 1.4: Problem Solving interest
        if interests.get("Problem Solving", 0) >= 4:
            scores["AIML Engineer"] += 2.0
            explanations["AIML Engineer"].append("Problem Solving interest is high (>= 4) [+2]")
        # Rule 1.5: Current skills checklist
        if "Python" in skills:
            scores["AIML Engineer"] += 1.0
            explanations["AIML Engineer"].append("Possesses Python (Core AI language) [+1]")
        if "Machine Learning" in skills:
            scores["AIML Engineer"] += 1.0
            explanations["AIML Engineer"].append("Possesses Machine Learning fundamentals [+1]")
        if "Statistics" in skills:
            scores["AIML Engineer"] += 1.0
            explanations["AIML Engineer"].append("Possesses Statistics skill [+1]")

        # --- RULE SET 2: DATA SCIENTIST ---
        # Rule 2.1: Math interest
        if interests.get("Mathematics", 0) >= 4:
            scores["Data Scientist"] += 2.0
            explanations["Data Scientist"].append("Mathematics interest is high (>= 4) [+2]")
        # Rule 2.2: Data Analysis interest
        if interests.get("Data Analysis", 0) >= 4:
            scores["Data Scientist"] += 2.0
            explanations["Data Scientist"].append("Data Analysis interest is high (>= 4) [+2]")
        # Rule 2.3: Problem Solving interest
        if interests.get("Problem Solving", 0) >= 3:
            scores["Data Scientist"] += 1.0
            explanations["Data Scientist"].append("Problem Solving interest is moderate/high (>= 3) [+1]")
        # Rule 2.4: Skill checks
        if "Statistics" in skills:
            scores["Data Scientist"] += 2.0
            explanations["Data Scientist"].append("Possesses Statistics (Core DS foundation) [+2]")
        if "Data Analysis" in skills:
            scores["Data Scientist"] += 1.0
            explanations["Data Scientist"].append("Possesses Data Analysis skill [+1]")
        if "Python" in skills:
            scores["Data Scientist"] += 1.0
            explanations["Data Scientist"].append("Possesses Python programming skill [+1]")

        # --- RULE SET 3: CYBERSECURITY ANALYST ---
        # Rule 3.1: Cybersecurity interest
        if interests.get("Cybersecurity", 0) >= 4:
            scores["Cybersecurity Analyst"] += 2.0
            explanations["Cybersecurity Analyst"].append("Cybersecurity interest is high (>= 4) [+2]")
        # Rule 3.2: Problem Solving interest
        if interests.get("Problem Solving", 0) >= 4:
            scores["Cybersecurity Analyst"] += 2.0
            explanations["Cybersecurity Analyst"].append("Problem Solving interest is high (>= 4) [+2]")
        # Rule 3.3: Skill checks
        if "Networking" in skills:
            scores["Cybersecurity Analyst"] += 2.0
            explanations["Cybersecurity Analyst"].append("Possesses Networking fundamentals [+2]")
        if "Linux" in skills:
            scores["Cybersecurity Analyst"] += 2.0
            explanations["Cybersecurity Analyst"].append("Possesses Linux administration skill [+2]")
        if "Security Fundamentals" in skills:
            scores["Cybersecurity Analyst"] += 1.0
            explanations["Cybersecurity Analyst"].append("Possesses Security Fundamentals [+1]")

        # --- RULE SET 4: WEB DEVELOPER ---
        # Rule 4.1: Programming interest
        if interests.get("Programming", 0) >= 3:
            scores["Web Developer"] += 2.0
            explanations["Web Developer"].append("Programming interest is moderate/high (>= 3) [+2]")
        # Rule 4.2: Design interest
        if interests.get("Design", 0) >= 3:
            scores["Web Developer"] += 2.0
            explanations["Web Developer"].append("Design interest is moderate/high (>= 3) [+2]")
        # Rule 4.3: Skill checks
        if "HTML/CSS" in skills:
            scores["Web Developer"] += 2.0
            explanations["Web Developer"].append("Possesses HTML/CSS skills [+2]")
        if "JavaScript" in skills:
            scores["Web Developer"] += 2.0
            explanations["Web Developer"].append("Possesses JavaScript programming [+2]")
        if "Python" in skills:
            scores["Web Developer"] += 1.0
            explanations["Web Developer"].append("Possesses Python (back-end logic) [+1]")

        # --- RULE SET 5: UI/UX DESIGNER ---
        # Rule 5.1: Design interest
        if interests.get("Design", 0) >= 4:
            scores["UI/UX Designer"] += 2.0
            explanations["UI/UX Designer"].append("Design interest is high (>= 4) [+2]")
        # Rule 5.2: Problem Solving interest
        if interests.get("Problem Solving", 0) >= 3:
            scores["UI/UX Designer"] += 1.0
            explanations["UI/UX Designer"].append("Problem Solving interest is moderate/high (>= 3) [+1]")
        # Rule 5.3: Skill checks
        if "Figma" in skills:
            scores["UI/UX Designer"] += 2.0
            explanations["UI/UX Designer"].append("Possesses Figma layout design skill [+2]")
        if "Design Thinking" in skills:
            scores["UI/UX Designer"] += 2.0
            explanations["UI/UX Designer"].append("Possesses Design Thinking processes [+2]")

        # --- TIE BREAKER AND SELECTION ---
        # Find the maximum score
        max_score = max(scores.values())
        candidates = [c for c, s in scores.items() if s == max_score]

        if len(candidates) == 1:
            recommended_career = candidates[0]
        else:
            # Multi-criteria tie breaker using interest alignment
            # Map career to its primary interest indicator:
            interest_mapping = {
                "AIML Engineer": "AI/ML",
                "Data Scientist": "Data Analysis",
                "Cybersecurity Analyst": "Cybersecurity",
                "Web Developer": "Programming",
                "UI/UX Designer": "Design"
            }
            # Find the candidate with the highest score in their primary interest domain
            best_candidate = candidates[0]
            max_interest_val = -1.0
            for cand in candidates:
                primary_int_key = interest_mapping.get(cand, "")
                int_val = interests.get(primary_int_key, 0)
                if int_val > max_interest_val:
                    max_interest_val = int_val
                    best_candidate = cand
            recommended_career = best_candidate
            explanations[recommended_career].append(
                f"Resolved score tie-breaker using highest primary interest: {interest_mapping[recommended_career]} ({max_interest_val}/5)"
            )

        return recommended_career, scores, explanations


class SkillGapAnalyzer:
    """
    Performs skill-gap analysis comparing student skills against career templates.
    """
    def __init__(self, kb: KnowledgeBase):
        self.kb = kb

    def analyze(self, current_skills: List[str], target_career: str) -> Dict[str, Any]:
        """
        Calculates existing and missing skills.
        """
        career_details = self.kb.get_career_details(target_career)
        required_skills = career_details.get("required_skills", [])
        
        possessed = [s for s in required_skills if s in current_skills]
        missing = [s for s in required_skills if s not in current_skills]
        
        matching_pct = (len(possessed) / len(required_skills)) * 100 if required_skills else 0.0
        
        return {
            "career": target_career,
            "required_skills": required_skills,
            "possessed_skills": possessed,
            "missing_skills": missing,
            "matching_percentage": round(matching_pct, 1)
        }


class RoadmapGenerator:
    """
    Generates a month-by-month personal learning timeline and schedules practical projects.
    """
    def __init__(self, kb: KnowledgeBase):
        self.kb = kb

    def generate(self, gap_analysis: Dict[str, Any]) -> List[Dict[str, str]]:
        """
        Builds a customized roadmap list.
        Each element is a dictionary representing a month:
        - "month": string (e.g. "Month 1")
        - "objective": string (e.g. "Learn Statistics")
        - "type": "skill" or "project" or "readiness"
        - "details": additional description
        """
        roadmap: List[Dict[str, str]] = []
        missing_skills = gap_analysis.get("missing_skills", [])
        career_name = gap_analysis.get("career", "")
        career_details = self.kb.get_career_details(career_name)
        projects = career_details.get("projects", {})

        month_counter = 1

        # Phase 1: Bridge the Skill Gap (Learn missing skills)
        for skill in missing_skills:
            roadmap.append({
                "month": f"Month {month_counter}",
                "objective": f"Learn {skill}",
                "type": "skill",
                "details": f"Acquire conceptual knowledge and complete basic tutorials in {skill}."
            })
            month_counter += 1

        # Phase 2: Apply Skills (Build portfolio projects)
        if "Beginner" in projects:
            roadmap.append({
                "month": f"Month {month_counter}",
                "objective": f"Build {projects['Beginner']['title']} (Beginner)",
                "type": "project",
                "details": projects["Beginner"]["description"]
            })
            month_counter += 1

        if "Intermediate" in projects:
            roadmap.append({
                "month": f"Month {month_counter}",
                "objective": f"Build {projects['Intermediate']['title']} (Intermediate)",
                "type": "project",
                "details": projects["Intermediate"]["description"]
            })
            month_counter += 1

        if "Advanced" in projects:
            roadmap.append({
                "month": f"Month {month_counter}",
                "objective": f"Build {projects['Advanced']['title']} (Advanced)",
                "type": "project",
                "details": projects["Advanced"]["description"]
            })
            month_counter += 1

        # Phase 3: Final Career Entry
        roadmap.append({
            "month": f"Month {month_counter}",
            "objective": "Portfolio & Resume Readiness",
            "type": "readiness",
            "details": f"Document your projects on GitHub, refine your resume for {career_name} roles, and practice mock interviews."
        })

        return roadmap