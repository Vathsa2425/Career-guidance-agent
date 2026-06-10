import streamlit as st
import time
import pandas as pd
import plotly.express as px
from agent import KnowledgeBase, InferenceEngine, SkillGapAnalyzer, RoadmapGenerator

# Initialize Agent components
kb = KnowledgeBase()
engine = InferenceEngine(kb)
analyzer = SkillGapAnalyzer(kb)
roadmap_gen = RoadmapGenerator(kb)

# Set page configuration
st.set_page_config(
    page_title="AI Career & Skill Development Agent",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling (Sleek Dark/Glassmorphic Style)
st.markdown("""
<style>
    /* Main Background & Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Premium Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.04);
        border-radius: 16px;
        padding: 24px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    
    .recommendation-hero {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        border-radius: 20px;
        padding: 30px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.2);
        margin-bottom: 24px;
    }
    
    /* Agent Step Items */
    .agent-step {
        display: flex;
        align-items: center;
        margin-bottom: 12px;
        padding: 10px 16px;
        border-radius: 10px;
        background: rgba(255, 255, 255, 0.02);
        border-left: 4px solid #6366f1;
    }
    
    .agent-step-active {
        border-left-color: #fbbf24;
        background: rgba(251, 191, 36, 0.05);
    }
    
    .agent-step-complete {
        border-left-color: #10b981;
        background: rgba(16, 185, 129, 0.05);
    }
    
    /* Badges */
    .skill-badge {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 30px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 4px;
    }
    
    .badge-possessed {
        background-color: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    
    .badge-missing {
        background-color: rgba(239, 68, 68, 0.15);
        color: #fca5a5;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }
    
    .badge-required {
        background-color: rgba(99, 102, 241, 0.15);
        color: #a5b4fc;
        border: 1px solid rgba(99, 102, 241, 0.3);
    }

    .difficulty-badge {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 4px;
    }
    
    /* Timeline styles */
    .timeline-container {
        border-left: 2px dashed rgba(255, 255, 255, 0.15);
        margin-left: 20px;
        padding-left: 30px;
        position: relative;
    }
    
    .timeline-node {
        position: absolute;
        left: -9px;
        width: 16px;
        height: 16px;
        border-radius: 50%;
        background-color: #6366f1;
        border: 3px solid #0f172a;
    }
    
    .timeline-item {
        margin-bottom: 24px;
        position: relative;
    }
</style>
""", unsafe_allow_html=True)

# Session state initialization
if "profile" not in st.session_state:
    st.session_state.profile = None
if "analysis_completed" not in st.session_state:
    st.session_state.analysis_completed = False
if "rec_career" not in st.session_state:
    st.session_state.rec_career = ""
if "all_scores" not in st.session_state:
    st.session_state.all_scores = {}
if "explanations" not in st.session_state:
    st.session_state.explanations = {}
if "gap" not in st.session_state:
    st.session_state.gap = {}
if "roadmap" not in st.session_state:
    st.session_state.roadmap = []
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Student Profile"

# Sidebar Navigation Control
st.sidebar.markdown("<h2 style='text-align: center;'>🎓 AI Career Agent</h2>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='text-align: center; color: #94a3b8; font-size:0.9rem;'>Expert Advisor System</p>", unsafe_allow_html=True)
st.sidebar.divider()

# Navigation choice
nav_options = [
    "Student Profile",
    "Agent Reasoning Engine",
    "Career & Skill Gap Analysis",
    "Personalized Learning Roadmap",
    "Project Recommendations",
    "System Architecture & SDGs"
]

# Helper to change pages
def set_page(name):
    st.session_state.active_tab = name

# Synchronized navigation buttons in sidebar for standard feel, styled as interactive items
for opt in nav_options:
    # Disable results pages if analysis hasn't run yet
    disabled = False
    if opt in ["Agent Reasoning Engine", "Career & Skill Gap Analysis", "Personalized Learning Roadmap", "Project Recommendations"] and not st.session_state.analysis_completed:
        disabled = True
    
    label_suffix = " 🔒" if disabled else ""
    
    # Highlight active tab
    if st.session_state.active_tab == opt:
        st.sidebar.button(f"👉 {opt}", key=f"nav_{opt}", use_container_width=True, on_click=set_page, args=(opt,))
    else:
        st.sidebar.button(opt + label_suffix, key=f"nav_{opt}", use_container_width=True, disabled=disabled, on_click=set_page, args=(opt,))

st.sidebar.divider()
if st.session_state.analysis_completed:
    st.sidebar.info(f"**Current Career Match:**\n\n🎯 {st.session_state.rec_career}")

# MAIN PAGE CONTENT
active_tab = st.session_state.active_tab

if active_tab == "Student Profile":
    st.markdown("<h1 style='margin-bottom: 0px;'>🎓 Academic Profile Collection</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 1.1rem; margin-bottom: 24px;'>Enter your student parameters below. The Intelligent Agent will evaluate your profile against its Knowledge Base rules.</p>", unsafe_allow_html=True)
    
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📝 Basic Demographics")
            name = st.text_input("Student Name", placeholder="e.g. John Doe", value="John Doe")
            edu_level = st.selectbox(
                "Current Education Level", 
                ["High School", "Undergraduate (First Year)", "Undergraduate (Sophomore/Junior)", "Undergraduate (Senior)", "Postgraduate", "Self-Learner"]
            )
            fav_subjects = st.text_input("Favorite Academic Subjects", placeholder="e.g. Physics, Calculus, Linear Algebra", value="Mathematics, Logic")
            
            st.markdown("### 🛠️ Current Skills Inventory")
            st.markdown("<p style='font-size: 0.85rem; color:#94a3b8;'>Select the skills you already possess at a foundational level:</p>", unsafe_allow_html=True)
            
            available_skills = [
                "Python", "C++", "Java", "SQL", "HTML/CSS", "JavaScript", 
                "Networking", "Linux", "Security Fundamentals", "Statistics", 
                "Machine Learning", "Figma", "Design Thinking", "Data Analysis"
            ]
            
            # Default preselected to represent a student profile
            selected_skills = st.multiselect("Select possessed skills:", available_skills, default=["Python", "HTML/CSS"])
            
        with col2:
            st.markdown("### 📊 Interest & Strengths Assessment")
            st.markdown("<p style='font-size: 0.85rem; color:#94a3b8;'>Rate your interest level in the following areas (1 = Low, 5 = High):</p>", unsafe_allow_html=True)
            
            int_math = st.slider("Interest in Mathematics", 1, 5, 4, help="Calculus, linear algebra, probability.")
            int_prog = st.slider("Interest in Programming", 1, 5, 4, help="Writing code, building algorithms.")
            int_design = st.slider("Interest in Design & Aesthetics", 1, 5, 2, help="Visual design, wireframes, user journeys.")
            int_cyber = st.slider("Interest in Cybersecurity & Networks", 1, 5, 1, help="Network packets, firewalls, operating systems.")
            int_aiml = st.slider("Interest in Artificial Intelligence / ML", 1, 5, 5, help="Neural networks, deep learning, training data.")
            int_data = st.slider("Interest in Data Analysis", 1, 5, 3, help="Charts, aggregating tables, databases.")
            int_problem = st.slider("Interest in Logical Problem Solving", 1, 5, 4, help="Solving puzzles, coding challenges.")
            
        st.divider()
        submit_btn = st.form_submit_button("🚀 Run Intelligent Agent Analysis", use_container_width=True)
        
    if submit_btn:
        # Save profile
        profile = {
            "name": name,
            "education": edu_level,
            "subjects": fav_subjects,
            "interests": {
                "Mathematics": int_math,
                "Programming": int_prog,
                "Design": int_design,
                "Cybersecurity": int_cyber,
                "AI/ML": int_aiml,
                "Data Analysis": int_data,
                "Problem Solving": int_problem
            },
            "skills": selected_skills
        }
        
        st.session_state.profile = profile
        
        # AGENT EXECUTION ANIMATION
        st.markdown("## 🧠 Agent Reasoning Execution Timeline")
        st.markdown("The Knowledge-Based Agent is processing environmental inputs against internal rules...")
        
        steps = [
            ("Step 1: Collecting profile data...", "Reading demographical sensors and current skills inventory."),
            ("Step 2: Analyzing interest indices...", "Evaluating subject interests and core affinity vectors."),
            ("Step 3: Applying knowledge base rules...", "Running inference scoring engine across career templates."),
            ("Step 4: Performing skill-gap analysis...", "Comparing possessed skills against candidate requirements."),
            ("Step 5: Generating personalized roadmap...", "Scheduling sequential skill milestones and practice timelines."),
            ("Step 6: Constructing project recommendations...", "Retrieving difficulty-tiered portfolio templates.")
        ]
        
        step_holders = [st.empty() for _ in range(6)]
        
        # Draw initial pending state
        for i, (title, desc) in enumerate(steps):
            step_holders[i].markdown(f"""
            <div class="agent-step">
                <div>
                    <strong>{title}</strong><br>
                    <span style="font-size:0.85rem; color:#94a3b8;">⏳ Waiting for preceding sequence...</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        # Simulate agent execution with progress indicators
        for i, (title, desc) in enumerate(steps):
            # Active state
            step_holders[i].markdown(f"""
            <div class="agent-step agent-step-active">
                <div>
                    <strong>{title}</strong><br>
                    <span style="font-size:0.85rem; color:#f59e0b;">🔄 Processing: {desc}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            time.sleep(0.4) # Brief pause to allow the user to read the agent states
            
            # Completed state
            step_holders[i].markdown(f"""
            <div class="agent-step agent-step-complete">
                <div>
                    <strong>{title}</strong><br>
                    <span style="font-size:0.85rem; color:#10b981;">✅ Verified: {desc}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        # Run actual logic
        rec_career, scores, explanations = engine.evaluate(profile)
        gap = analyzer.analyze(selected_skills, rec_career)
        roadmap = roadmap_gen.generate(gap)
        
        # Store in session state
        st.session_state.rec_career = rec_career
        st.session_state.all_scores = scores
        st.session_state.explanations = explanations
        st.session_state.gap = gap
        st.session_state.roadmap = roadmap
        st.session_state.analysis_completed = True
        
        st.success(f"🎉 Analysis Complete! Recommended Career Path: **{rec_career}** with a matching score of {scores[rec_career]:.1f}!")
        time.sleep(0.5)
        
        # Redirect to results page
        st.session_state.active_tab = "Career & Skill Gap Analysis"
        st.rerun()

elif active_tab == "Agent Reasoning Engine":
    st.markdown("<h1>🧠 Agent Inference & Reasoning Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Visualize the scoring engine, fired rules, and details of the decision boundary.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📊 Career Match Scores Chart")
        
        scores_df = pd.DataFrame({
            "Career Path": list(st.session_state.all_scores.keys()),
            "Score": list(st.session_state.all_scores.values())
        }).sort_values(by="Score", ascending=True)
        
        # Plotly chart with nice styling
        fig = px.bar(
            scores_df, 
            y="Career Path", 
            x="Score", 
            orientation="h",
            color="Score",
            color_continuous_scale="Viridis",
            title="Career Scoring Distribution"
        )
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(showgrid=False),
            coloraxis_showscale=False,
            height=300,
            margin=dict(l=10, r=10, t=30, b=10)
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("💡 Expert System Rationale")
        st.markdown(f"**Recommended Career:** `{st.session_state.rec_career}`")
        
        fired_rules = st.session_state.explanations.get(st.session_state.rec_career, [])
        st.markdown("**Fired Rules & Weight Additions:**")
        for rule in fired_rules:
            st.markdown(f"- {rule}")
            
        st.markdown("</div>", unsafe_allow_html=True)
        
    # Detail scores breakdown for all paths
    st.subheader("🔍 All Career Paths Rule Evaluator")
    st.markdown("Review the fired rules for each evaluated career option:")
    
    for career in kb.get_careers():
        career_score = st.session_state.all_scores.get(career, 0.0)
        is_rec = "⭐ (Selected)" if career == st.session_state.rec_career else ""
        
        with st.expander(f"**{career}** — Score: `{career_score}` {is_rec}"):
            st.markdown(f"*{kb.get_career_details(career).get('description', '')}*")
            st.markdown("**Fired Rules:**")
            rules = st.session_state.explanations.get(career, [])
            if rules:
                for r in rules:
                    st.markdown(f"- {r}")
            else:
                st.markdown("<span style='color:#64748b;'>No rules fired for this career path. Interest levels and skills did not satisfy any scoring thresholds.</span>", unsafe_allow_html=True)

elif active_tab == "Career & Skill Gap Analysis":
    st.markdown("<h1>🎯 Recommended Career & Skill Gap</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Analyze the gap between your current skill inventory and the requirements of the matched career path.</p>", unsafe_allow_html=True)
    
    # Career Hero Card
    career_name = st.session_state.rec_career
    career_details = kb.get_career_details(career_name)
    gap_data = st.session_state.gap
    
    st.markdown(f"""
    <div class="recommendation-hero">
        <h2 style='color: white; margin-top: 0px;'>Matched Career: {career_name}</h2>
        <p style='font-size: 1.1rem; opacity: 0.9;'>{career_details.get("description", "")}</p>
        <hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.25); margin: 15px 0;'>
        <div style='display: flex; gap: 30px;'>
            <div><strong>Match Strength:</strong> {gap_data["matching_percentage"]}%</div>
            <div><strong>Possessed Skills:</strong> {len(gap_data["possessed_skills"])} / {len(gap_data["required_skills"])}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("✅ Possessed Career Skills")
        st.markdown("Skills you already have that are directly applicable:")
        
        if gap_data["possessed_skills"]:
            for skill in gap_data["possessed_skills"]:
                st.markdown(f"<span class='skill-badge badge-possessed'>{skill}</span>", unsafe_allow_html=True)
        else:
            st.markdown("<span style='color:#e2e8f0; font-style:italic;'>None matched. Consider reviewing your skills list.</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("⚠️ Missing Skills (Skill Gap)")
        st.markdown("Skills required for this career that you need to acquire:")
        
        if gap_data["missing_skills"]:
            for skill in gap_data["missing_skills"]:
                st.markdown(f"<span class='skill-badge badge-missing'>{skill}</span>", unsafe_allow_html=True)
        else:
            st.success("Perfect Match! You possess all the required skills for this career path.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    # Detail Table for academic reports
    st.subheader("📋 Academic Matrix: Skill Alignment Analysis")
    st.markdown("Below is the structural comparison used by the Agent's decision effectors:")
    
    alignment_rows = []
    for skill in gap_data["required_skills"]:
        status = "Possessed" if skill in gap_data["possessed_skills"] else "Missing (Gap)"
        color = "🟩" if status == "Possessed" else "🟥"
        alignment_rows.append({
            "Required Skill": skill,
            "Status": status,
            "Indicator": color,
            "Recommendation": "Ready to apply" if status == "Possessed" else f"Schedule in Month {gap_data['missing_skills'].index(skill) + 1} of roadmap"
        })
        
    st.table(pd.DataFrame(alignment_rows))

elif active_tab == "Personalized Learning Roadmap":
    st.markdown("<h1>🗺️ Personalized Learning Roadmap</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>A customized schedule designed by the Agent to bridge your skill gap and build your portfolio.</p>", unsafe_allow_html=True)
    
    roadmap = st.session_state.roadmap
    
    st.markdown("<div class='timeline-container'>", unsafe_allow_html=True)
    
    for item in roadmap:
        # Determine icon/color depending on type
        icon = "📚"
        bg_style = "background-color: rgba(99, 102, 241, 0.05); border-left: 5px solid #6366f1;"
        label = "Skill Acquisition Phase"
        
        if item["type"] == "project":
            icon = "🛠️"
            bg_style = "background-color: rgba(139, 92, 246, 0.05); border-left: 5px solid #8b5cf6;"
            label = "Portfolio Project Construction"
        elif item["type"] == "readiness":
            icon = "🚀"
            bg_style = "background-color: rgba(16, 185, 129, 0.05); border-left: 5px solid #10b981;"
            label = "Career Entry Readiness"
            
        st.markdown(f"""
        <div class="timeline-item">
            <div class="timeline-node"></div>
            <div style="padding: 20px; border-radius: 12px; {bg_style}">
                <span style="font-size:0.8rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; opacity: 0.8;">{item['month']} — {label}</span>
                <h3 style="margin-top:5px; margin-bottom:10px;">{icon} {item['objective']}</h3>
                <p style="margin: 0; font-size:0.95rem; color:#cbd5e1; line-height:1.5;">{item['details']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Add PDF/Print instructions
    st.info("💡 **Tip for Students:** You can print this page to PDF (Ctrl+P / Cmd+P) to keep a copy of your customized curriculum for academic planning.")

elif active_tab == "Project Recommendations":
    st.markdown("<h1>🛠️ Recommended Portfolio Projects</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Build these structured projects to showcase your competence to employers in the matched career domain.</p>", unsafe_allow_html=True)
    
    career_name = st.session_state.rec_career
    career_details = kb.get_career_details(career_name)
    projects = career_details.get("projects", {})
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='glass-card' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<span class='difficulty-badge' style='background-color:#10b981; color:white;'>Beginner</span>", unsafe_allow_html=True)
        st.subheader(projects["Beginner"]["title"])
        st.write(projects["Beginner"]["description"])
        st.markdown("**Learning Objectives:**")
        for obj in projects["Beginner"]["objectives"]:
            st.markdown(f"- {obj}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<span class='difficulty-badge' style='background-color:#f59e0b; color:white;'>Intermediate</span>", unsafe_allow_html=True)
        st.subheader(projects["Intermediate"]["title"])
        st.write(projects["Intermediate"]["description"])
        st.markdown("**Learning Objectives:**")
        for obj in projects["Intermediate"]["objectives"]:
            st.markdown(f"- {obj}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col3:
        st.markdown("<div class='glass-card' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<span class='difficulty-badge' style='background-color:#ef4444; color:white;'>Advanced</span>", unsafe_allow_html=True)
        st.subheader(projects["Advanced"]["title"])
        st.write(projects["Advanced"]["description"])
        st.markdown("**Learning Objectives:**")
        for obj in projects["Advanced"]["objectives"]:
            st.markdown(f"- {obj}")
        st.markdown("</div>", unsafe_allow_html=True)

elif active_tab == "System Architecture & SDGs":
    st.markdown("<h1>🏛️ Academic System Design & SDGs</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Documentation detailing the agent architecture, knowledge base structure, and Alignment with United Nations SDGs.</p>", unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["🇺🇳 UN Sustainable Development Goals (SDGs)", "⚙️ Agent Architecture & Flow"])
    
    with tab1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📚 Alignment with SDG 4: Quality Education")
        st.markdown(
            "This expert system directly addresses **Target 4.4** of SDG 4, which aims to substantially increase "
            "the number of youth and adults who have relevant skills, including technical and vocational skills, "
            "for employment, decent jobs, and entrepreneurship. By identifying skill gaps and mapping out a personalized "
            "learning roadmap, the agent makes structural pathfinding accessible to any student."
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("💼 Alignment with SDG 8: Decent Work & Economic Growth")
        st.markdown(
            "By matching students to high-value career paths based on their cognitive strengths, logical problem solving, "
            "and mathematics indicators, this tool supports **Target 8.6** (substantially reducing the proportion of youth "
            "not in employment, education, or training) and encourages sustainable economic growth through alignment of "
            "labor skills with technological demand."
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🤖 PEAS Specification")
        st.markdown("Here is the characterization of the Intelligent Agent:")
        
        peas_data = {
            "Dimension": ["Performance Measure", "Environment", "Actuators", "Sensors"],
            "Description": [
                "Accuracy of career recommendations, coverage of skill gaps, clarity of monthly roadmap.",
                "Student input parameters (demographics, interest ratings 1-5, checked skills list).",
                "Visual charts, matching score distributions, HTML timelines, difficulty-tiered projects.",
                "Streamlit web components, sliders, dropdown selection inputs."
            ]
        }
        st.table(pd.DataFrame(peas_data))
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📂 Expert System File Hierarchy")
        st.code("""
ai-career-agent/
│
├── app.py           # Streamlit Presentation Layer & Sensors
├── agent.py         # Knowledge Base, Inference Engine & Roadmaps
├── README.md        # Academic System Documentation
└── requirements.txt # Python Package Dependencies
        """, language="bash")
        st.markdown("</div>", unsafe_allow_html=True)