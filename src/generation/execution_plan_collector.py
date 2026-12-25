import json
from mysql.connector import Error
from telemetry_utils import utc_now

def collect_plan(conn, query, params, query_id, plan_id):
    cursor = conn.cursor()

    try:
        cursor.execute("EXPLAIN FORMAT=JSON " + query, params)

        plan = json.loads(cursor.fetchone()[0])
        block = plan.get("query_block", {})
        table = block.get("table", {})
        cost = block.get("cost_info", {}).get("query_cost")
        rows = table.get("rows_produced_per_join")

        return {
            "execution_plan_id": plan_id,
            "query_id": query_id,
            "captured_at": utc_now(),
            "plan_mode": "Estimated",
            "plan_json": plan,
            "root_node_type": table.get("access_type"),
            "estimated_cost": float(cost) if cost is not None else None,
            "estimated_rows": rows,
            "actual_rows": None,
            "actual_time_ms": None
        }

    except Error as e:
        print("Plan collection failed:", e.errno)
        return None

    finally:
        cursor.close()