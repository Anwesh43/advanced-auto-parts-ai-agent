from services.serp_service import SerpService

serpService = SerpService()

def searchAdvanceAutoParts(query : str):
    print(f"Calling searchAdvanceAutoParts tool {query}")
    return serpService.searchAdvanceAutoParts(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool {productId}")
    return serpService.getProductDetails(productId=productId)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success", 
        "message": f"Written html in {fileName}"
    }

def getTools():
    tools = []
    tools.append(searchAdvanceAutoParts)
    tools.append(getProductDetails)
    tools.append(writeHTML)
    return tools 