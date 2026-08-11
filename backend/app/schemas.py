from typing import Literal
from pydantic import BaseModel, Field

class CropContext(BaseModel):
    crop: str = Field(min_length=2, max_length=80)
    growth_stage: str = Field(min_length=2, max_length=80)
    language: Literal['en','hi','te'] = 'en'
    symptoms: str = ''
    has_image: bool = False

class CropAnalysis(BaseModel):
    crop: str
    likely_problem: str
    problem_type: Literal['disease','pest','nutrient_deficiency','weather_stress','unknown']
    confidence: float = Field(ge=0, le=1)
    severity: Literal['low','medium','high']
    symptoms: list[str]
    possible_causes: list[str]
    alternative_possibilities: list[str]
    weather_risk: Literal['low','medium','high']
    immediate_actions: list[str]
    treatment_options: list[str]
    prevention: list[str]
    expert_required: bool
