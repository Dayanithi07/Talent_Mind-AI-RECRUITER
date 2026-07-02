from pydantic import BaseModel
from typing import List, Dict, Any

class DistributionItem(BaseModel):
    name: str
    value: int

class FunnelStage(BaseModel):
    stage: str
    count: int

class SkillHeatmapItem(BaseModel):
    skill: str
    demand_count: int  # in jobs
    supply_count: int  # in candidates

class AnalyticsSummary(BaseModel):
    total_jobs: int
    total_candidates: int
    average_score: float
    hiring_funnel: List[FunnelStage]
    domain_distribution: List[DistributionItem]
    experience_distribution: List[DistributionItem]
    education_distribution: List[DistributionItem]
    skill_heatmap: List[SkillHeatmapItem]
