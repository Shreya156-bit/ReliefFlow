def run_agent(villages, food, medical):
    """
    Goal-directed disaster relief agent.
    Selects tools based on its current observations and goal.
    """

    trace = []
    observations = {}
    plan = None

    # Tool 1: Inspect village requests
    def get_requests():
        return [v.copy() for v in villages]

    # Tool 2: Inspect available inventory
    def get_inventory():
        return {
            "food": food,
            "medical": medical
        }

    # Tool 3: Analyse requests and determine priority
    def analyse_requests():
        priority = {
            "Critical": 1,
            "Severe": 2,
            "Moderate": 3,
            "Low": 4
        }

        ordered = sorted(
            villages,
            key=lambda v: (
                priority.get(v["Severity"], 5),
                -v["Affected People"]
            )
        )

        return ordered

    # Tool 4: Prepare allocation proposal
    def propose_allocation():
        nonlocal plan

        remaining_food = food
        remaining_medical = medical
        plan = []

        ordered = observations["analysed_requests"]

        for village in ordered:
            food_given = min(
                village["Food Required"],
                remaining_food
            )

            medical_given = min(
                village["Medical Required"],
                remaining_medical
            )

            remaining_food -= food_given
            remaining_medical -= medical_given

            plan.append({
                "Village": village["Village"],
                "Severity": village["Severity"],
                "Food Allocated": food_given,
                "Medical Allocated": medical_given,
                "Food Shortage": (
                    village["Food Required"] - food_given
                ),
                "Medical Shortage": (
                    village["Medical Required"] - medical_given
                )
            })

        return plan

    # Tool 5: Analyse shortages
    def analyse_shortages():
        return {
            "Food Shortage": sum(
                item["Food Shortage"] for item in plan
            ),
            "Medical Shortage": sum(
                item["Medical Shortage"] for item in plan
            )
        }

    tools = {
        "get_requests": get_requests,
        "get_inventory": get_inventory,
        "analyse_requests": analyse_requests,
        "propose_allocation": propose_allocation,
        "analyse_shortages": analyse_shortages
    }

    # Agent goal and decision-making loop
    goal = "Prepare a relief allocation proposal"

    steps = 0

    while steps < 5:
        steps += 1

        # Select the next tool based on missing information
        if "requests" not in observations:
            selected_tool = "get_requests"

        elif "inventory" not in observations:
            selected_tool = "get_inventory"

        elif "analysed_requests" not in observations:
            selected_tool = "analyse_requests"

        elif plan is None:
            selected_tool = "propose_allocation"

        elif "shortages" not in observations:
            selected_tool = "analyse_shortages"

        else:
            break

        # Execute selected tool
        result = tools[selected_tool]()

        # Store observations
        if selected_tool == "get_requests":
            observations["requests"] = result

        elif selected_tool == "get_inventory":
            observations["inventory"] = result

        elif selected_tool == "analyse_requests":
            observations["analysed_requests"] = result

        elif selected_tool == "propose_allocation":
            pass

        elif selected_tool == "analyse_shortages":
            observations["shortages"] = result

        trace.append({
            "Step": steps,
            "Decision": selected_tool,
            "Result": result
        })

    if plan is None:
        return None, "Unable to prepare allocation.", trace

    explanation = (
        f"Goal: {goal}.\n\n"
        "The agent inspected village requests and available inventory, "
        "analysed disaster severity, prepared an allocation proposal, "
        "and checked remaining shortages.\n\n"
        f"Total food shortage: "
        f"{observations['shortages']['Food Shortage']} kits.\n"
        f"Total medical shortage: "
        f"{observations['shortages']['Medical Shortage']} kits.\n\n"
        "This is a proposed allocation. Human approval is required "
        "before inventory is updated."
    )

    return plan, explanation, trace