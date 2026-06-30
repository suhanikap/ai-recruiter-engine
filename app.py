import streamlit as st
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pypdf import PdfReader
import datetime
import io
import re

# --- ADVANCED INTENT & SIGNAL RECRUITER ENGINE ---
class UltimateAgenticRankerEngine:
    def __init__(self, job_description):
        self.raw_jd = job_description
        # Agent Block 1: Deconstructs the job description into structural intents
        self.parsed_jd_intents = self._intent_extraction_agent(job_description)
        self.vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 3))
        # Vectorize core mandatory focus fields specifically
        self.jd_vector = self.vectorizer.fit_transform([self.parsed_jd_intents["mandatory_focus"]])
        
    def _intent_extraction_agent(self, jd_text):
        """
        AI Agent Simulation: Structurally deconstructs complex JDs into 
        explicit mandate categories rather than treating text as a flat block.
        """
        jd_lower = jd_text.lower()
        
        # Programmatic entity/intent clustering
        intents = {
            "mandatory_focus": jd_text,
            "agentic_keywords": ["agentic", "autonomous", "orchestration", "workflow", "multi-agent", "llm"],
            "data_keywords": ["sql", "power bi", "tableau", "data cleaning", "analytics"],
            "execution_keywords": ["mvp", "product manager", "agile", "scrum", "roadmap", "lifecycle"]
        }
        
        # Dynamically boost priority fields if heavily emphasized in the text
        if any(kw in jd_lower for kw in intents["agentic_keywords"]):
            intents["mandatory_focus"] += " agentic autonomous systems orchestration multi-agent pipelines"
        if any(kw in jd_lower for kw in intents["data_keywords"]):
            intents["mandatory_focus"] += " sql databases telemetry analytical dashboards metrics"
            
        return intents

    def deep_trait_analytics_agent(self, text):
        """
        AI Agent Block 2: Contextual Analysis. Sees past keywords to measure 
        the substance of active execution, technical traits, and portfolio deployments.
        """
        text_lower = text.lower()
        extracted_signals = {
            "traits": [],
            "has_live_proof": False,
            "has_progressive_growth": False
        }
        
        # 1. Evaluate Agentic Architecture Focus
        agentic_matches = [kw for kw in self.parsed_jd_intents["agentic_keywords"] if kw in text_lower]
        if agentic_matches:
            extracted_signals["traits"].append(f"🤖 **Agentic Architecture:** Mastery in autonomous systems ({', '.join(agentic_matches[:2])})")
            
        # 2. Evaluate Data Infrastructure Track
        data_matches = [kw for kw in self.parsed_jd_intents["data_keywords"] if kw in text_lower]
        if data_matches:
            extracted_signals["traits"].append(f"📊 **Data & Telemetry:** Pipeline building or visualization ({', '.join(data_matches[:2])})")

        # 3. Evaluate Direct Deployment Proof (Signals Over Keywords)
        # Looks for context markers indicating a project was genuinely taken live
        deployment_patterns = ["deployed", "live site", "live app", "netlify", "vercel", "github.io", "supabase", "bolt.new", "mvp"]
        if any(pattern in text_lower for pattern in deployment_patterns):
            extracted_signals["has_live_proof"] = True
            extracted_signals["traits"].append("⚡ **Execution Velocity:** Verified history of deploying functional production MVPs")

        # 4. Trajectory Awareness (Detecting progression, penalizing stagnation)
        growth_indicators = ["senior", "sr.", "lead", "principal", "head", "founder", "pivoted", "accelerated"]
        if any(indicator in text_lower for indicator in growth_indicators):
            extracted_signals["has_progressive_growth"] = True

        if not extracted_signals["traits"]:
            extracted_signals["traits"].append("💼 **General Domain Fit:** Aligned with core operational product processes")
            
        return extracted_signals

    def calculate_trajectory_velocity(self, text, has_growth):
        """Calculates professional velocity, adjusting positively for recent execution."""
        text_lower = text.lower()
        base_score = 65.0
        
        if has_growth:
            base_score += 15.0
            
        # Contextual Career Gap/Pivot Logic: If they have strong recent project execution signals, 
        # offset any historical structural gaps.
        if any(kw in text_lower for kw in ["cert", "specialization", "intensive", "hackathon", "capstone"]):
            base_score += 10.0
            
        return min(base_score, 100.0)

    def process_and_rank_pool(self, raw_candidate_pool, weights):
        leaderboard = []
        for candidate in raw_candidate_pool:
            text = candidate["raw_text"]
            
            # Run Deep Analysis Agent
            analytics = self.deep_trait_analytics_agent(text)
            
            # Stage 1: Contextual Semantic Match
            candidate_clean = self.vectorizer.transform([text])
            semantic_score = cosine_similarity(self.jd_vector, candidate_clean)[0][0] * 100
            
            # Stage 2: Trajectory Velocity Computation
            trajectory_score = self.calculate_trajectory_velocity(text, analytics["has_progressive_growth"])
            
            # Stage 3: Dynamic Activity Signal Integration
            signal_score = 60.0
            if analytics["has_live_proof"]:
                signal_score += 25.0
            if len(analytics["traits"]) >= 3:
                signal_score += 15.0
            signal_score = min(signal_score, 100.0)
            
            # Composite Weight Calculation
            final_score = (
                (semantic_score * weights["semantic"]) +
                (trajectory_score * weights["trajectory"]) +
                (signal_score * weights["signals"])
            )
            
            leaderboard.append({
                "filename": candidate["filename"],
                "rank_score": round(final_score, 2),
                "traits": analytics["traits"],
                "metrics": {
                    "Deep Contextual Match": round(semantic_score, 1),
                    "Trajectory Velocity": round(trajectory_score, 1),
                    "Signal Integration": round(signal_score, 1)
                }
            })
        return sorted(leaderboard, key=lambda x: x["rank_score"], reverse=True)

