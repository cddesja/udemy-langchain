import os
import sys
from dotenv import load_dotenv
load_dotenv()

# Add the parent directory to the Python path so we can import from tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from tools.tools import get_profile_url_tavily


def lookup(name: str) -> str:
    llm = ChatAnthropic(
        model="claude-3-5-haiku", 
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        temperature=0
    )

    template = """
    given the full name {name_of_person}, I want you to get me their LinkedIn profile URL. 
    Your answer should contain only the LinkedIn profile URL."""

    prompt_template = PromptTemplate(
        input_variables=["name_of_person"],
        template=template
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google for LinkedIn Profile",
            func=get_profile_url_tavily,
            description="useful for when you need to get a LinkedIn page URL"
        )
    ]

    ## this is a prompt using the ReAct template (local version to avoid SSL issues)
    react_prompt_template = """
    Answer the following questions as best you can. You have access to the following tools:
    
    {tools}

    Use the following format:

    Question: the input question you must answer
    Thought: you should always think about what to do
    Action: the action to take, should be one of [{tool_names}]
    Action Input: the input to the action
    Observation: the result of the action
    ... (this Thought/Action/Action Input/Observation can repeat N times)
    Thought: I now know the final answer
    Final Answer: the final answer to the original input question

    Begin!

    Question: {input}
    Thought:{agent_scratchpad}
    """
    
    react_prompt = PromptTemplate.from_template(react_prompt_template)

    ## creates the agent (recipe)
    agent = create_react_agent(
        llm=llm,
        tools=tools_for_agent,
        prompt=react_prompt
    )

    ## provides the agent runtime
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools_for_agent,
        verbose=True,
        handle_parsing_errors=True)

    ## invoke the agent. 
    result = agent_executor.invoke(
        input = {"input": prompt_template.format_prompt(name_of_person=name)}
    )

    linkedin_profile_url = result["output"]
    return linkedin_profile_url



if __name__ == "__main__":
    linkedin_profile_url = lookup("Okan Bulut")
    print(linkedin_profile_url)