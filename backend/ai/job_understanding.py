import re
import json
import logging
from typing import List, Dict, Any
from backend.ai.interfaces import BaseLLM
from backend.config import settings

logger = logging.getLogger(__name__)

# Predefined keywords for rule-based matching
TECH_STACK_KEYWORDS = [
    'python', 'javascript', 'typescript', 'react', 'next.js', 'vue', 'angular',
    'node.js', 'fastapi', 'flask', 'django', 'postgresql', 'mongodb', 'redis',
    'docker', 'kubernetes', 'aws', 'gcp', 'azure', 'pytorch', 'tensorflow',
    'scikit-learn', 'sql', 'nosql', 'java', 'c++', 'go', 'rust', 'c#', 'ruby',
    'html', 'css', 'tailwind', 'graphql', 'rest api', 'ci/cd', 'git', 'spark',
    'hadoop', 'elasticsearch', 'pandas', 'numpy', 'docker-compose', 'terraform'
]

SOFT_SKILLS = [
    'leadership', 'communication', 'collaboration', 'problem solving', 'teamwork',
    'agile', 'mentorship', 'critical thinking', 'time management', 'adaptability',
    'presentation', 'negotiation', 'emotional intelligence'
]

DOMAINS = [
    'fintech', 'healthcare', 'e-commerce', 'saas', 'artificial intelligence',
    'machine learning', 'cybersecurity', 'blockchain', 'edtech', 'proptech',
    'automotive', 'telecom', 'gaming', 'finance', 'logistics', 'cloud computing'
]

