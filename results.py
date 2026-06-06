from agents import *

search_agent = build_search_agent()

response = search_agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": """
                Find scholarship schemes for a
                22 year old engineering student
                from Tamil Nadu whose family income
                is 2 lakh rupees.
                """
            }
        ]
    }
)

print(response)