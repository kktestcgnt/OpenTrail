from mcp.server import MCPServer
import sqlite3
from pathlib import Path

mcp=MCPServer(name="rentals_api_mcp", title="Rentals API MCP",  version="1.0.0")

@mcp.resource("rental://deployments/latest")
def get_latest_version()->str:
    DB_PATH = Path(__file__).resolve().parent.parent / "telemetry.db"
    print(f"DB_PATH: {DB_PATH}", flush=True)
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute('SELECT "version" FROM "deploys" ORDER BY "ts" DESC LIMIT 1')
        result = cursor.fetchone()

    if result:
        print("Latest deployed version:", result[0])
    else:
        print("No deployment records found")
    return result[0] if result else "No deployment records found"

@mcp.resource("rental://deployments/versions")
def all_versions()->str:
    DB_PATH = Path(__file__).resolve().parent.parent / "telemetry.db"
    print(f"DB_PATH: {DB_PATH}")
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT DISTINCT version FROM deploys").fetchall()
    return ", ".join(row[0] for row in rows)

if __name__ == "__main__":
    # mcp.run("stdio")
    mcp.run(transport="streamable-http", host="127.0.0.1", port=9090)