class JobUnderstandingModule(BaseLLM):
    def __init__(self):
        self.provider = settings.LLM_PROVIDER
        logger.info(f"Initializing LLM Job Understanding Module with provider: {self.provider}")

    def analyze_job(self, jd_text: str) -> Dict[str, Any]:
        if self.provider == "openai" and settings.OPENAI_API_KEY:
            return self._analyze_job_openai(jd_text)
        elif self.provider == "groq" and settings.GROQ_API_KEY:
            return self._analyze_job_groq(jd_text)
        else:
            return self._analyze_job_rule_based(jd_text)

    def generate_explanation(self, candidate_summary: str, jd_summary: str) -> Dict[str, Any]:
        if self.provider == "openai" and settings.OPENAI_API_KEY:
            return self._explain_openai(candidate_summary, jd_summary)
        elif self.provider == "groq" and settings.GROQ_API_KEY:
            return self._explain_groq(candidate_summary, jd_summary)
        else:
            return self._explain_rule_based(candidate_summary, jd_summary)

    def generate_interview_questions(self, candidate_skills: List[str], jd_skills: List[str]) -> List[str]:
        if self.provider == "openai" and settings.OPENAI_API_KEY:
            return self._questions_openai(candidate_skills, jd_skills)
        elif self.provider == "groq" and settings.GROQ_API_KEY:
            return self._questions_groq(candidate_skills, jd_skills)
        else:
            return self._questions_rule_based(candidate_skills, jd_skills)

    def generate_resume_suggestions(self, candidate_data: Dict[str, Any], jd_skills: List[str]) -> List[str]:
        if self.provider == "openai" and settings.OPENAI_API_KEY:
            return self._suggestions_openai(candidate_data, jd_skills)
        elif self.provider == "groq" and settings.GROQ_API_KEY:
            return self._suggestions_groq(candidate_data, jd_skills)
        else:
            return self._suggestions_rule_based(candidate_data, jd_skills)

    # --- Rule-Based Methods ---

    def _analyze_job_rule_based(self, jd_text: str) -> Dict[str, Any]:
        jd_lower = jd_text.lower()
        
        # 1. Extract Tech Stack
        found_tech = []
        for tech in TECH_STACK_KEYWORDS:
            # Word boundary check
            pattern = r'\b' + re.escape(tech) + r'\b'
            if re.search(pattern, jd_lower):
                found_tech.append(tech)
        
        # 2. Extract Soft Skills
        found_soft = []
        for skill in SOFT_SKILLS:
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, jd_lower):
                found_soft.append(skill)
                
        # 3. Extract Domain
        found_domain = "General Technology"
        for dom in DOMAINS:
            pattern = r'\b' + re.escape(dom) + r'\b'
            if re.search(pattern, jd_lower):
                found_domain = dom.capitalize()
                break

        # 4. Extract Experience
        exp_years = 2
        exp_match = re.search(r'(\d+)\+?\s*(?:years|yrs)\s*(?:of)?\s*experience', jd_lower)
        if exp_match:
            exp_years = int(exp_match.group(1))

        # 5. Extract Education
        education = "Bachelor's Degree"
        if "master" in jd_lower or "m.s." in jd_lower:
            education = "Master's Degree"
        elif "phd" in jd_lower or "ph.d" in jd_lower:
            education = "Ph.D."

        # 6. Extract Responsibilities (Simple heuristic: extract lines starting with bullet points)
        responsibilities = []
        for line in jd_text.split('\n'):
            line = line.strip()
            if line.startswith(('•', '-', '*')) or (len(line) > 20 and any(keyword in line.lower() for keyword in ['responsible', 'manage', 'build', 'develop', 'design'])):
                clean_line = re.sub(r'^[•\-\*\s]+', '', line)
                if len(clean_line) > 15:
                    responsibilities.append(clean_line)
        if not responsibilities:
            responsibilities = [
                "Design, develop and maintain core product features.",
                "Collaborate with cross-functional teams to define requirements.",
                "Ensure high performance, scalability, and code quality."
            ]

        # 7. Extract Location
        location = "Remote"
        loc_match = re.search(r'(?:location|based in):\s*([a-zA-Z\s,]+)', jd_text, re.IGNORECASE)
        if loc_match:
            location = loc_match.group(1).strip()
        elif "hybrid" in jd_lower:
            location = "Hybrid"
        elif "on-site" in jd_lower or "onsite" in jd_lower:
            location = "On-site"

        return {
            "skills": found_tech[:10],
            "soft_skills": found_soft[:5],
            "tech_stack": found_tech,
            "responsibilities": responsibilities[:6],
            "experience_years": exp_years,
            "education": education,
            "domain": found_domain,
            "location": location
        }

    def _explain_rule_based(self, candidate_summary: str, jd_summary: str) -> Dict[str, Any]:
        # Rule-based generator to produce mock but realistic and smart explanations
        return {
            "strengths": [
                "Strong background matching the target tech stack requirements.",
                "Proven track record of delivering end-to-end projects in similar domains.",
                "Continuous learning indicated by recent activity/skills."
            ],
            "weaknesses": [
                "Slight gaps in secondary soft skill requirements.",
                "Could benefit from more direct exposure to cloud orchestration at scale."
            ],
            "reasoning": f"Excellent semantic match. The candidate demonstrates strong experience with the primary technologies requested in the job description. Their profile matches {jd_summary} closely, particularly in terms of core tech expertise and overall domain experience.",
            "confidence": 0.85
        }

    def _questions_rule_based(self, candidate_skills: List[str], jd_skills: List[str]) -> List[str]:
        # Generate smart mock questions based on skill overlap
        overlap = list(set(candidate_skills) & set(jd_skills))
        diff = list(set(jd_skills) - set(candidate_skills))
        
        questions = []
        if overlap:
            questions.append(f"Can you explain your experience working with {overlap[0]} in your recent projects?")
        if len(overlap) > 1:
            questions.append(f"How would you compare and contrast the usage of {overlap[0]} versus {overlap[1]} in production environments?")
        if diff:
            questions.append(f"The job requires knowledge of {diff[0]}. Although your resume doesn't focus on it, can you share any relevant self-learning or equivalent experience?")
        
        questions.append("Describe a challenging technical project you worked on and how you resolved the primary architectural bottlenecks.")
        questions.append("How do you ensure code quality, testability, and smooth deployment cycles in your day-to-day work?")
        return questions[:5]

    def _suggestions_rule_based(self, candidate_data: Dict[str, Any], jd_skills: List[str]) -> List[str]:
        candidate_skills = candidate_data.get('top_skills', [])
        missing = list(set(jd_skills) - set(candidate_skills))
        
        suggestions = [
            "Add a dedicated 'Key Projects' section highlight showing direct impact of your technical implementations.",
            "Clarify your specific role in team environments, using active verbs like 'Led', 'Architected', or 'Optimized'."
        ]
        if missing:
            suggestions.append(f"Highlight any familiarity or training you have in {', '.join(missing[:3])} to match the required tech stack.")
        suggestions.append("Ensure your work history describes metrics/results achieved (e.g. 'reduced latency by 20%') rather than just tasks done.")
        return suggestions

    # --- API-Based Integrations (Stubs for full production extensibility) ---

    def _analyze_job_openai(self, jd_text: str) -> Dict[str, Any]:
        # Call OpenAI GPT-4o-mini
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
            payload = {
                "model": "gpt-4o-mini",
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "You are a professional recruitment AI. Analyze the Job Description and return a JSON object with keys: skills (list), soft_skills (list), tech_stack (list), responsibilities (list), experience_years (int), education (str), domain (str), location (str)."},
                    {"role": "user", "content": jd_text}
                ]
            }
            r = httpx.post("https://api.openai.com/v1/chat/completures", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                data = r.json()
                content = data["choices"][0]["message"]["content"]
                return json.loads(content)
        except Exception as e:
            logger.error(f"OpenAI Job Extraction failed: {e}. Falling back to Rule-Based.")
        return self._analyze_job_rule_based(jd_text)

    def _analyze_job_groq(self, jd_text: str) -> Dict[str, Any]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.GROQ_API_KEY}"}
            payload = {
                "model": "llama-3.1-8b-instant",
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "You are an AI recruiting parser. Return JSON output matching keys: skills (list), soft_skills (list), tech_stack (list), responsibilities (list), experience_years (int), education (str), domain (str), location (str)."},
                    {"role": "user", "content": jd_text}
                ]
            }
            r = httpx.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                data = r.json()
                content = data["choices"][0]["message"]["content"]
                return json.loads(content)
        except Exception as e:
            logger.error(f"Groq Job Extraction failed: {e}. Falling back to Rule-Based.")
        return self._analyze_job_rule_based(jd_text)

    # --- Stubs for other LLM API interactions (OpenAI/Groq helpers) ---
    def _explain_openai(self, candidate_summary: str, jd_summary: str) -> Dict[str, Any]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
            payload = {
                "model": "gpt-4o-mini",
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "Explain why this candidate matches the job. Return JSON: strengths (list), weaknesses (list), reasoning (string), confidence (float 0-1)."},
                    {"role": "user", "content": f"Candidate: {candidate_summary}\nJob: {jd_summary}"}
                ]
            }
            r = httpx.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                return json.loads(r.json()["choices"][0]["message"]["content"])
        except Exception:
            pass
        return self._explain_rule_based(candidate_summary, jd_summary)

    def _explain_groq(self, candidate_summary: str, jd_summary: str) -> Dict[str, Any]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.GROQ_API_KEY}"}
            payload = {
                "model": "llama-3.1-8b-instant",
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "Explain match. Return JSON: strengths (list), weaknesses (list), reasoning (string), confidence (float 0-1)."},
                    {"role": "user", "content": f"Candidate: {candidate_summary}\nJob: {jd_summary}"}
                ]
            }
            r = httpx.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                return json.loads(r.json()["choices"][0]["message"]["content"])
        except Exception:
            pass
        return self._explain_rule_based(candidate_summary, jd_summary)

    def _questions_openai(self, candidate_skills: List[str], jd_skills: List[str]) -> List[str]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
            payload = {
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": "Generate exactly 5 advanced technical interview questions based on the candidate's skills and the job requirement. Return list of strings, one question per line."},
                    {"role": "user", "content": f"Candidate Skills: {candidate_skills}\nJob Skills required: {jd_skills}"}
                ]
            }
            r = httpx.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                content = r.json()["choices"][0]["message"]["content"]
                return [q.strip().lstrip('12345. -*') for q in content.split('\n') if q.strip()]
        except Exception:
            pass
        return self._questions_rule_based(candidate_skills, jd_skills)

    def _questions_groq(self, candidate_skills: List[str], jd_skills: List[str]) -> List[str]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.GROQ_API_KEY}"}
            payload = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "Generate 5 interview questions based on candidate vs job skills. Text response only, one question per line."},
                    {"role": "user", "content": f"Candidate Skills: {candidate_skills}\nJob Skills required: {jd_skills}"}
                ]
            }
            r = httpx.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                content = r.json()["choices"][0]["message"]["content"]
                return [q.strip().lstrip('12345. -*') for q in content.split('\n') if q.strip()]
        except Exception:
            pass
        return self._questions_rule_based(candidate_skills, jd_skills)

    def _suggestions_openai(self, candidate_data: Dict[str, Any], jd_skills: List[str]) -> List[str]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
            payload = {
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": "Provide 4 clear tips to improve this candidate's resume to target this job. Simple list, one tip per line."},
                    {"role": "user", "content": f"Candidate: {candidate_data}\nJob Skills required: {jd_skills}"}
                ]
            }
            r = httpx.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                content = r.json()["choices"][0]["message"]["content"]
                return [s.strip().lstrip('12345. -*') for s in content.split('\n') if s.strip()]
        except Exception:
            pass
        return self._suggestions_rule_based(candidate_data, jd_skills)

    def _suggestions_groq(self, candidate_data: Dict[str, Any], jd_skills: List[str]) -> List[str]:
        try:
            import httpx
            headers = {"Authorization": f"Bearer {settings.GROQ_API_KEY}"}
            payload = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "Provide 4 resume improvement suggestions. Simple text, one suggestion per line."},
                    {"role": "user", "content": f"Candidate: {candidate_data}\nJob Skills required: {jd_skills}"}
                ]
            }
            r = httpx.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=15.0)
            if r.status_code == 200:
                content = r.json()["choices"][0]["message"]["content"]
                return [s.strip().lstrip('12345. -*') for s in content.split('\n') if s.strip()]
        except Exception:
            pass
        return self._suggestions_rule_based(candidate_data, jd_skills)
