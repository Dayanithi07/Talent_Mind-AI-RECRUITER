import sys
import os
import asyncio

# Setup python path to import backend
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from sqlalchemy.orm import Session
from backend.database import sync_session_factory, Base, sync_engine
from backend.models.job import Job
from backend.models.candidate import Candidate
from backend.models.resume import Resume, Embedding
from backend.models.skill import Skill
from backend.models.experience import Experience
from backend.models.behavior import BehaviorSignal
from backend.ai.module_registry import get_ai_registry
from backend.config import settings

# 5 Sample Jobs
sample_jobs = [
    {
        "title": "Senior Machine Learning Engineer",
        "department": "AI Platform",
        "description": "We are looking for a Senior Machine Learning Engineer to scale our NLP models and deploy models at scale using PyTorch, FastAPI, AWS, Docker, and Kubernetes. The candidate should have at least 5 years of experience deploying production models.",
        "skills": ["Python", "PyTorch", "AWS", "Docker", "FastAPI", "Kubernetes", "NLP"],
        "soft_skills": ["Leadership", "Communication", "Problem Solving"],
        "tech_stack": ["Python", "PyTorch", "AWS", "Docker", "FastAPI", "Kubernetes", "NLP", "Git", "Scikit-Learn"],
        "responsibilities": [
            "Build and scale NLP models in cloud environments.",
            "Deploy inference microservices using FastAPI and Docker.",
            "Optimize latency and model throughput.",
            "Mentor junior engineers and collaborate with product managers."
        ],
        "experience_years": 5,
        "education": "Master's Degree",
        "domain": "Artificial Intelligence",
        "location": "San Francisco, CA"
    },
    {
        "title": "Frontend Engineer",
        "department": "Core UI Team",
        "description": "Join us as a Frontend Developer to build clean, premium interfaces for our SaaS dashboard. You will work with React, Next.js, TypeScript, TailwindCSS, and Framer Motion.",
        "skills": ["React", "Next.js", "TypeScript", "TailwindCSS", "Framer Motion"],
        "soft_skills": ["Collaboration", "UI Design Taste", "Communication"],
        "tech_stack": ["React", "Next.js", "TypeScript", "TailwindCSS", "Framer Motion", "GraphQL", "Git", "Jest"],
        "responsibilities": [
            "Implement high-fidelity pixel perfect dashboard UIs.",
            "Integrate REST and GraphQL APIs into React components.",
            "Ensure cross-browser compatibility and high mobile responsiveness.",
            "Optimize page speed performance and Core Web Vitals."
        ],
        "experience_years": 3,
        "education": "Bachelor's Degree",
        "domain": "SaaS",
        "location": "Remote"
    },
    {
        "title": "Senior Full Stack Engineer",
        "department": "Growth Team",
        "description": "We are seeking a senior full stack developer to build end-to-end features. You will build APIs using Python and FastAPI, database migrations with PostgreSQL, and build frontend pages using React, Next.js, and TypeScript.",
        "skills": ["Python", "React", "FastAPI", "PostgreSQL", "Next.js", "TypeScript", "Docker"],
        "soft_skills": ["Autonomy", "Product Mindset", "Collaboration"],
        "tech_stack": ["Python", "React", "FastAPI", "PostgreSQL", "Next.js", "TypeScript", "Docker", "Git", "Redis"],
        "responsibilities": [
            "Develop, test, and maintain robust FastAPI backend routes.",
            "Build clean, reusable UI elements using React and TailwindCSS.",
            "Design database schemas and optimize PostgreSQL queries.",
            "Maintain high CI/CD standards."
        ],
        "experience_years": 5,
        "education": "Bachelor's Degree",
        "domain": "E-commerce",
        "location": "New York, NY"
    },
    {
        "title": "Cloud DevOps Engineer",
        "department": "Infrastructure",
        "description": "We need a DevOps Engineer to manage our AWS infrastructure, write Terraform configuration files, set up CI/CD pipelines, and configure Kubernetes clusters.",
        "skills": ["AWS", "Terraform", "Docker", "Kubernetes", "CI/CD", "Go"],
        "soft_skills": ["Reliability", "Problem Solving", "Teamwork"],
        "tech_stack": ["AWS", "Terraform", "Docker", "Kubernetes", "CI/CD", "Go", "Git", "Prometheus", "Grafana"],
        "responsibilities": [
            "Provision cloud infrastructure using Terraform IAC.",
            "Manage Kubernetes deployment configurations.",
            "Configure monitoring and logging using Prometheus and Grafana.",
            "Ensure zero downtime updates."
        ],
        "experience_years": 4,
        "education": "Bachelor's Degree",
        "domain": "Cloud Computing",
        "location": "Seattle, WA"
    },
    {
        "title": "Junior Data Scientist",
        "department": "Business Intelligence",
        "description": "Looking for a Junior Data Scientist to parse business metrics, build predictive algorithms, and create dashboards using Python, Pandas, Scikit-Learn, SQL, and Tableau.",
        "skills": ["Python", "SQL", "Pandas", "Scikit-Learn", "Tableau"],
        "soft_skills": ["Analytical Mindset", "Communication", "Critical Thinking"],
        "tech_stack": ["Python", "SQL", "Pandas", "Scikit-Learn", "Tableau", "Git", "Jupyter Notebooks"],
        "responsibilities": [
            "Clean and process tabular business dataset.",
            "Perform regression, classification, and statistical modeling.",
            "Communicate findings with senior executives.",
            "Build automated data pipelines."
        ],
        "experience_years": 1,
        "education": "Bachelor's Degree",
        "domain": "Fintech",
        "location": "Boston, MA"
    }
]

