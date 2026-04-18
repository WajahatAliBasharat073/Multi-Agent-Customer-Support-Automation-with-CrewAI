from crewai_tools import ScrapeWebsiteTool

def get_docs_scrape_tool(url: str = "https://docs.crewai.com/how-to/Creating-a-Crew-and-kick-it-off/"):
    """
    Returns a configured ScrapeWebsiteTool for the given URL.
    """
    return ScrapeWebsiteTool(website_url=url)
