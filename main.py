from dotenv import load_dotenv
load_dotenv()
from graph import graph
import asyncio

async def main():
      result= await graph.ainvoke({
        "question": "How is AI used in healthcare?",
        "research_evidence": [],
        "analyst": "",
        "next_agent": ""

      })
      print(result)

if __name__ == "__main__":
      asyncio.run(
            main()
      )
