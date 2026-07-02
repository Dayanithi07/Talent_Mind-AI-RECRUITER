import sys
import os

# Setup python path to import backend
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.ai.scoring_engine import WeightedScoringEngine

def test_scoring_engine_math():
    scorer = WeightedScoringEngine()
    
    # Mock data
    candidate = {
        "id": 1,
        "first_name": "Test",
        "last_name": "User",
        "top_skills": ["Python", "React", "FastAPI"],
        "overall_experience_years": 5,
        "education_level": "Master's Degree",
        "projects": [
            {"name": "ML Inference", "description": "FastAPI with Python"}
        ],
        "experiences": [
            {"title": "Senior Engineer", "company": "Tech Corp"}
        ],
        "behavior_signals": [
            {"signal_type": "open_source", "score": 90.0}
        ]
    }
    
    job = {
        "title": "ML Engineer",
        "skills": ["Python", "FastAPI"],
        "experience_years": 4,
        "domain": "Artificial Intelligence",
        "education": "Bachelor's Degree"
    }
    
    res = scorer.calculate_score(candidate, job, semantic_score=0.85)
    
    print("Scoring Results:")
    print(f"Overall Score: {res['overall_score']}")
    print(f"Breakdown: {res['breakdown']}")
    
    # Assertions
    assert 0.0 <= res["overall_score"] <= 100.0
    assert "skill_match" in res["breakdown"]
    assert "experience_match" in res["breakdown"]
    
    print("Test passed successfully!")

if __name__ == "__main__":
    test_scoring_engine_math()
