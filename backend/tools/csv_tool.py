import pandas as pd
from tools.base import BaseTool

class CSVAnalyzerTool(BaseTool):

    name = "analyze_csv"

    def run(self, input_obj):

        try:
            file_path = input_obj["file_path"]

            df = pd.read_csv(file_path)

            numeric_df = df.select_dtypes(include=["number"])

            description = (
                numeric_df.describe().to_dict()
                if not numeric_df.empty else {}
            )

            return {
                "rows": len(df),
                "columns": list(df.columns),
                "description": description,
                "command": input_obj.get("command", "")
            }

        except Exception as e:
            return {
                "error": str(e)
            }