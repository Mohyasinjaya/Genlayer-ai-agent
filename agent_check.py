import json
from datetime import datetime, timezone


def build_agent_status() -> dict:
    return {
        "agent": "mohyasinjaya-genlayer-agent",
        "network": "genlayer-testnet",
        "season": "GLP Season 2",
        "wallet": "0x55c01bcb631f56eb1b82bed67b3405397027231d",
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "ready",
    }


if __name__ == "__main__":
    print(json.dumps(build_agent_status(), indent=2))