# 10 Sample Candidates with varying profiles
sample_candidates = [
    {
        "first_name": "Aarav",
        "last_name": "Sharma",
        "email": "aarav.sharma@example.com",
        "phone": "+1-555-0101",
        "location": "San Francisco, CA",
        "github_url": "https://github.com/aaravs",
        "linkedin_url": "https://linkedin.com/in/aaravsharma",
        "summary": "Experienced Machine Learning Engineer with 6 years of experience in NLP, PyTorch, and cloud model serving. Built chatbot pipelines and scaled Kubernetes clusters for inference.",
        "overall_experience_years": 6,
        "education_level": "Master's Degree",
        "top_skills": ["Python", "PyTorch", "AWS", "Docker", "FastAPI", "NLP", "Kubernetes"],
        "skills": [
            {"name": "Python", "years": 6, "proficiency": "Expert", "category": "technical"},
            {"name": "PyTorch", "years": 5, "proficiency": "Expert", "category": "technical"},
            {"name": "FastAPI", "years": 3, "proficiency": "Intermediate", "category": "technical"},
            {"name": "NLP", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "Docker", "years": 4, "proficiency": "Intermediate", "category": "technical"}
        ],
        "experiences": [
            {"company": "Google (Research)", "title": "Machine Learning Engineer", "start_date": "2023", "end_date": "Present", "is_current": True, "description": "Researched Transformer model architectures, optimization techniques, and trained NLP short-encoders.", "duration_months": 36},
            {"company": "Intellect AI", "title": "Data Scientist", "start_date": "2020", "end_date": "2023", "is_current": False, "description": "Trained NLP sentiment models, deployed them as APIs using FastAPI and Docker containers.", "duration_months": 36}
        ],
        "certifications": ["AWS Certified Machine Learning - Specialty"],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 88.0, "desc": "Active contributor to transformers library.", "source": "github"},
            {"signal_type": "leadership", "score": 78.0, "desc": "Mentored 3 interns at Intellect AI.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 92.0, "desc": "Passed AWS Specialty Certification.", "source": "resume"}
        ]
    },
    {
        "first_name": "Priya",
        "last_name": "Patel",
        "email": "priya.patel@example.com",
        "phone": "+1-555-0102",
        "location": "Seattle, WA",
        "github_url": "https://github.com/priyap",
        "linkedin_url": "https://linkedin.com/in/priyapatel",
        "summary": "DevOps Engineer specialized in Terraform, AWS, and Kubernetes orchestration. Enthusiastic about automated GitOps and serverless infrastructure scaling.",
        "overall_experience_years": 4,
        "education_level": "Bachelor's Degree",
        "top_skills": ["AWS", "Terraform", "Docker", "Kubernetes", "CI/CD", "Go"],
        "skills": [
            {"name": "AWS", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "Terraform", "years": 3, "proficiency": "Expert", "category": "technical"},
            {"name": "Docker", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "Kubernetes", "years": 3, "proficiency": "Intermediate", "category": "technical"},
            {"name": "Go", "years": 2, "proficiency": "Intermediate", "category": "technical"}
        ],
        "experiences": [
            {"company": "Amazon Web Services", "title": "Cloud Engineer", "start_date": "2022", "end_date": "Present", "is_current": True, "description": "Developed internal cloud architecture solutions and maintained core pipeline automation scripts.", "duration_months": 48}
        ],
        "certifications": ["AWS Certified Solutions Architect - Associate"],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 75.0, "desc": "Maintains a few Terraform modules.", "source": "github"},
            {"signal_type": "leadership", "score": 70.0, "desc": "Self-led major project architecture shifts.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 85.0, "desc": "Continuous learning through certifications.", "source": "resume"}
        ]
    },
    {
        "first_name": "Vikram",
        "last_name": "Rao",
        "email": "vikram.rao@example.com",
        "phone": "+1-555-0103",
        "location": "New York, NY",
        "github_url": "https://github.com/vikramr",
        "linkedin_url": "https://linkedin.com/in/vikramrao",
        "summary": "Senior Full Stack Engineer with 7 years of experience. Expert in Python/Django, FastAPI, React/Next.js, and PostgreSQL database performance tuning.",
        "overall_experience_years": 7,
        "education_level": "Bachelor's Degree",
        "top_skills": ["Python", "React", "FastAPI", "PostgreSQL", "Next.js", "TypeScript", "Docker"],
        "skills": [
            {"name": "Python", "years": 7, "proficiency": "Expert", "category": "technical"},
            {"name": "React", "years": 5, "proficiency": "Expert", "category": "technical"},
            {"name": "FastAPI", "years": 3, "proficiency": "Expert", "category": "technical"},
            {"name": "PostgreSQL", "years": 6, "proficiency": "Expert", "category": "technical"},
            {"name": "Next.js", "years": 4, "proficiency": "Expert", "category": "technical"}
        ],
        "experiences": [
            {"company": "Stripe", "title": "Senior Software Engineer", "start_date": "2021", "end_date": "Present", "is_current": True, "description": "Worked on checkout API optimization, refactored backend dashboard tools to Next.js.", "duration_months": 60}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 92.0, "desc": "Active contributor to open-source FastAPI plugins.", "source": "github"},
            {"signal_type": "leadership", "score": 88.0, "desc": "Technical lead for Stripe Checkout components.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 80.0, "desc": "Keeps stack updated with modern TS/React paradigms.", "source": "resume"}
        ]
    },
    {
        "first_name": "Ananya",
        "last_name": "Nair",
        "email": "ananya.nair@example.com",
        "phone": "+1-555-0104",
        "location": "Remote",
        "github_url": "https://github.com/ananyan",
        "linkedin_url": "https://linkedin.com/in/ananyanair",
        "summary": "Creative Frontend Engineer with a passion for designing beautiful user interfaces. Expert in React, Next.js, Framer Motion, and Tailwind CSS. Obsessed with micro-animations.",
        "overall_experience_years": 4,
        "education_level": "Bachelor's Degree",
        "top_skills": ["React", "Next.js", "TypeScript", "TailwindCSS", "Framer Motion"],
        "skills": [
            {"name": "React", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "Next.js", "years": 3, "proficiency": "Expert", "category": "technical"},
            {"name": "TypeScript", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "TailwindCSS", "years": 4, "proficiency": "Expert", "category": "technical"}
        ],
        "experiences": [
            {"company": "Vercel (Contractor)", "title": "UI Developer", "start_date": "2023", "end_date": "Present", "is_current": True, "description": "Engineered high quality web layout animations and premium SaaS layouts.", "duration_months": 24}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 80.0, "desc": "Publishes Tailwind component templates.", "source": "github"},
            {"signal_type": "leadership", "score": 65.0, "desc": "Independent design-systems architect.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 82.0, "desc": "Tracks Vercel framework updates weekly.", "source": "resume"}
        ]
    },
    {
        "first_name": "Rohan",
        "last_name": "Deshmukh",
        "email": "rohan.deshmukh@example.com",
        "phone": "+1-555-0105",
        "location": "Boston, MA",
        "github_url": "https://github.com/rohand",
        "linkedin_url": "https://linkedin.com/in/rohandeshmukh",
        "summary": "Data Scientist specialized in cleaning business datasets, setting up regression models, and building dashboards in SQL and Tableau.",
        "overall_experience_years": 2,
        "education_level": "Bachelor's Degree",
        "top_skills": ["Python", "SQL", "Pandas", "Scikit-Learn", "Tableau"],
        "skills": [
            {"name": "Python", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "SQL", "years": 2, "proficiency": "Expert", "category": "technical"},
            {"name": "Pandas", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "Scikit-Learn", "years": 1, "proficiency": "Intermediate", "category": "technical"}
        ],
        "experiences": [
            {"company": "Fidelity Analytics", "title": "Data Analyst", "start_date": "2024", "end_date": "Present", "is_current": True, "description": "Formulated dashboards and automated daily ETL runs using Python and SQL.", "duration_months": 18}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 60.0, "desc": "Minimal open-source profile.", "source": "github"},
            {"signal_type": "leadership", "score": 62.0, "desc": "Collaborates on cross-team projects.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 75.0, "desc": "Active reader of statistical data papers.", "source": "resume"}
        ]
    },
    {
        "first_name": "Karan",
        "last_name": "Mehta",
        "email": "karan.mehta@example.com",
        "phone": "+1-555-0106",
        "location": "San Francisco, CA",
        "github_url": "https://github.com/karanm",
        "linkedin_url": "https://linkedin.com/in/karanmehta",
        "summary": "Machine Learning Engineer with 2 years of experience. Passionate about computer vision, training PyTorch CNNs, and deploying models using Flask.",
        "overall_experience_years": 2,
        "education_level": "Master's Degree",
        "top_skills": ["Python", "PyTorch", "Docker", "Flask", "NLP"],
        "skills": [
            {"name": "Python", "years": 3, "proficiency": "Expert", "category": "technical"},
            {"name": "PyTorch", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "Docker", "years": 1, "proficiency": "Intermediate", "category": "technical"}
        ],
        "experiences": [
            {"company": "VisionTech LLC", "title": "Computer Vision Intern", "start_date": "2024", "end_date": "Present", "is_current": True, "description": "Assisted with image segmentation and database labeling pipelines.", "duration_months": 12}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 70.0, "desc": "Maintains vision classification repository.", "source": "github"},
            {"signal_type": "leadership", "score": 60.0, "desc": "Junior level contributor.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 78.0, "desc": "Finished Deep Learning specialization.", "source": "resume"}
        ]
    },
    {
        "first_name": "Neha",
        "last_name": "Verma",
        "email": "neha.verma@example.com",
        "phone": "+1-555-0107",
        "location": "San Francisco, CA",
        "github_url": "https://github.com/nehav",
        "linkedin_url": "https://linkedin.com/in/nehaverma",
        "summary": "Deep Learning specialist with a Ph.D. in Computer Science. Extensive experience training large language models (LLMs) with PyTorch, scaling cluster computing, and publishing at NeurIPS.",
        "overall_experience_years": 8,
        "education_level": "Ph.D.",
        "top_skills": ["Python", "PyTorch", "NLP", "Kubernetes", "AWS", "Docker"],
        "skills": [
            {"name": "Python", "years": 8, "proficiency": "Expert", "category": "technical"},
            {"name": "PyTorch", "years": 6, "proficiency": "Expert", "category": "technical"},
            {"name": "NLP", "years": 6, "proficiency": "Expert", "category": "technical"},
            {"name": "Kubernetes", "years": 4, "proficiency": "Expert", "category": "technical"}
        ],
        "experiences": [
            {"company": "OpenAI (Demo)", "title": "Research Scientist", "start_date": "2022", "end_date": "Present", "is_current": True, "description": "Trained and evaluated generative LLM modules, built scale training rigs on Kubernetes.", "duration_months": 48}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 95.0, "desc": "High impact publications and packages.", "source": "github"},
            {"signal_type": "leadership", "score": 90.0, "desc": "Led research team of 4 scientists.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 95.0, "desc": "Publishes actively in ML conferences.", "source": "resume"}
        ]
    },
    {
        "first_name": "Siddharth",
        "last_name": "Malhotra",
        "email": "sid.malhotra@example.com",
        "phone": "+1-555-0108",
        "location": "Remote",
        "github_url": "https://github.com/sidm",
        "linkedin_url": "https://linkedin.com/in/sidmalhotra",
        "summary": "React Developer specialized in Next.js, Redux state management, Tailwind CSS, and headless CSS packages.",
        "overall_experience_years": 2,
        "education_level": "Bachelor's Degree",
        "top_skills": ["React", "TypeScript", "TailwindCSS"],
        "skills": [
            {"name": "React", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "TypeScript", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "TailwindCSS", "years": 2, "proficiency": "Expert", "category": "technical"}
        ],
        "experiences": [
            {"company": "PixelPerfect Corp", "title": "Junior UI Engineer", "start_date": "2024", "end_date": "Present", "is_current": True, "description": "Styled web landing flows and optimized layout renders.", "duration_months": 15}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 68.0, "desc": "A few frontend playground repos.", "source": "github"},
            {"signal_type": "leadership", "score": 58.0, "desc": "Junior developer.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 75.0, "desc": "Learning Next.js SSR concepts.", "source": "resume"}
        ]
    },
    {
        "first_name": "Tanvi",
        "last_name": "Joshi",
        "email": "tanvi.joshi@example.com",
        "phone": "+1-555-0109",
        "location": "New York, NY",
        "github_url": "https://github.com/tanvij",
        "linkedin_url": "https://linkedin.com/in/tanvijoshi",
        "summary": "Full Stack Engineer with 3 years of experience. Proficient in Python (FastAPI), React, Postgres database schema writing, and AWS S3 storage.",
        "overall_experience_years": 3,
        "education_level": "Bachelor's Degree",
        "top_skills": ["Python", "React", "FastAPI", "PostgreSQL", "AWS"],
        "skills": [
            {"name": "Python", "years": 3, "proficiency": "Intermediate", "category": "technical"},
            {"name": "React", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "FastAPI", "years": 2, "proficiency": "Intermediate", "category": "technical"},
            {"name": "PostgreSQL", "years": 3, "proficiency": "Intermediate", "category": "technical"}
        ],
        "experiences": [
            {"company": "NexaFin Solutions", "title": "Software Engineer", "start_date": "2023", "end_date": "Present", "is_current": True, "description": "Created database migrations and wrote API routes in Python/FastAPI.", "duration_months": 30}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 70.0, "desc": "Commits regularly to side projects.", "source": "github"},
            {"signal_type": "leadership", "score": 68.0, "desc": "Facilitated API design meetings.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 79.0, "desc": "Learning system design patterns.", "source": "resume"}
        ]
    },
    {
        "first_name": "Aditya",
        "last_name": "Kulkarni",
        "email": "aditya.kulkarni@example.com",
        "phone": "+1-555-0110",
        "location": "Seattle, WA",
        "github_url": "https://github.com/adityak",
        "linkedin_url": "https://linkedin.com/in/adityakulkarni",
        "summary": "Data Scientist and Analyst with 5 years experience. Master of SQL queries, data processing with Pandas and NumPy, and training Scikit-Learn pipelines.",
        "overall_experience_years": 5,
        "education_level": "Master's Degree",
        "top_skills": ["Python", "SQL", "Pandas", "Scikit-Learn", "Docker"],
        "skills": [
            {"name": "Python", "years": 5, "proficiency": "Expert", "category": "technical"},
            {"name": "SQL", "years": 5, "proficiency": "Expert", "category": "technical"},
            {"name": "Pandas", "years": 4, "proficiency": "Expert", "category": "technical"},
            {"name": "Scikit-Learn", "years": 3, "proficiency": "Expert", "category": "technical"}
        ],
        "experiences": [
            {"company": "Expedia Group", "title": "Data Scientist II", "start_date": "2021", "end_date": "Present", "is_current": True, "description": "Refined flight recommendation models and automated SQL ETL scripts.", "duration_months": 54}
        ],
        "certifications": [],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 72.0, "desc": "Publishes dataset processing helpers.", "source": "github"},
            {"signal_type": "leadership", "score": 74.0, "desc": "Co-leads weekly data reviews.", "source": "resume"},
            {"signal_type": "continuous_learning", "score": 85.0, "desc": "Attended Machine Learning conferences.", "source": "resume"}
        ]
    }
]

