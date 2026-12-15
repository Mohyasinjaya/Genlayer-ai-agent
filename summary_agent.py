import json
from datetime import datetime, timezone


def run_summary_agent(notes: list[str]) -> dict:
    cleaned = [item.strip() for item in notes if item.strip()]
    return {
        "agent": "mohyasinjaya-summary-agent",
        "total_notes": len(cleaned),
        "highlights": cleaned[:3],
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    }


if __name__ == "__main__":
    sample_notes = [
        "Akun GitHub, X, Discord, dan Mochi sudah tertaut di portal GenLayer.",
        "Pengujian difokuskan pada quest gratis GLP Season 2 di testnet.",
        "Repositori publik disiapkan tanpa menyimpan API key atau private key.",
    ]
    print(json.dumps(run_summary_agent(sample_notes), indent=2, ensure_ascii=False))
