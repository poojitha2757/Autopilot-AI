from tools.base import BaseTool

class SummarizerTool(BaseTool):

    name = "summarize"

    def run(self, data):

        if "error" in data:
            return f"❌ Error: {data['error']}"

        rows = data.get("rows", 0)
        columns = data.get("columns", [])
        desc = data.get("description", {})
        command = data.get("command", "").lower()

        if not desc:
            return f"""
📊 DATA OVERVIEW

• Total Rows: {rows}
• Columns: {', '.join(columns)}

📌 No numeric data available
"""

        avg_values = {
            col: desc[col]["mean"]
            for col in desc
        }

        best_col = max(avg_values, key=avg_values.get)
        worst_col = min(avg_values, key=avg_values.get)

        if "trend" in command:
            return f"""
📈 TREND ANALYSIS

• Average Values:
{chr(10).join([f"- {k}: {round(v,2)}" for k,v in avg_values.items()])}

📊 Insight:
- Highest: {best_col}
- Lowest: {worst_col}
"""

        return f"""
📊 DATA SUMMARY

• Total Rows: {rows}
• Columns: {', '.join(columns)}

📈 Averages:
{chr(10).join([f"- {k}: {round(v,2)}" for k,v in avg_values.items()])}

🏆 Insights:
- Best metric: {best_col}
- Lowest metric: {worst_col}
"""