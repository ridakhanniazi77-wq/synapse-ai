
class TaskDecomposer:

    def decompose(self, description):

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty.")

        text = description.lower()
        subtasks = []

        if any(word in text for word in [
            "analyze", "analysis", "data", "project"
        ]):
            subtasks.append({
                "task": "Analyze project information",
                "task_type": "analysis"
            })

        if any(word in text for word in [
            "bug", "debug", "issue", "reason"
        ]):
            subtasks.append({
                "task": "Examine possible issues",
                "task_type": "reasoning"
            })

        if any(word in text for word in [
            "performance", "calculate", "metric", "evaluate"
        ]):
            subtasks.append({
                "task": "Evaluate performance metrics",
                "task_type": "computation"
            })

        if any(word in text for word in [
            "verify", "validate", "test", "check"
        ]):
            subtasks.append({
                "task": "Verify analysis results",
                "task_type": "validation"
            })

        if any(word in text for word in [
            "efficiency", "optimize", "monitor"
        ]):
            subtasks.append({
                "task": "Review system efficiency",
                "task_type": "monitoring"
            })

        if not subtasks:
            subtasks.append({
                "task": "Analyze the submitted request",
                "task_type": "analysis"
            })

        return subtasks


if __name__ == "__main__":

    decomposer = TaskDecomposer()

    request = (
        "Analyze a Python AI project, identify bugs, "
        "evaluate performance, verify results and review efficiency."
    )

    for number, task in enumerate(
        decomposer.decompose(request), start=1
    ):
        print(number, task)
