# WorldMesh: the spatial awareness layer for AI agents

**AI can read everything ever written. It still can't tell you what is happening in the next room.**

WorldMesh is building the layer that connects AI agents to the physical world: one common language for what is happening in any space, that any agent can query and act on in real time.

Language gave models knowledge. Tools gave them hands. WorldMesh gives them awareness of place.

## One format for every space

A warehouse, a hospital wing, a store, a construction site and a city street look nothing alike. To an agent on WorldMesh, they speak the same language: what is present, where it is, how it is moving, and how that changes over time.

- **Any space.** The format covers warehouses, retail, offices, medical facilities, construction sites, industrial sites, roads, parking, homes and public outdoor spaces.
- **Any agent.** It isn't tied to one model or vendor. Connect over MCP, REST or WebSocket, with adapters for Claude, OpenAI, Ollama and Nemotron, and integrations for LangChain and LlamaIndex.
- **Any sensor, by design.** Cameras come first. The format already has a place for infrared, depth, lidar, radar and audio, so agents won't need to change as new sensors arrive.
- **Your environment, your video.** WorldMesh runs in your own AWS or Azure account, or on your own server. Video is processed there, and only counts and events leave. WorldMesh does not recognize faces.

## Where this is going

Buildings that respond to the people in them. Operations that notice a problem before anyone reports it. Agents that understand thousands of places at once, as easily as they read a page.

Every one of those needs the same missing piece: a shared, live, privacy-first picture of the physical world. That is what WorldMesh is for.

This repository holds the open event format and a working example agent. Build on it.

## How it fits together

```
Your cameras ──► WorldMesh, in your cloud account or server ── events ──► WorldMesh relay ──► Your agents
                 video stops here
```

There is no hardware to buy. Your IT team runs one package on a Linux machine you already control, and it reads your cameras over your private network. If video isn't allowed to leave a building, the same package runs on a machine inside it.

## Try the example

Python 3.11 or newer. This uses made-up data and needs no key:

```bash
git clone https://github.com/blue-birb/worldmesh-spec.git
cd worldmesh-spec
python examples/agent.py --sample
```

```
1 of 3 spaces need service now. 1 of them are offline, so their numbers may be out of date.
- Office lobby: needs cleaning, but 4 people are there: go when it clears
- Restroom corridor: fine: 33 of 40 visits
- Break room: offline: check the camera before trusting its numbers
```

## Connect an agent

The WorldMesh platform is in early access, with a read-only MCP server (Streamable HTTP). [Request access](https://worldmesh.io/pages/contact.html) to get an address and a key, then:

```bash
claude mcp add --transport http worldmesh https://RELAY-ADDRESS/mcp --header "X-API-Key: YOUR-KEY"
```

| Tool | Answers |
|---|---|
| `spaces_needing_service` | Which spaces need cleaning now, with people and lines in each |
| `visit_counts` | Hourly or daily counts for one space |

There is also a REST API and a WebSocket stream. See the [documentation](https://worldmesh.io/pages/docs.html).

## The event format

[`spatial_event_v0.json`](spatial_event_v0.json) is a JSON Schema, version 0.2.0. An example event:

```json
{
  "schema_version": "0.2.0",
  "event_id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "device_id": "a1b2c3d4-0000-4000-8000-000000000001",
  "space_id": "b2c3d4e5-0000-4000-8000-000000000002",
  "timestamp_utc": "2026-12-31T18:24:55.412Z",
  "privacy_tier": "ANONYMIZED",
  "location": {
    "lat": 40.0,
    "lng": -75.0
  },
  "objects": [
    {
      "object_id": "obj_01",
      "class": "human",
      "is_human": true,
      "track_id": "trk_007",
      "confidence": 0.94,
      "zone": "loading_dock_b",
      "movement": {
        "state": "moving"
      }
    }
  ],
  "context": {
    "space_type": "warehouse",
    "scene_description": "Loading Dock B"
  }
}
```

Some fields are reserved for later and are marked that way in the schema.

## What works today

- Cameras are the only supported sensor so far: IP cameras (RTSP), and USB webcams for a quick trial.
- It does not identify people. Tracking numbers reset when the software restarts.
- It does not detect protective equipment or forklifts out of the box.
- It is not a security or life-safety system.
- Counts come from object detection and can be wrong.

## Links

- [WorldMesh for AI agents](https://worldmesh.io/pages/agents.html)
- [Interactive demo](https://worldmesh.io/pages/demo.html)
- [How video is handled](https://worldmesh.io/pages/privacy.html)

## License

MIT, for the files in this repository. The WorldMesh platform is a separate commercial product.
