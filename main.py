from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
import json, re

from agents import (
    build_search_agent,
    build_eligibility_agent,
    build_scheme_advisor_agent,
    build_critic_agent
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

class UserProfile(BaseModel):
    age: int
    state: str
    occupation: str
    income: int
    name: str = ""
    gender: str = ""
    education: str = ""
    category: str = ""
    disability: str = "No"
    marital_status: str = ""
    dependents: int = 0
    scheme_interest: str = ""

def extract_json(text: str) -> dict:
    # 1. try markdown code block
    match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except Exception:
            pass
    # 2. try raw JSON object/array anywhere in the text
    match = re.search(r"(\{.*\}|\[.*\])", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except Exception:
            pass
    # 3. safe fallback
    return {}

def invoke_agent(agent, content: str) -> str:
    result = agent.invoke({"messages": [HumanMessage(content=content)]})
    return result["messages"][-1].content

@app.post("/analyze")
def analyze(profile: UserProfile):
    try:
        search_agent = build_search_agent()
        schemes_text = invoke_agent(
            search_agent,
            f"Find schemes for Age: {profile.age}, Gender: {profile.gender}, State: {profile.state}, "
            f"Occupation: {profile.occupation}, Income: {profile.income}, Education: {profile.education}, "
            f"Category: {profile.category}, Disability: {profile.disability}, "
            f"Marital Status: {profile.marital_status}, Dependents: {profile.dependents}, "
            f"Scheme Interest: {profile.scheme_interest}. "
            "Return JSON with key 'schemes' as a list of objects with scheme_name, description, url."
        )

        eligibility_agent = build_eligibility_agent()
        eligibility_text = invoke_agent(
            eligibility_agent,
            f"User Profile: {profile.model_dump()}\nSchemes: {schemes_text}\n"
            "Return JSON with key 'results' as a list of objects with scheme_name, eligible (bool), confidence_score (int), reason."
        )

        advisor_agent = build_scheme_advisor_agent()
        advisor_text = invoke_agent(
            advisor_agent,
            f"{eligibility_text}\n"
            "Return JSON with key 'schemes' as a list of objects with scheme_name, benefits (list), documents_required (list), application_steps (list), portal."
        )

        critic_agent = build_critic_agent()
        critic_text = invoke_agent(
            critic_agent,
            f"{advisor_text}\n"
            "Return JSON with keys coverage_score (int), confidence_score (int), suggestions (list of strings)."
        )

        return {
            "schemes":     extract_json(schemes_text),
            "eligibility": extract_json(eligibility_text),
            "advisor":     extract_json(advisor_text),
            "critic":      extract_json(critic_text)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
