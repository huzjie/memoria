"""Demo module for Code-Graph ingestion."""
import json
from typing import Optional


class GraphClient:
    """A tiny client wrapper."""

    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def query(self, statement: str, params: Optional[dict] = None) -> list:
        return [statement, params or {}]


def fetch_nodes(client: GraphClient) -> list:
    return client.query("MATCH (n) RETURN n LIMIT 10")


def main() -> None:
    client = GraphClient("bolt://localhost:7687")
    print(json.dumps(fetch_nodes(client), indent=2))


if __name__ == "__main__":
    main()
