import logging
from typing import Dict, Any, List
from backend.ai.interfaces import BaseScorer

logger = logging.getLogger(__name__)

class WeightedScoringEngine(BaseScorer):
    def __init__(self):
        logger.info("Initializing Weighted Scoring Engine")
        # Define weights according to requirements
        self.weights = {
            "skill_match": 0.30,
            "experience_match": 0.20,
            "project_relevance": 0.15,
            "domain_match": 0.10,
            "career_growth": 0.10,
            "behavior_signals": 0.10,
            "education": 0.05
        }

    def calculate_score(self, candidate_data: Dict[str, Any], job_data: Dict[str, Any], semantic_score: float) -> Dict[str, Any]:
        """
        Calculates a score between 0 and 100 based on weighted metrics.
        """
        # 1. Skill Match (30%)
        skill_score = self._calc_skill_score(candidate_data.get("top_skills", []), job_data.get("skills", []))
        
        # 2. Experience Match (20%)
        exp_score = self._calc_experience_score(candidate_data.get("overall_experience_years", 0), job_data.get("experience_years", 0))
        
        # 3. Project Relevance (15%)
        proj_score = self._calc_project_relevance(candidate_data.get("projects", []), job_data.get("skills", []))
        
        # 4. Domain Match (10%)
        domain_score = self._calc_domain_match(candidate_data.get("summary", "") + " " + " ".join(candidate_data.get("top_skills", [])), job_data.get("domain", ""))
        
        # 5. Career Growth (10%)
        growth_score = self._calc_career_growth(candidate_data.get("experiences", []))
        
        # 6. Behavior Signals (10%)
        behavior_score = self._calc_behavior_score(candidate_data.get("behavior_signals", []))
        
        # 7. Education (5%)
        edu_score = self._calc_education_score(candidate_data.get("education_level", "Bachelor's Degree"), job_data.get("education", "Bachelor's Degree"))
        
        # Weighted overall calculation
        weighted_total = (
            skill_score * self.weights["skill_match"] +
            exp_score * self.weights["experience_match"] +
            proj_score * self.weights["project_relevance"] +
            domain_score * self.weights["domain_match"] +
            growth_score * self.weights["career_growth"] +
            behavior_score * self.weights["behavior_signals"] +
            edu_score * self.weights["education"]
        )
        
        # Blend in semantic score from reranker (helps fine tune)
        # Reranker score is already a float 0-1, so scale to 100
        semantic_val = float(semantic_score) * 100.0
        # Let overall score be a 80% weighted score + 20% semantic score blend
        final_score = (weighted_total * 0.8) + (semantic_val * 0.2)
        final_score = round(max(0.0, min(100.0, final_score)), 1)
        
        return {
            "overall_score": final_score,
            "breakdown": {
                "skill_match": round(skill_score, 1),
                "experience_match": round(exp_score, 1),
                "project_relevance": round(proj_score, 1),
                "domain_match": round(domain_score, 1),
                "career_growth": round(growth_score, 1),
                "behavior_signals": round(behavior_score, 1),
                "education": round(edu_score, 1),
                "semantic_similarity": round(semantic_val, 1)
            }
        }

    def _calc_skill_score(self, candidate_skills: List[str], job_skills: List[str]) -> float:
        if not job_skills:
            return 80.0 # Default if no job skills defined
        if not candidate_skills:
            return 20.0
            
        cand_set = set(s.lower() for s in candidate_skills)
        job_set = set(s.lower() for s in job_skills)
        
        overlap = cand_set.intersection(job_set)
        
        # Percentage overlap of required skills
        score = (len(overlap) / len(job_set)) * 100.0
        # Give partial credit for keywords in tech_stack not in core list
        return min(100.0, score + (len(overlap) * 5.0))

    def _calc_experience_score(self, candidate_yrs: int, job_required_yrs: int) -> float:
        if job_required_yrs <= 0:
            return 100.0
        if candidate_yrs >= job_required_yrs:
            # Overqualification boost
            return min(100.0, 90.0 + (candidate_yrs - job_required_yrs) * 2.0)
        # Scale score down linearly
        return (candidate_yrs / job_required_yrs) * 90.0

    def _calc_project_relevance(self, projects: List[Dict[str, Any]], job_skills: List[str]) -> float:
        if not projects:
            return 50.0
        if not job_skills:
            return 80.0
            
        # Match project description keywords against job requirements
        matches = 0
        job_skills_lower = [s.lower() for s in job_skills]
        for p in projects:
            desc = p.get("description", "").lower() + " " + p.get("name", "").lower()
            for s in job_skills_lower:
                if s in desc:
                    matches += 1
                    
        score = 50.0 + (matches * 15.0)
        return min(100.0, score)

    def _calc_domain_match(self, text: str, domain: str) -> float:
        if not domain or domain.lower() in ["general", "any", "general technology"]:
            return 100.0
            
        text_lower = text.lower()
        domain_lower = domain.lower()
        
        if domain_lower in text_lower:
            return 100.0
            
        # Check synonyms or keyword mappings
        domain_keywords = {
            "fintech": ["finance", "banking", "payment", "ledger", "stripe", "transaction"],
            "healthcare": ["health", "medical", "hospital", "patient", "clinical", "biotech"],
            "e-commerce": ["shop", "retail", "cart", "checkout", "sales", "merchant"],
            "saas": ["cloud", "software as a service", "subscription", "b2b", "dashboard"],
            "artificial intelligence": ["ai", "machine learning", "ml", "nlp", "vision", "deep learning"]
        }
        
        keywords = domain_keywords.get(domain_lower, [])
        matches = sum(1 for kw in keywords if kw in text_lower)
        if matches > 0:
            return min(95.0, 50.0 + (matches * 20.0))
            
        return 40.0 # Standard partial baseline

    def _calc_career_growth(self, experiences: List[Dict[str, Any]]) -> float:
        if not experiences:
            return 50.0
            
        # Simple heuristics:
        # 1. Multiple jobs indicating progression
        # 2. Titles showing promotion (e.g. going from "Junior" to "Senior" or "Lead")
        score = 70.0
        has_senior = False
        has_junior = False
        
        for exp in experiences:
            title = exp.get("title", "").lower()
            if "senior" in title or "lead" in title or "principal" in title or "architect" in title or "manager" in title:
                has_senior = True
            if "junior" in title or "associate" in title or "intern" in title:
                has_junior = True
                
        if has_senior and has_junior:
            score += 20.0  # Clear progression
        elif has_senior:
            score += 15.0
            
        # Duration stability boost
        if len(experiences) <= 3 and len(experiences) >= 1:
            score += 10.0
            
        return min(100.0, score)

    def _calc_behavior_score(self, behavior_signals: List[Dict[str, Any]]) -> float:
        if not behavior_signals:
            return 75.0 # baseline behavioral score
            
        scores = [sig.get("score", 75.0) for sig in behavior_signals]
        return sum(scores) / len(scores)

    def _calc_education_score(self, candidate_edu: str, job_required_edu: str) -> float:
        edu_hierarchy = {
            "high school": 1,
            "bachelor's degree": 2,
            "master's degree": 3,
            "ph.d.": 4
        }
        
        cand_level = edu_hierarchy.get(candidate_edu.lower(), 2)
        job_level = edu_hierarchy.get(job_required_edu.lower(), 2)
        
        if cand_level >= job_level:
            return 100.0
        elif cand_level == job_level - 1:
            return 80.0
        else:
            return 60.0
Class = WeightedScoringEngine
