from ddgs import DDGS

def web_search(query: str):
    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=3)

        for result in search_results:
            results.append({
                "title": result["title"],
                "body": result["body"],
                "href": result["href"]
            })

    return results