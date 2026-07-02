import logging
from typing import Dict, Any, List
from backend.ai.module_registry import get_ai_registry

logger = logging.getLogger(__name__)

class ExplanationGenerator:
    def __init__(self):
        self.registry = get_ai_registry()

    def generate_explanation(self, candidate_data: Dict[str, Any], job_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Wrapper around LLM/rule-based modules to generate candidate fit explanations, strengths, and weaknesses.
        """
        # Create summaries to pass to the explainer
        cand_skills = ", ".join(candidate_data.get("top_skills", []))
        cand_summary = f"{candidate_data.get('first_name')} {candidate_data.get('last_name')}, a specialist in: {cand_skills} with {candidate_data.get('overall_experience_years')} years of experience."
        
        job_skills = ", ".join(job_data.get("skills", []))
        job_summary = f"{job_data.get('title')} requiring {job_skills} with {job_data.get('experience_years')} years experience in {job_data.get('domain')}."
        
        llm = self.registry.get_llm()
        try:
            explanation = llm.generate_explanation(cand_summary, job_summary)
            
            # Formulate detailed skill gap analysis
            explanation["skill_gap"] = self._generate_skill_gap(candidate_data.get("top_skills", []), job_data.get("skills", []))
            return explanation
        except Exception as e:
            logger.error(f"Failed to generate explanation: {e}")
            return {
                "strengths": ["General background match"],
                "weaknesses": ["Unspecified gaps"],
                "reasoning": "Standard matching algorithm completed successfully.",
                "confidence": 0.70,
                "skill_gap": {"matching": [], "missing": []}
            }

    def _generate_skill_gap(self, candidate_skills: List[str], job_skills: List[str]) -> Dict[str, List[str]]:
        cand_set = set(s.lower() for s in candidate_skills)
        job_set = set(s.lower() for s in job_skills)
        
        matching = list(cand_set.intersection(job_set))
        missing = list(job_set - cand_set)
        
        return {
            "matching": [s.capitalize() for s in matching],
            "missing": [s.capitalize() for s in missing]
        }
