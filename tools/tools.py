# from langchain_tavily import TavilySearch

# def get_profile_url_tavily(name: str):
#     """Searches for Linkedin or Bluesky Profile Page."""
#     search = TavilySearch(tavily_api_key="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")
#     res = search.run(f"{name}")
#     return res

from langchain_community.tools.tavily_search import TavilySearchResults

def get_profile_url_tavily(name: str):
    """Searches for Linkedin or twitter Profile Page."""
    search = TavilySearchResults()
    res = search.run(f"{name}")
    return res