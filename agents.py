from langgraph.prebuilt import create_react_agent
from llm import llm
from tools import search_government_schemes, scrape_url

def build_search_agent():
    return create_react_agent(
        model=llm,
        tools=[search_government_schemes],
        prompt="""
        You are a Government Scheme Search Agent.
        Search for Scholarships, Welfare Schemes, Subsidies, Student Schemes, Farmer Schemes.
        Always return valid JSON only.
        """
    )

def build_reader_agent():
    return create_react_agent(
        model=llm,
        tools=[scrape_url],
        prompt="""
        You are a Scheme Reader Agent.
        Read scheme webpages and extract Eligibility, Benefits, Documents Required, Application Process, Deadlines.
        Ignore ads and irrelevant content. Always return valid JSON only.
        """
    )

def build_eligibility_agent():
    return create_react_agent(
        model=llm,
        tools=[],
        prompt="""
        You are an Eligibility Agent.
        Compare user profile with scheme requirements. Check Age, Income, Occupation, Gender, State.
        Always return valid JSON only.
        """
    )

def build_scheme_advisor_agent():
    return create_react_agent(
        model=llm,
        tools=[],
        prompt="""
        You are a Scheme Advisor Agent.
        For each eligible scheme explain benefits, documents required, and application steps clearly.
        Always return valid JSON only.
        """
    )

def build_benefits_agent():
    return create_react_agent(
        model=llm,
        tools=[],
        prompt="""
        You are a Benefits Agent.
        Explain scheme benefits in simple language. Mention Financial Support, Scholarship Amount, Subsidies, Grants, Pension Benefits.
        Use bullet points. Always return valid JSON only.
        """
    )

def build_application_agent():
    return create_react_agent(
        model=llm,
        tools=[],
        prompt="""
        You are an Application Guide Agent.
        Explain Application Steps, Documents Required, Official Portal, Estimated Processing Time.
        Keep answers simple. Always return valid JSON only.
        """
    )

def build_critic_agent():
    return create_react_agent(
        model=llm,
        tools=[],
        prompt="""
        You are a Critic Agent.
        Review the generated report. Check for Missing Schemes, Missing Benefits, Incorrect Eligibility, Missing Documents.
        Always return valid JSON only with keys: coverage_score, confidence_score, suggestions.
        """
    )
