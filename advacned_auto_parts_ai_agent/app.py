import asyncio 
import sys 
from agents.autopart_ai_agent import analyseAdvanceAutoParts

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    asyncio.run(analyseAdvanceAutoParts(prompt=prompt))