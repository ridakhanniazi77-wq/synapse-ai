
class ResultValidator:

    def validate_result(self, task):

        if not task:
            return self.invalid("Task does not exist.")

        result = task.get("result")

        if not isinstance(result, dict):
            return self.invalid("Invalid execution result.")

        if task.get("status") != "completed":
            return self.invalid("Task is not completed.")

        operation = result.get("operation")
        data = task.get("input_data")

        # ======================================
        # NUMERICAL ANALYSIS VALIDATION
        # ======================================

        if operation == "data_analysis":

            if not isinstance(data, list) or not data:
                return self.invalid("Invalid original input data.")

            if not self.valid_numbers(data):
                return self.invalid("Input contains invalid numbers.")

            expected = {
                "count": len(data),
                "minimum": min(data),
                "maximum": max(data),
                "average": sum(data) / len(data)
            }

            for field, value in expected.items():
                if result.get(field) != value:
                    return self.invalid(
                        f"Incorrect value for {field}."
                    )

            return self.valid(
                "Analysis calculations verified."
            )

        # ======================================
        # REASONING VALIDATION
        # ======================================

        elif operation == "threshold_decision":

            if not isinstance(data, list) or not data:
                return self.invalid("Invalid original input data.")

            if not self.valid_numbers(data):
                return self.invalid("Input contains invalid numbers.")

            average = sum(data) / len(data)

            if average >= 75:
                expected_decision = "High"
            elif average >= 40:
                expected_decision = "Medium"
            else:
                expected_decision = "Low"

            if result.get("average") != average:
                return self.invalid("Incorrect average value.")

            if result.get("decision") != expected_decision:
                return self.invalid("Incorrect decision.")

            return self.valid(
                "Reasoning decision verified."
            )

        # ======================================
        # SOFTWARE ISSUE ANALYSIS VALIDATION
        # ======================================

        elif operation == "software_issue_analysis":

            description = task.get("description")

            if not isinstance(description, str) or not description.strip():
                return self.invalid(
                    "Original issue description is missing."
                )

            if result.get("issue_description") != description:
                return self.invalid(
                    "Issue description does not match original task."
                )

            expected_word_count = len(description.split())

            if result.get("word_count") != expected_word_count:
                return self.invalid(
                    "Incorrect issue word count."
                )

            indicators = result.get("detected_indicators")

            if not isinstance(indicators, list):
                return self.invalid(
                    "Invalid detected indicators."
                )

            if not all(
                isinstance(item, str) and item.strip()
                for item in indicators
            ):
                return self.invalid(
                    "Detected indicators contain invalid values."
                )

            if result.get("analysis_status") != "completed":
                return self.invalid(
                    "Software issue analysis is incomplete."
                )

            return self.valid(
                "Software issue analysis structure verified."
            )

        # ======================================
        # REPOSITORY ISSUE ANALYSIS VALIDATION
        # ======================================

        elif operation == "repository_issue_analysis":

            if not isinstance(data, dict):
                return self.invalid(
                    "Repository task input must be a dictionary."
                )

            repository_context = data.get("repository_context")
            description = data.get("issue_description")

            if not isinstance(repository_context, dict):
                return self.invalid(
                    "Repository context is missing."
                )

            if not isinstance(description, str) or not description.strip():
                return self.invalid(
                    "Original issue description is missing."
                )

            if result.get("issue_description") != description:
                return self.invalid(
                    "Issue description does not match original task."
                )

            repository = result.get("repository")

            if not isinstance(repository, str) or not repository.strip():
                return self.invalid(
                    "Repository name is missing."
                )

            total_files = result.get("total_files")

            if (
                not isinstance(total_files, int)
                or isinstance(total_files, bool)
                or total_files < 0
            ):
                return self.invalid(
                    "Invalid repository file count."
                )

            required_lists = [
                "relevant_functions",
                "syntax_errors",
                "code_findings"
            ]

            for field in required_lists:

                if not isinstance(result.get(field), list):
                    return self.invalid(
                        f"Invalid repository field: {field}."
                    )

            if result.get("analysis_status") != "completed":
                return self.invalid(
                    "Repository issue analysis is incomplete."
                )

            return self.valid(
                "Repository issue analysis structure verified."
            )

        # ======================================
        # UNSUPPORTED OPERATION
        # ======================================

        return self.invalid("Unsupported operation.")

    # ======================================
    # HELPER METHODS
    # ======================================

    def valid_numbers(self, data):

        return all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            for value in data
        )

    def valid(self, message):

        return {
            "valid": True,
            "reward": 1.0,
            "message": message
        }

    def invalid(self, message):

        return {
            "valid": False,
            "reward": 0.0,
            "message": message
        }


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    validator = ResultValidator()

    numerical_task = {
        "id": 1,
        "description": "Analyze incoming system data",
        "input_data": [45, 60, 75, 80, 90],
        "status": "completed",
        "result": {
            "operation": "threshold_decision",
            "average": 70.0,
            "decision": "Medium"
        }
    }

    software_task = {
        "id": 2,
        "description": (
            "The application crashes when an invalid "
            "configuration file is provided."
        ),
        "input_data": None,
        "status": "completed",
        "result": {
            "operation": "software_issue_analysis",
            "issue_description": (
                "The application crashes when an invalid "
                "configuration file is provided."
            ),
            "word_count": 10,
            "detected_indicators": [
                "crash_or_error",
                "configuration"
            ],
            "analysis_status": "completed"
        }
    }

    repository_task = {
        "id": 3,
        "description": (
            "The application crashes when a user uploads "
            "a Python file containing invalid syntax. "
            "The system does not display a useful error message."
        ),
        "input_data": {
            "issue_description": (
                "The application crashes when a user uploads "
                "a Python file containing invalid syntax. "
                "The system does not display a useful error message."
            ),
            "repository_context": {
                "repository": "SYNAPSE AI PROJECT"
            }
        },
        "status": "completed",
        "result": {
            "operation": "repository_issue_analysis",
            "issue_description": (
                "The application crashes when a user uploads "
                "a Python file containing invalid syntax. "
                "The system does not display a useful error message."
            ),
            "repository": "SYNAPSE AI PROJECT",
            "total_files": 28,
            "total_lines": 5453,
            "relevant_functions": [],
            "syntax_errors": [],
            "code_findings": [],
            "analysis_status": "completed"
        }
    }

    print("\n===== NUMERICAL VALIDATION =====")
    print(validator.validate_result(numerical_task))

    print("\n===== SOFTWARE ISSUE VALIDATION =====")
    print(validator.validate_result(software_task))

    print("\n===== REPOSITORY ISSUE VALIDATION =====")
    print(validator.validate_result(repository_task))
