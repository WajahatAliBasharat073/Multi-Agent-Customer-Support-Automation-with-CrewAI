from crewai import Crew
from .agents import get_support_agent, get_support_qa_agent
from .tasks import get_inquiry_resolution_task, get_qa_review_task
from .tools import get_docs_scrape_tool

def build_customer_support_crew():
    """
    Assembles and returns the Customer Support Crew.
    """
    # 1. Initialize Tools
    docs_scrape_tool = get_docs_scrape_tool()

    # 2. Initialize Agents
    support_agent = get_support_agent()
    support_qa_agent = get_support_qa_agent()

    # 3. Initialize Tasks
    inquiry_resolution = get_inquiry_resolution_task(support_agent, docs_scrape_tool)
    qa_review = get_qa_review_task(support_qa_agent)

    # 4. Assemble the Crew
    crew = Crew(
        agents=[support_agent, support_qa_agent],
        tasks=[inquiry_resolution, qa_review],
        verbose=2,
        memory=True
    )
    
    return crew
