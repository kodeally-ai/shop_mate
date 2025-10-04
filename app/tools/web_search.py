from langchain_community.utilities import GoogleSerperAPIWrapper

google_serper_search = GoogleSerperAPIWrapper()

def search(query:str):
    """
    query that you need to search on google 
    """
    return google_serper_search.run(query)
