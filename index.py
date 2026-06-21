import streamlit as st

def app():
    """Introduction/Home page for Resume Analyzer"""
    
    st.set_page_config(
        page_title="Resume Analyzer - Home",
        page_icon="📃",
        layout="wide"
    )
    
    # Header Section
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("📄 Resume Analyzer")
        st.markdown("### Intelligent Resume Screening & Job Matching Platform")
    
    with col2:
        st.image("https://www.pngmart.com/files/19/CV-Resume-PNG-Free-Download.png", width=100)
    
    st.divider()
    
    # About Section
    st.markdown("""
    ## 🎯 About the Project
    
    **Resume Analyzer** is an AI-powered platform designed to revolutionize the hiring process by automating resume screening and candidate evaluation. 
    It leverages advanced Natural Language Processing (NLP) and machine learning techniques to match candidates with job requirements efficiently and objectively.
    """)
    
    st.divider()
    
    # Key Features
    st.markdown("## ✨ Key Features")
    
    feature_cols = st.columns(3)
    
    with feature_cols[0]:
        st.markdown("""
        ### 🔍 Resume Parsing
        - Extracts candidate information (name, email, phone)
        - Identifies technical skills
        - Supports PDF and DOCX formats
        - Accurate text processing with error handling
        """)
    
    with feature_cols[1]:
        st.markdown("""
        ### 🤖 Intelligent Matching
        - Skill-based matching using semantic similarity
        - Job description alignment analysis
        - AI-powered recommendations
        - Real-time scoring system
        """)
    
    with feature_cols[2]:
        st.markdown("""
        ### 👥 User Management
        - Secure account creation & authentication
        - User profile management
        - Resume upload and tracking
        - Candidate information storage
        """)
    
    st.divider()
    
    # How It Works
    st.markdown("## 🚀 How It Works")
    
    step_cols = st.columns(4)
    
    with step_cols[0]:
        st.markdown("""
        **Step 1: Upload Resume**
        
        Submit a resume in PDF or DOCX format. The system automatically extracts all relevant information.
        """)
    
    with step_cols[1]:
        st.markdown("""
        **Step 2: Job Requirements**
        
        Paste the job description and specify required skills. This helps align the matching criteria.
        """)
    
    with step_cols[2]:
        st.markdown("""
        **Step 3: AI Analysis**
        
        Advanced algorithms analyze skills, experience, and job fit using NLP and ML techniques.
        """)
    
    with step_cols[3]:
        st.markdown("""
        **Step 4: Get Results**
        
        Receive detailed scoring, matched/missing skills, and AI-powered hiring recommendations.
        """)
    
    st.divider()
    
    # Technical Stack
    st.markdown("## 🛠️ Technical Stack")
    
    tech_col1, tech_col2, tech_col3 = st.columns(3)
    
    with tech_col1:
        st.markdown("""
        **Frontend & UI**
        - Streamlit (Web Framework)
        - Streamlit Option Menu (Navigation)
        - HTML/CSS (Custom Styling)
        """)
    
    with tech_col2:
        st.markdown("""
        **NLP & ML**
        - spaCy (NLP Engine)
        - NLTK (Text Processing)
        - Scikit-learn (ML Algorithms)
        - TF-IDF & Cosine Similarity
        """)
    
    with tech_col3:
        st.markdown("""
        **Document Processing**
        - pdfplumber (PDF Extraction)
        - python-docx (DOCX Support)
        - Regular Expressions (Pattern Matching)
        """)
    
    st.divider()
    
    # Scoring System
    st.markdown("## 📊 Scoring System")
    
    st.info("""
    The final score combines three key metrics:
    
    1. **Skill Score (60% weight)**: Measures how many required skills the candidate possesses
    2. **Job Match Score (40% weight)**: Analyzes semantic similarity between resume and job description
    3. **Final Score**: Weighted average of both scores
    
    **Score Interpretation:**
    - 🟢 **80-100%**: Excellent match - Shortlist for interview
    - 🟡 **60-79%**: Good match - Consider for technical screening
    - 🟠 **40-59%**: Partial match - Skill gaps exist
    - 🔴 **Below 40%**: Poor match - Not suitable for this role
    """)
    
    st.divider()
    
    # Core Algorithms
    st.markdown("## 🧠 Core Algorithms")
    
    with st.expander("Smart Skill Matching"):
        st.markdown("""
        Uses spaCy's semantic similarity (threshold: 0.75) to match skills intelligently:
        - Handles skill synonyms and variations
        - Calculates match percentage based on required skills
        - Identifies missing skills for improvement recommendations
        """)
    
    with st.expander("Job Matching (TF-IDF & Cosine Similarity)"):
        st.markdown("""
        Analyzes resume-to-job-description alignment:
        - Converts text to TF-IDF vectors
        - Computes cosine similarity between documents
        - Returns percentage alignment (0-100%)
        """)
    
    with st.expander("Information Extraction"):
        st.markdown("""
        Advanced regex patterns and NLP techniques extract:
        - **Name**: From first line, handles various formats
        - **Email**: Standard email regex pattern
        - **Phone**: Supports Indian phone numbers (+91 format)
        - **Skills**: Matches against predefined skill database
        """)
    
    st.divider()
    
    # Getting Started
    st.markdown("## 🚀 Getting Started")
    
    st.markdown("""
    1. **Create Account** - Sign up for a new account
    2. **Complete Profile** - Add your profile information
    3. **Upload Resume** - Go to Resume Analyzer tab
    4. **Enter Job Details** - Paste job description and required skills
    5. **Analyze** - Click analyze and get instant results!
    """)
    
    st.divider()
    
    # Navigation Guide
    st.markdown("## 📍 Navigation Guide")
    
    nav_cols = st.columns(3)
    
    with nav_cols[0]:
        st.markdown("""
        ### 📊 Resume Analyzer
        - Upload and analyze resumes
        - Match candidates to job descriptions
        - Get detailed scoring and recommendations
        """)
    
    with nav_cols[1]:
        st.markdown("""
        ### 👤 Account
        - Create new account
        - User registration and authentication
        - Account management
        """)
    
    with nav_cols[2]:
        st.markdown("""
        ### 👥 Profile
        - View and edit user profile
        - Manage account settings
        - Personal information management
        """)
    
    st.divider()
    
    # Benefits
    st.markdown("## 💡 Why Use Resume Analyzer?")
    
    benefit_cols = st.columns(2)
    
    with benefit_cols[0]:
        st.markdown("""
        ✅ **Time Saving** - Automate hours of manual resume screening
        
        ✅ **Objective Evaluation** - AI-powered unbiased candidate assessment
        
        ✅ **Better Hiring** - Identify the best-fit candidates efficiently
        
        ✅ **Reduce Bias** - Data-driven decision making
        """)
    
    with benefit_cols[1]:
        st.markdown("""
        ✅ **Skill Insights** - Detailed skill gap analysis
        
        ✅ **Smart Recommendations** - AI suggestions for hiring decisions
        
        ✅ **Easy to Use** - Intuitive interface for quick adoption
        
        ✅ **Scalable** - Handle multiple resumes efficiently
        """)
    
    st.divider()
    
    # Use Cases
    st.markdown("## 📋 Use Cases")
    
    use_case_cols = st.columns(2)
    
    with use_case_cols[0]:
        st.markdown("""
        **HR Departments**
        Streamline recruitment workflow and reduce time-to-hire
        
        **Recruiters**
        Filter candidates objectively and quickly
        """)
    
    with use_case_cols[1]:
        st.markdown("""
        **Job Applicants**
        Self-assess skill alignment with job postings
        
        **Hiring Teams**
        Standardize candidate evaluation across interviewers
        """)
    
    st.divider()
    
    # Contact & Info
    st.markdown("## 📞 Project Information")
    
    info_col1, info_col2 = st.columns(2)
    
    with info_col1:
        st.markdown("""
        **Repository**
        - GitHub: abhiyadav0805/Resume-analyser-
        
        **Features:**
        - Real-time resume analysis
        - AI-powered recommendations
        - Multi-format support (PDF, DOCX)
        """)
    
    with info_col2:
        st.markdown("""
        **Technologies Used**
        - Python 3.x
        - Streamlit
        - spaCy, NLTK, scikit-learn
        
        **Data Security**
        - Secure file handling
        - User authentication
        - Private data storage
        """)
    
    st.divider()
    
    # Footer
    st.markdown("""
    ---
    
    **Ready to revolutionize your hiring process?**
    
    👉 Navigate to **Resume Analyzer** from the sidebar to get started!
    
    *Powered by AI | Built for Efficiency | Designed for Success*
    """)

if __name__ == "__main__":
    app()
