from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv 
import os 

load_dotenv()

class SerpService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]
        self.productMap = {

        }

    def searchAdvanceAutoParts(self, query : str):
        try:
            qpParams = {
                "q": query, 
                "engine": "advance_auto_parts",
                "api_key": self.apiKey
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = []
        
            if "organic_results" in response:
                keys = ["product_id", "price", "rating", "title"]
                organicResults = response["organic_results"]
                prodKey = "product_id"
                for organicResult in organicResults:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    results.append(obj)
                    self.productMap[organicResult[prodKey]] = obj 
            return results 
        except Exception as e:
            print("Error", str(e))
            return {
                "status": "error",
                "message": str(e)
            }

    def getProductDetails(self, productId : str):
        if productId in self.productMap:
            return self.productMap[productId]
        return {
            "status": "error",
            "message": f"Product Id {productId} not present"
        }