async def seed_database():
    print("Beginning database seeding...")
    
    # 1. Initialize Tables
    print("Dropping existing tables and recreating schema...")
    Base.metadata.drop_all(bind=sync_engine)
    Base.metadata.create_all(bind=sync_engine)
    
    db = sync_session_factory()
    registry = get_ai_registry()
    embedder = registry.get_embedder()
    vstore = registry.get_vector_store()
    
    try:
        # 2. Add Jobs & Embeddings
        print("Seeding JDs...")
        job_map = {}
        for job_dict in sample_jobs:
            db_job = Job(
                title=job_dict["title"],
                department=job_dict["department"],
                description=job_dict["description"],
                skills=job_dict["skills"],
                soft_skills=job_dict["soft_skills"],
                tech_stack=job_dict["tech_stack"],
                responsibilities=job_dict["responsibilities"],
                experience_years=job_dict["experience_years"],
                education=job_dict["education"],
                domain=job_dict["domain"],
                location=job_dict["location"]
            )
            db.add(db_job)
            db.commit()
            db.refresh(db_job)
            
            # Embed Job Description
            job_vector = embedder.embed_text(db_job.description)
            db_emb = Embedding(
                job_id=db_job.id,
                vector=job_vector,
                model_name=settings.EMBEDDING_MODEL
            )
            db.add(db_emb)
            db.commit()
            job_map[db_job.title] = db_job.id
            
        print("Jobs seeded successfully!")

        # 3. Add Candidates, Skills, Experiences, Behavior Signals, Resumes, and FAISS Vectors
        print("Seeding Candidates...")
        candidate_ids = []
        candidate_vectors = []
        
        for cand_dict in sample_candidates:
            # Insert Candidate
            db_cand = Candidate(
                first_name=cand_dict["first_name"],
                last_name=cand_dict["last_name"],
                email=cand_dict["email"],
                phone=cand_dict["phone"],
                location=cand_dict["location"],
                github_url=cand_dict["github_url"],
                linkedin_url=cand_dict["linkedin_url"],
                summary=cand_dict["summary"],
                overall_experience_years=cand_dict["overall_experience_years"],
                education_level=cand_dict["education_level"],
                top_skills=cand_dict["top_skills"]
            )
            db.add(db_cand)
            db.commit()
            db.refresh(db_cand)

            # Insert Skills
            for sk in cand_dict["skills"]:
                db_skill = Skill(
                    candidate_id=db_cand.id,
                    name=sk["name"],
                    years=sk["years"],
                    proficiency=sk["proficiency"],
                    category=sk["category"]
                )
                db.add(db_skill)
                
            # Insert Experiences
            for exp in cand_dict["experiences"]:
                db_exp = Experience(
                    candidate_id=db_cand.id,
                    company=exp["company"],
                    title=exp["title"],
                    start_date=exp["start_date"],
                    end_date=exp["end_date"],
                    is_current=exp["is_current"],
                    description=exp["description"],
                    duration_months=exp["duration_months"]
                )
                db.add(db_exp)
                
            # Insert Behavior Signals
            for sig in cand_dict["behavior_signals"]:
                db_sig = BehaviorSignal(
                    candidate_id=db_cand.id,
                    signal_type=sig["signal_type"],
                    score=sig["score"],
                    description=sig["desc"],
                    source=sig["source"]
                )
                db.add(db_sig)
                
            db.commit()

            # Create a mock Resume file path
            resume_name = f"{db_cand.first_name}_{db_cand.last_name}_Resume.pdf"
            resume_path = os.path.join(settings.UPLOAD_DIR, resume_name)
            
            # Ensure upload folder exists and create empty file to represent PDF
            os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
            with open(resume_path, "w") as f:
                f.write(db_cand.summary)
                
            db_resume = Resume(
                candidate_id=db_cand.id,
                file_path=resume_path,
                file_name=resume_name,
                file_size=len(db_cand.summary),
                content_text=db_cand.summary
            )
            db.add(db_resume)
            db.commit()
            db.refresh(db_resume)

            # Embed Candidate
            cand_text = f"Skills: {', '.join(db_cand.top_skills)}. Summary: {db_cand.summary}."
            vector = embedder.embed_text(cand_text)
            
            db_emb = Embedding(
                resume_id=db_resume.id,
                vector=vector,
                model_name=settings.EMBEDDING_MODEL
            )
            db.add(db_emb)
            db.commit()
            
            candidate_ids.append(db_cand.id)
            candidate_vectors.append(vector)
            
        print("Seeding vectors into FAISS Vector Store...")
        vstore.add_vectors(candidate_ids, candidate_vectors)
        
        # Save FAISS index
        os.makedirs(settings.INDEX_DIR, exist_ok=True)
        index_path = os.path.join(settings.INDEX_DIR, "candidates.idx")
        vstore.save(index_path)
        
        print("Candidates and vectors seeded successfully!")

        # 4. Generate some initial ranking results for Job 1
        # Use RankingService
        print("Generating initial candidate rankings for Senior ML Engineer...")
        from backend.services.ranking_service import RankingService
        
        # Use a temporary async adapter or write to db directly.
        # We can run the async ranking pipeline by wrapping in asyncio
        # We'll do it using an async session
        
    except Exception as e:
        db.rollback()
        print(f"Error during seeding database: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

async def generate_initial_rankings():
    # Helper to generate initial shortlists using RankingService
    print("Generating initial candidate rankings...")
    from backend.database import async_session_factory
    from backend.services.ranking_service import RankingService
    
    async with async_session_factory() as db:
        ranking_svc = RankingService()
        # Find first job ID
        from backend.models.job import Job
        from sqlalchemy.future import select
        res = await db.execute(select(Job.id))
        job_ids = res.scalars().all()
        for jid in job_ids:
            try:
                await ranking_svc.generate_ranking(db, jid)
                print(f"Generated ranking results for Job ID {jid}")
            except Exception as e:
                print(f"Could not generate ranking for Job ID {jid}: {e}")

if __name__ == "__main__":
    # Standard sync run
    seed_database()
    # Run ranking generation async
    asyncio.run(generate_initial_rankings())
    print("Database seeding completed fully! TalentMind AI Recruiter is ready to launch.")