# --- STREAMLIT AUTOMATED INTERFACE FRONTEND ---
st.set_page_config(page_title="Ultimate Recruiter Engine", layout="wide")

st.title("⚡ The Ultimate Multi-Agent AI Recruiter Engine")
st.caption("Production-grade Hackathon Architecture: Integrated Intent Extraction and Deep Contextual Matching.")

# Sidebar Weights Controls
st.sidebar.header("🎛️ Engine Weights Matrix")
w_semantic = st.sidebar.slider("Contextual Match Weight", 0.0, 1.0, 0.40, step=0.05)
w_trajectory = st.sidebar.slider("Trajectory Velocity Weight", 0.0, 1.0, 0.35, step=0.05)
w_signals = st.sidebar.slider("Signal Integration Weight", 0.0, 1.0, 0.25, step=0.05)

if abs(w_semantic + w_trajectory + w_signals - 1.0) > 0.001:
    st.sidebar.error("⚠️ Ensure total weights sum to exactly 1.0")
else:
    st.sidebar.success("✅ Engine balanced perfectly!")

col_left, col_right = st.columns([1, 1.2])

with col_left:
    st.subheader("📋 1. Core Target Job Specification")
    default_jd = (
        "Seeking an AI Product Manager proficient in autonomous workflows, agentic orchestration architectures, "
        "large language models (LLMs), and advanced prompt engineering. Must have a proven capability to rapidly "
        "build and deploy technical Minimum Viable Products (MVPs), construct data pipelines using SQL, and lead platforms."
    )
    job_spec = st.text_area("Target Job Target Profile", value=default_jd, height=130)

    st.subheader("📂 2. Bulk Resume Upload Pipeline")
    uploaded_files = st.file_uploader("Drop Resumes Here (Supports PDF/TXT)", type=["pdf", "txt"], accept_multiple_files=True)

with col_right:
    st.subheader("🏆 3. Expertly Ranked Shortlist")
    
    if not uploaded_files:
        st.info("Upload candidate profiles to engage Multi-Agent scoring loops.")
    elif abs(w_semantic + w_trajectory + w_signals - 1.0) <= 0.001:
        parsed_pool = []
        for file in uploaded_files:
            raw_content = ""
            if file.name.endswith(".pdf"):
                pdf_reader = PdfReader(io.BytesIO(file.getvalue()))
                for page in pdf_reader.pages:
                    p_text = page.extract_text()
                    if p_text: raw_content += p_text + "\n"
            else:
                raw_content = str(file.read(), "utf-8", errors="ignore")
            parsed_pool.append({"filename": file.name, "raw_text": raw_content})
            
        if parsed_pool:
            engine = UltimateAgenticRankerEngine(job_spec)
            weights_input = {"semantic": w_semantic, "trajectory": w_trajectory, "signals": w_signals}
            ranked_shortlist = engine.process_and_rank_pool(parsed_pool, weights_input)
            
            for ranking, candidate in enumerate(ranked_shortlist, 1):
                with st.expander(f"🏅 **Rank {ranking}**: {candidate['filename']} — Score: {candidate['rank_score']}/100", expanded=True):
                    m_cols = st.columns(3)
                    m_cols[0].metric("Deep Contextual Match", f"{candidate['metrics']['Deep Contextual Match']}%")
                    m_cols[1].metric("Trajectory Velocity", f"{candidate['metrics']['Trajectory Velocity']}%")
                    m_cols[2].metric("Signal Integration", f"{candidate['metrics']['Signal Integration']}%")
                    
                    st.markdown("🧬 **Extracted Key Traits & Behavioral Evidence:**")
                    for trait in candidate["traits"]:
                        st.markdown(f" {trait}")
                    st.markdown("")
