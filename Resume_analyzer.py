import streamlit as st 
import nltk
import spacy
import base64
nltk.download('stopwords') 
nlp=spacy.load('en_core_web_sm')

import streamlit.components.v1 as components


from nltk.tokenize import word_tokenize
import pdfplumber
from docx import Document
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


import io, random


SKILLS_DB = [
    "python","java","c++","sql","machine learning","data science",
    "html","css","javascript","react","django","flask",
    "tensorflow","pandas","numpy","deep learning","nlp"
]
def show_pdf(file_path):
    with open(file_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    
    pdf_display = F'<iframe src="data:application/pdf;base64,{base64_pdf}" width="700" height="1000" type="application/pdf"></iframe>'
    st.markdown(pdf_display, unsafe_allow_html=True)
def extract_text(file):

    
    
    text = ""

    try:
        if hasattr(file, "read"):
            file.seek(0)
            file_bytes = file.read()
            file_stream = io.BytesIO(file_bytes)
            file_type = file.name.lower()
        else:
            file_stream = file
            file_type = str(file).lower()

        # ---------------- PDF ----------------
        if "pdf" in file_type:
            with pdfplumber.open(file_stream) as pdf:
                for page in pdf.pages:
                    t = page.extract_text()
                    if t:
                        text += t + "\n"

        # ---------------- DOCX ----------------
        elif "docx" in file_type:
            doc = Document(file_stream)
            for para in doc.paragraphs:
                text += para.text + "\n"

    except Exception as e:
        print("ERROR:", e)

    return text.strip()


    
def extract_email(text):
  
    matches = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    return matches[0] if matches else None
def extract_phone(text):
  
    matches = re.findall(r'(?:\+91[\-\s]?)?[6-9]\d{9}', text)
    return matches[0] if matches else None
def extract_name(text):
    lines = text.split("\n")
    lines = [l.strip() for l in lines if l.strip()]

    first_line = lines[0] if lines else None

    if not first_line:
        return None

    
    # Pattern: single chars separated by spaces
    if re.match(r'^([A-Za-z]\s){2,}[A-Za-z]+$', first_line.strip()):
        # Remove spaces between individual letters
        compact = re.sub(r'(?<=[A-Za-z]) (?=[A-Za-z])', '', first_line.strip())
        return compact.title()  

    # Normal name fallback
    if any(c.isdigit() for c in first_line) or len(first_line.split()) > 5:
        return None

    return first_line.title()
def extract_skills(text):
    text = text.lower()

    skills_found = []
    for skill in SKILLS_DB:
        if skill in text:
            skills_found.append(skill)

    return list(set(skills_found))
def parse_resume(file):
    text = extract_text(file)

    if not text or not text.strip():
        return {
            "name": None,
            "email": None,
            "phone": None,
            "skills": [],
            "text": "",
            "error": "No text extracted"
        }

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "text": text
        }
# -------------------------------
# Helper: convert string → list
# -------------------------------
def get_skills_list(skills):
    # ❌ If someone passes function by mistake
    if callable(skills):
        print("⚠️ Error: function passed instead of skills list")
        return []

    if isinstance(skills, str):
        return [s.strip().lower() for s in skills.split(",") if s.strip()]

    return [s.lower() for s in skills]


# -------------------------------
# MAIN FUNCTION
# -------------------------------
def smart_skill_match(resume_skills, required_skills):
    # Convert inputs safely
    resume_skills = get_skills_list(resume_skills)
    required_skills = get_skills_list(required_skills)

    if not resume_skills or not required_skills:
        return 0, [], required_skills

    # Preprocess once (efficient)
    res_docs = [nlp(res) for res in resume_skills]

    matched = []
    missing = []

    for req in required_skills:
        req_doc = nlp(req)
        found = False

        for res_doc in res_docs:
            if req_doc.similarity(res_doc) > 0.75:
                matched.append(req)
                found = True
                break

        if not found:
            missing.append(req)

    score = (len(matched) / len(required_skills)) * 100

    return round(score, 2), matched, missing


