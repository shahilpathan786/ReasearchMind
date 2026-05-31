from langchain.agents import create_react_agent, AgentExecutor
import os
from main import scrape_url , web_search
from langchain_community.tools import tool
from langchain_mistralai.chat_models import ChatMistralAI
from dotenv import load_dotenv
from rich import print
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


llm = ChatMistralAI(model= "mistral-small" , temperature=0)

def build_search_agent():
    tools = [web_search]
    prompt = ChatPromptTemplate.from_template("You are a research expert. Use the web_search tool to find information about: {input}")
    agent = create_react_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=False)

def build_reader_agent():
    tools = [scrape_url]
    prompt = ChatPromptTemplate.from_template("You are a content extractor. Use the scrape_url tool to get content from URLs about: {input}")
    agent = create_react_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=False)

# system prompt

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# critic chain
# this chain will check the response we get from the chain and then get the palce where we can change or do saome improvemnt

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()