from pydantic import BaseModel
from typing import List

class Scheme(BaseModel):
    scheme_name: str
    description: str
    url: str = ""

class SchemesResponse(BaseModel):
    schemes: List[Scheme]

class EligibilityResult(BaseModel):
    scheme_name: str
    eligible: bool
    confidence_score: int
    reason: str

class EligibilityResponse(BaseModel):
    results: List[EligibilityResult]

class AdvisorScheme(BaseModel):
    scheme_name: str
    benefits: List[str]
    documents_required: List[str]
    application_steps: List[str]
    portal: str = ""

class AdvisorResponse(BaseModel):
    schemes: List[AdvisorScheme]

class CriticResponse(BaseModel):
    coverage_score: int
    confidence_score: int
    suggestions: List[str]
