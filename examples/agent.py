"""
Ask WorldMesh which spaces need service, and print what to do about it.

    python examples/agent.py --sample      # made-up data, no key needed

    pip install "mcp>=2.4,<3"
    export WORLDMESH_URL=https://RELAY-ADDRESS/mcp
    export WORLDMESH_KEY=your-key
    python examples/agent.py

To let a language model decide instead, connect it to the same MCP server.
"""

import argparse
import asyncio
import json
import os

# Same shape as the real answer, with only the fields used below.
SAMPLE = {
    "summary": "1 of 3 spaces need service now. 1 of them are offline, so their numbers may be out of date.",
    "spaces": [
        {"name": "Office lobby", "needs_service": True, "receiving_data": True,
         "visits_since_cleaned": 255, "service_at_visits": 250, "people_now": 4, "in_line_now": 0},
        {"name": "Restroom corridor", "needs_service": False, "receiving_data": True,
         "visits_since_cleaned": 33, "service_at_visits": 40, "people_now": 0, "in_line_now": 0},
        {"name": "Break room", "needs_service": False, "receiving_data": False,
         "visits_since_cleaned": 12, "service_at_visits": 60, "people_now": None, "in_line_now": None},
    ],
}


async def ask_worldmesh(url: str, key: str) -> dict:
    """Call the read-only spaces_needing_service tool."""
    import httpx2
    from mcp import Client
    from mcp.client.streamable_http import streamable_http_client

    async with httpx2.AsyncClient(headers={"X-API-Key": key}, timeout=30) as http:
        async with Client(streamable_http_client(url, http_client=http)) as client:
            result = await client.call_tool("spaces_needing_service", {})
    if result.is_error:
        raise SystemExit(f"WorldMesh refused the call: {result.content[0].text}")
    return result.structured_content or json.loads(result.content[0].text)


def decide(space: dict) -> str:
    """One next step for one space. Offline means unknown, not empty."""
    if not space["receiving_data"]:
        return "offline: check the camera before trusting its numbers"
    if not space["needs_service"]:
        return f"fine: {space['visits_since_cleaned']} of {space['service_at_visits']} visits"
    if space["people_now"]:
        return f"needs cleaning, but {space['people_now']} people are there: go when it clears"
    return "needs cleaning and is empty: go now"


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask WorldMesh which spaces need service.")
    parser.add_argument("--sample", action="store_true", help="use made-up data, no key needed")
    if parser.parse_args().sample:
        answer = SAMPLE
    else:
        url, key = os.environ.get("WORLDMESH_URL"), os.environ.get("WORLDMESH_KEY")
        if not url or not key:
            raise SystemExit("Set WORLDMESH_URL and WORLDMESH_KEY, or run with --sample.")
        try:
            answer = asyncio.run(ask_worldmesh(url, key))
        except Exception:
            raise SystemExit("Could not read from WorldMesh. Check the address and the key.") from None

    print(answer["summary"])
    for space in answer["spaces"]:
        print(f"- {space['name']}: {decide(space)}")


if __name__ == "__main__":
    main()