# -------------------------------
# JOB MATCHING (Document Similarity)
# -------------------------------
def job_match(resume_text, job_desc):
    # Ensure both are strings
    resume_text = str(resume_text)
    job_desc = str(job_desc)
    
    if not resume_text.strip() or not job_desc.strip():
        return 0.0

    tfidf = TfidfVectorizer(stop_words='english')
    vectors = tfidf.fit_transform([resume_text, job_desc])
    similarity = cosine_similarity(vectors)[0][1]
    return round(similarity * 100, 2)




def show_candidate_card(name, email, skill_score, job_match, final_score,
                         matched_skills, missing_skills, suggestion_text):

    initials = "".join([w[0].upper() for w in name.split()[:2]])
    matched_pills = "".join([f'<span class="pill pill-green">{s}</span>' for s in matched_skills])
    missing_pills = "".join([f'<span class="pill pill-red">{s}</span>' for s in missing_skills])

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ background: #121212; padding: 16px; font-family: 'Segoe UI', sans-serif; }}
        .card {{
            background: #1e1e1e;
            border-radius: 16px;
            padding: 28px;
            color: #ffffff;
        }}
        .section-label {{
            font-size: 11px;
            letter-spacing: 0.12em;
            color: #666;
            text-transform: uppercase;
            margin-bottom: 16px;
        }}
        .avatar-row {{ display: flex; align-items: center; gap: 14px; margin-bottom: 22px; }}
        .avatar {{
            width: 52px; height: 52px;
            border-radius: 50%;
            background: #1a3028;
            color: #4ecb8d;
            display: flex; align-items: center; justify-content: center;
            font-size: 16px; font-weight: 700;
            flex-shrink: 0;
        }}
        .candidate-name {{ font-size: 18px; font-weight: 600; color: #fff; margin-bottom: 4px; }}
        .candidate-email {{ font-size: 13px; color: #888; }}
        .metrics-row {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 24px;
        }}
        .metric-box {{ background: #2a2a2a; border-radius: 10px; padding: 14px 16px; }}
        .metric-label {{ font-size: 12px; color: #888; margin-bottom: 6px; }}
        .metric-value {{ font-size: 26px; font-weight: 600; color: #fff; margin-bottom: 10px; }}
        .progress-track {{ height: 4px; border-radius: 2px; background: #3a3a3a; overflow: hidden; }}
        .progress-fill {{ height: 100%; border-radius: 2px; }}
        .divider {{ border: none; border-top: 1px solid #2e2e2e; margin: 20px 0; }}
        .skills-label {{ font-size: 13px; color: #888; margin-bottom: 10px; }}
        .pills-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }}
        .pill {{ padding: 5px 14px; border-radius: 999px; font-size: 12px; border: 1px solid; }}
        .pill-green {{ background: #0f2119; color: #4ecb8d; border-color: #1e4d30; }}
        .pill-red   {{ background: #231212; color: #f07070; border-color: #4d1e1e; }}
        .suggestion-label {{ font-size: 13px; color: #888; margin-bottom: 10px; }}
        .suggestion-box {{
            background: #2a2a2a;
            border-radius: 10px;
            padding: 16px 18px;
            font-size: 14px;
            line-height: 1.75;
            color: #ddd;
        }}
    </style>
    </head>
    <body>
    <div class="card">
        <div class="section-label">Candidate Overview</div>

        <div class="avatar-row">
            <div class="avatar">{initials}</div>
            <div>
                <div class="candidate-name">{name}</div>
                <div class="candidate-email">{email}</div>
            </div>
        </div>

        <div class="metrics-row">
            <div class="metric-box">
                <div class="metric-label">Skill score</div>
                <div class="metric-value">{skill_score}%</div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{skill_score}%; background:#4ecb8d;"></div>
                </div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Job match</div>
                <div class="metric-value">{job_match}%</div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{job_match}%; background:#4a90d9;"></div>
                </div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Final score</div>
                <div class="metric-value">{final_score}%</div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{final_score}%; background:#9b7fe8;"></div>
                </div>
            </div>
        </div>

        <hr class="divider">

        <div class="skills-label">Matched skills</div>
        <div class="pills-row">{matched_pills}</div>

        <div class="skills-label">Missing skills</div>
        <div class="pills-row">{missing_pills}</div>

        <hr class="divider">

        <div class="suggestion-label">AI suggestion</div>
        <div class="suggestion-box">{suggestion_text}</div>
    </div>
    </body>
    </html>
    """

    
    components.html(html, height=700, scrolling=True)
def ai_suggestion(name, skill_score, job_similarity, matched_skills, missing_skills, final_score):
    
    # Build a dynamic suggestion based on scores
    suggestions = []

    # Overall verdict
    if final_score >= 80:
        verdict = f"{name} is an excellent match for this role."
    elif final_score >= 60:
        verdict = f"{name} is a good candidate with some gaps to address."
    elif final_score >= 40:
        verdict = f"{name} is a partial match — significant skill gaps exist."
    else:
        verdict = f"{name} does not appear to be a strong match for this role."

    suggestions.append(verdict)

    # Skill feedback
    if matched_skills:
        suggestions.append(
            f"They have strong coverage in: {', '.join(matched_skills)}."
        )

    if missing_skills:
        suggestions.append(
            f"To improve their profile, they should learn: {', '.join(missing_skills)}."
        )

    # Job match feedback
    if job_similarity < 40:
        suggestions.append(
            "Their resume language does not closely align with the job description — "
            "they should tailor their resume keywords to better match the role."
        )
    elif job_similarity >= 70:
        suggestions.append(
            "Their resume language closely mirrors the job description, which is a good sign."
        )

    # Final hiring recommendation
    if final_score >= 75:
        suggestions.append("Recommendation: Shortlist for interview.")
    elif final_score >= 50:
        suggestions.append("Recommendation: Consider for a technical screening round first.")
    else:
        suggestions.append("Recommendation: Not suitable for this role at this time.")

    return " ".join(suggestions)

def app():
    # Initialize session state variables if not present
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    
    # Check if user is logged in
    if not st.session_state.logged_in:
        st.error("❌ Please login first to use the Resume Analyzer")
        st.info("📍 Go to the **Account** tab to login or sign up")
        st.stop()
    
    st.title(f"👋 Welcome {st.session_state.user_name}")
    st.markdown("---")
    
    pdf_file = st.file_uploader("Upload your Resume", type="pdf")
    job_desc = st.text_area("Paste Job Description")
    required_skills = st.text_input("Enter Required Skills (comma separated)")
    button = st.button("Analyze")
    suggestion=""
    if button :

        if pdf_file is not None:
            save_pdf_file_path = 'uploaded_resumes/' + pdf_file.name
            with open(save_pdf_file_path, "wb") as f:
             f.write(pdf_file.getbuffer())
            show_pdf(save_pdf_file_path)

       
            data = parse_resume(save_pdf_file_path)

            st.subheader("👤 Candidate Info")
            st.write(f"Name: {data['name']}")
            st.write(f"Email: {data['email']}")
            st.write(f"Phone: {data['phone']}")

            st.subheader("🛠 Skills Found")
            st.write(data["skills"])

            required = [s.strip().lower() for s in required_skills.split(",")] if required_skills else []

         # ✅ Using already-parsed data directly 
            score, matched, missing = smart_skill_match(data["skills"], required)
            similarity = job_match(data["text"], job_desc) if job_desc else 0.0
            final_score = round((score * 0.6) + (similarity * 0.4), 2)

            st.subheader("📊 Match Results")
            st.info(f"🛠 Skills Matched: {matched}")
            st.write(f"📊 Skill Score: {score}%")
            st.write(f"📈 Job Match: {similarity}%")
            st.write(f"🔥 Final Score: {final_score}%")
        
        
            st.progress(final_score/100)

            st.write(f"❌ Missing Skills: ",[missing])
            st.subheader("AI Suggestion")
            st.info(suggestion)
            suggestion = ai_suggestion(
                name=data["name"],
                skill_score=score,
                job_similarity=similarity,
                matched_skills=matched,
                missing_skills=missing,
                final_score=final_score)


                
            show_candidate_card(
            name        = data["name"],
            email       = data["email"],
            skill_score = score,
            job_match   = similarity,
            final_score = final_score,
            matched_skills = matched,
            missing_skills = missing,
            suggestion_text = suggestion   # from your ai_suggestion() function
)

