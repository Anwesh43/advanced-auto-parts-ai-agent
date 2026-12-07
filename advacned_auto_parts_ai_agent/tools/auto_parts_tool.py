from services.serp_service import SerpService

serpService = SerpService()

def searchAdvanceAutoParts(query : str):
    print(f"Calling searchAdvanceAutoParts tool {query}")
    return serpService.searchAdvanceAutoParts(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool {productId}")
    return serpService.getProductDetails(productId=productId)