# app.py
from sentient_agent_framework import AbstractAgent, DefaultServer, Session, Query, ResponseHandler

class YieldAggregatorAgent(AbstractAgent):
    def __init__(self):
        super().__init__("Yield Aggregator")

    async def assist(self, session: Session, query: Query, rh: ResponseHandler):
        # 1) show a simple plan
        await rh.emit_text_block("PLAN", "Fetching APYs from sources (stub data).")

        # 2) emit structured data (replace with real fetches later)
        sources = [
            {"name": "Aave v3",     "asset": "USDC", "apy": 0.0431},
            {"name": "Compound v3", "asset": "USDC", "apy": 0.0395},
            {"name": "Aerodrome",   "asset": "USDC", "apy": 0.0522},
        ]
        await rh.emit_json("SOURCES", {"results": sources})

        # 3) stream a final answer
        best = max(sources, key=lambda x: x["apy"])
        stream = rh.create_text_stream("FINAL_RESPONSE")
        await stream.emit_chunk(f"Best APY for {best['asset']} is {best['apy']*100:.2f}% on {best['name']}.")
        await stream.complete()
        await rh.complete()

if __name__ == "__main__":
    # DefaultServer exposes POST /assist (SSE stream)
    DefaultServer(YieldAggregatorAgent()).run()
