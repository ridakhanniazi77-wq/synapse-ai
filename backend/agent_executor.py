
class AgentExecutor:

    def execute(self, agent_id, task_description, input_data=None):

        # ==========================================
        # REPOSITORY-AWARE EXECUTION
        # ==========================================

        if isinstance(input_data, dict) and "repository_context" in input_data:

            description = self.check_description(
                input_data.get("issue_description", task_description)
            )

            repository_context = input_data["repository_context"]

            if agent_id == 2:
                return self.analyze_repository_issue(
                    description, repository_context
                )

            elif agent_id == 3:
                analysis = self.analyze_repository_issue(
                    description, repository_context
                )
                return self.reason_about_repository_issue(
                    description, analysis
                )

            elif agent_id == 5:
                analysis = self.analyze_repository_issue(
                    description, repository_context
                )
                return self.validate_repository_analysis(analysis)

            elif agent_id == 1:
                return self.coordinate_task(description)

            elif agent_id == 6:
                return self.monitor_software_issue(description)

        # ==========================================
        # NUMERICAL EXECUTION WITH RAW LIST
        # ==========================================

        if isinstance(input_data, list):

            if agent_id == 2:
                return self.analyze_data(input_data)

            elif agent_id == 3:
                return self.reason_about_data(input_data)

            elif agent_id == 4:
                return self.compute_data(input_data)

            elif agent_id == 5:
                return self.validate_data(
                    self.analyze_data(input_data)
                )

            elif agent_id == 6:
                return self.monitor_data(
                    self.analyze_data(input_data)
                )

        # ==========================================
        # NUMERICAL RESULT FROM PREVIOUS AGENT
        # ==========================================

        if isinstance(input_data, dict) and "average" in input_data:

            if agent_id == 3:
                return self.reason_about_data(input_data)

            elif agent_id == 5:
                return self.validate_data(input_data)

            elif agent_id == 6:
                return self.monitor_data(input_data)

        # ==========================================
        # SOFTWARE ISSUE EXECUTION
        # ==========================================

        if input_data is None or isinstance(input_data, str):

            description = (
                input_data
                if isinstance(input_data, str)
                else task_description
            )

            if agent_id == 2:
                return self.analyze_software_issue(description)

            elif agent_id == 3:
                return self.reason_about_software_issue(description)

            elif agent_id == 5:
                return self.validate_software_issue(description)

            elif agent_id == 1:
                return self.coordinate_task(task_description)

            elif agent_id == 6:
                return self.monitor_software_issue(description)

            elif agent_id == 4:
                return {
                    "operation": "computation",
                    "status": "not_applicable",
                    "message": "No numerical data supplied."
                }

        if agent_id == 6:
            return self.monitor_data(input_data)

        raise ValueError("Unsupported agent or input type.")

    # ==========================================
    # NUMERICAL OPERATIONS
    # ==========================================

    def analyze_data(self, data):

        self.check_numeric_list(data)

        return {
            "operation": "data_analysis",
            "count": len(data),
            "minimum": min(data),
            "maximum": max(data),
            "average": sum(data) / len(data)
        }

    def reason_about_data(self, data):

        if isinstance(data, list):
            self.check_numeric_list(data)
            average = sum(data) / len(data)

        elif isinstance(data, dict) and "average" in data:
            average = data["average"]

            if (
                not isinstance(average, (int, float))
                or isinstance(average, bool)
            ):
                raise ValueError("Average must be numeric.")

        else:
            raise ValueError(
                "Reasoning requires a numeric list or analysis result."
            )

        if average >= 75:
            decision = "High"
        elif average >= 40:
            decision = "Medium"
        else:
            decision = "Low"

        return {
            "operation": "threshold_decision",
            "average": average,
            "decision": decision
        }

    def compute_data(self, data):

        self.check_numeric_list(data)

        return {
            "operation": "numerical_computation",
            "sum": sum(data),
            "count": len(data),
            "average": sum(data) / len(data)
        }

    def validate_data(self, data):

        if not isinstance(data, dict):
            raise ValueError("Input must be a dictionary.")

        required_fields = [
            "count", "minimum", "maximum", "average"
        ]

        missing = [
            field for field in required_fields
            if field not in data
        ]

        return {
            "operation": "result_validation",
            "valid_structure": len(missing) == 0,
            "missing_fields": missing
        }

    # ==========================================
    # SOFTWARE ISSUE OPERATIONS
    # ==========================================

    def analyze_software_issue(self, description):

        description = self.check_description(description)
        words = description.split()

        indicators = {
            "crash_or_error": [
                "crash", "error", "exception", "fail", "failure"
            ],
            "configuration": [
                "configuration", "config", "settings"
            ],
            "testing": [
                "test", "testing", "pytest", "assertion"
            ],
            "performance": [
                "slow", "performance", "memory", "timeout"
            ],
            "feature": [
                "feature", "implement", "add", "support"
            ]
        }

        detected = []

        for category, keywords in indicators.items():
            if any(word in description.lower() for word in keywords):
                detected.append(category)

        return {
            "operation": "software_issue_analysis",
            "issue_description": description,
            "word_count": len(words),
            "detected_indicators": detected,
            "analysis_status": "completed"
        }

    def reason_about_software_issue(self, description):

        description = self.check_description(description)
        text = description.lower()

        if any(
            word in text
            for word in ["crash", "error", "exception", "failure"]
        ):
            recommendation = (
                "Investigate the failing execution path and inspect "
                "the relevant error or exception."
            )

        elif any(
            word in text
            for word in ["feature", "implement", "add", "support"]
        ):
            recommendation = (
                "Identify the expected behavior and inspect the "
                "relevant implementation before planning changes."
            )

        else:
            recommendation = (
                "Gather reproduction steps and inspect the relevant "
                "source code before deciding on a solution."
            )

        return {
            "operation": "software_issue_reasoning",
            "issue_description": description,
            "recommended_investigation": recommendation,
            "reasoning_status": "completed"
        }

    def validate_software_issue(self, description):

        description = self.check_description(description)

        return {
            "operation": "software_issue_validation",
            "description_present": bool(description.strip()),
            "description_length": len(description),
            "validation_status": "passed"
        }

    def monitor_software_issue(self, description):

        description = self.check_description(description)

        return {
            "operation": "issue_monitoring",
            "description_length": len(description),
            "monitoring_status": "completed"
        }

    # ==========================================
    # REPOSITORY-AWARE ANALYSIS
    # ==========================================

    def analyze_repository_issue(self, description, repository):

        description = self.check_description(description)

        issue_words = {
            word.lower().strip(".,!?():;")
            for word in description.split()
            if len(word) > 3
        }

        relevant_functions = []
        syntax_errors = []
        code_findings = []

        for file_info in repository.get("python_details", []):

            if not file_info.get("syntax_valid", True):
                syntax_errors.append({
                    "file": file_info.get("file"),
                    "error": file_info.get("syntax_error")
                })

            for function in file_info.get("functions", []):

                searchable_text = (
                    function.get("name", "") + " " +
                    " ".join(function.get("arguments", [])) + " " +
                    function.get("source_preview", "")
                ).lower()

                matches = [
                    word for word in issue_words
                    if word in searchable_text
                ]

                if matches:
                    relevant_functions.append({
                        "file": file_info.get("file"),
                        "function": function.get("name"),
                        "line": function.get("line"),
                        "matching_terms": matches,
                        "source_preview": function.get("source_preview")
                    })

            for finding in file_info.get("code_findings", []):

                code_findings.append({
                    "file": file_info.get("file"),
                    **finding
                })

        return {
            "operation": "repository_issue_analysis",
            "issue_description": description,
            "repository": repository.get("repository"),
            "total_files": repository.get("total_files", 0),
            "total_lines": repository.get("total_lines", 0),
            "relevant_functions": relevant_functions[:15],
            "syntax_errors": syntax_errors,
            "code_findings": code_findings[:30],
            "analysis_status": "completed"
        }

    # ==========================================
    # REPOSITORY-AWARE REASONING
    # ==========================================

    def reason_about_repository_issue(self, description, analysis):

        description = self.check_description(description)

        relevant_functions = analysis.get("relevant_functions", [])
        syntax_errors = analysis.get("syntax_errors", [])
        code_findings = analysis.get("code_findings", [])

        recommendations = []

        if syntax_errors:
            recommendations.append(
                "Investigate the reported Python syntax errors first."
            )

        if relevant_functions:
            recommendations.append(
                "Inspect the matching functions and their surrounding "
                "code to identify the relevant execution path."
            )

        if code_findings:
            recommendations.append(
                "Review the repository's reported code findings."
            )

        if not recommendations:
            recommendations.append(
                "No direct source-code match was found. Broaden the "
                "investigation by examining related modules and tests."
            )

        return {
            "operation": "repository_issue_reasoning",
            "issue_description": description,
            "repository": analysis.get("repository"),
            "relevant_function_count": len(relevant_functions),
            "syntax_error_count": len(syntax_errors),
            "code_finding_count": len(code_findings),
            "recommendations": recommendations,
            "reasoning_status": "completed"
        }

    def validate_repository_analysis(self, analysis):

        required_fields = [
            "repository",
            "total_files",
            "relevant_functions",
            "syntax_errors",
            "analysis_status"
        ]

        missing = [
            field for field in required_fields
            if field not in analysis
        ]

        valid = (
            not missing
            and analysis.get("analysis_status") == "completed"
            and isinstance(analysis.get("relevant_functions"), list)
        )

        return {
            "operation": "repository_analysis_validation",
            "valid": valid,
            "missing_fields": missing,
            "message": (
                "Analysis structure verified."
                if valid
                else "Analysis structure is incomplete."
            )
        }

    # ==========================================
    # GENERAL OPERATIONS
    # ==========================================

    def coordinate_task(self, description):

        return {
            "operation": "task_coordination",
            "task_description": description,
            "coordination_status": "ready"
        }

    def monitor_data(self, data):

        if not isinstance(data, dict):
            raise ValueError("Input must be a dictionary.")

        return {
            "operation": "system_monitoring",
            "available_fields": list(data.keys()),
            "field_count": len(data)
        }

    def check_description(self, description):

        if not isinstance(description, str) or not description.strip():
            raise ValueError("A valid issue description is required.")

        return description.strip()

    def check_numeric_list(self, data):

        if not isinstance(data, list) or not data:
            raise ValueError("Input must be a non-empty list.")

        if not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            for value in data
        ):
            raise ValueError("All values must be numbers.")


if __name__ == "__main__":

    executor = AgentExecutor()

    issue = (
        "The application crashes when an invalid "
        "configuration file is provided."
    )

    print("\n===== SOFTWARE ISSUE EXECUTION =====")

    for agent_id in [2, 3, 5]:
        result = executor.execute(agent_id, issue)
        print(f"\nAgent {agent_id}:")
        print(result)

    print("\n===== NUMERICAL EXECUTION TEST =====")

    sample_data = [45, 60, 75, 80, 90]

    analysis = executor.execute(
        2,
        "Analyze incoming system data",
        sample_data
    )

    print("\nAgent 2:")
    print(analysis)

    reasoning = executor.execute(
        3,
        "Reason about analysis results",
        analysis
    )

    print("\nAgent 3:")
    print(reasoning)

    validation = executor.execute(
        5,
        "Validate analysis results",
        analysis
    )

    print("\nAgent 5:")
    print(validation)
