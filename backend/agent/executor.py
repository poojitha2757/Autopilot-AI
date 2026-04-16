from core.logger import ExecutionLogger

class WorkflowExecutor:

    def __init__(self, tools_registry):
        self.tools_registry = tools_registry
        self.logger = ExecutionLogger()

    def execute(self, plan, input_data):

        current_data = input_data

        for step in plan:

            tool = self.tools_registry.get(step)

            try:
                self.logger.log(step, "Execution started")

                # ✅ SAME STRUCTURE ALWAYS
                current_data = tool.run(current_data)

                self.logger.log(step, "Execution completed")

            except Exception as e:
                self.logger.log(step, str(e), "FAILED")

        return current_data, self.logger.get_logs()