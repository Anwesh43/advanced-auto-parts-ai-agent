from tools.auto_parts_tool import searchAdvanceAutoParts, getProductDetails
from typing import Dict 
import json 

def writeToolsResponse(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__":
    items = searchAdvanceAutoParts("Mobil 1")
    writeToolsResponse("test_search.json", items)
    if len(items) > 0 and "product_id" in items[0]:
        productId = items[0]["product_id"]
        writeToolsResponse(f"test_prod_{productId}.json", getProductDetails(productId=productId))