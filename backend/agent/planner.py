class TaskPlanner:

    def create_plan(self, tasks):

        plan = []

        # Always analyze first if needed
        if "analyze_csv" in tasks:
            plan.append("analyze_csv")

        # 🔥 IMPORTANT: auto-add summarize if email is requested
        if "send_email" in tasks and "summarize" not in tasks:
            plan.append("summarize")

        if "summarize" in tasks:
            plan.append("summarize")

        if "send_email" in tasks:
            plan.append("send_email")

        if "schedule_task" in tasks:
            plan.append("schedule_task")

        return plan