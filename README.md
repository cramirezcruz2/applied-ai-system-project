# PawPal+ Applied AI System

## Project Overview

PawPal+ is an upgraded version of my original **Module 2 PawPal+ project**. The original application was designed to help pet owners manage pet information, organize care tasks, and create daily schedules.

For this AI110 final project, I extended PawPal+ with a rule-based AI Scheduling Assistant that prioritizes important pet care tasks, detects overlapping schedules, recommends available time slots, and explains its scheduling decisions.

## Original Project: Module 2 PawPal+

The original PawPal+ application was built using Python and Streamlit. It allowed users to enter owner and pet information, create and edit pet care tasks, set task durations and priorities, and view daily schedules.

The original system also included task filtering, recurring tasks, and scheduling conflict detection.

## New AI Features

The upgraded PawPal+ application includes an agentic scheduling workflow.

The `PetCareAgent` follows a plan, validate, and apply process:

1. **Plan:** Reviews incomplete pet care tasks and sorts them by priority.
2. **Schedule:** Finds available time slots while considering task durations and overlapping activities.
3. **Validate:** Checks the proposed schedule for conflicts and scheduling errors.
4. **Explain:** Provides reasons for keeping or changing task times.
5. **Apply:** Waits for owner approval before updating the schedule.

The agent uses deterministic Python scheduling rules. It does not rely on a generative AI model or an external AI API.

### Main Features

- Add and manage pet information.
- Create, edit, and complete pet care tasks.
- Set task dates, times, priorities, and durations.
- Generate daily schedules automatically.
- Prioritize high-priority tasks.
- Detect overlapping tasks based on duration.
- Recommend alternative time slots.
- Explain scheduling decisions.
- Validate proposed schedules.
- Require owner approval before applying changes.
- Record agent activity through logging.

## Architecture Overview

The system uses a Streamlit interface connected to the PawPal+ scheduling system and the `PetCareAgent`.

The agent receives incomplete tasks from the scheduler, sorts them by priority, finds available time slots, validates the proposed plan, and waits for owner approval before making changes.

The architecture diagram is located at:

`diagrams/architecture.mmd`

## Project Structure

```text
pawpal-ai-final/
│
├── app.py
├── agent.py
├── pawpal_system.py
├── main.py
├── README.md
├── model_card.md
├── ai_interactions.md
├── requirements.txt
│
├── assets/
│
├── diagrams/
│   ├── architecture.mmd
│   ├── uml.mmd
│   └── uml_final.mmd
│
├── evidence/
│   └── pytest-results.txt
│
└── tests/
    ├── test_agent.py
    └── test_pawpal.py
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/cramirezcruz2/applied-ai-system-project.git
cd applied-ai-system-project
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Run the tests

```bash
python -m pytest
```

## Sample Interactions

The following examples demonstrate the behavior of the PawPal+ AI Scheduling Assistant during manual testing.

### Example 1: Scheduling Overlapping Tasks

**Input:**

```text
Feed Max
Time: 8:00 AM
Duration: 20 minutes
Priority: High

Walk Max
Time: 8:00 AM
Duration: 30 minutes
Priority: Low
```

**Actual Agent Output:**

```text
Proposed Schedule:

8:00 AM - Feed (Max)
Priority: High

8:20 AM - Walk (Max)
Priority: Low

Reason:
Feed remained at its requested time because the slot was available.
Walk moved from 8:00 AM to 8:20 AM to avoid a scheduling conflict.

Plan validation: Passed
```

**Result:** Passed. The owner approved the proposed schedule, and the Daily Schedule displayed the updated times.

### Example 2: Tasks Without Scheduling Conflicts

**Input:**

```text
Feed Max
Time: 9:00 AM
Duration: 15 minutes
Priority: High

Afternoon walk
Time: 2:00 PM
Duration: 30 minutes
Priority: Medium
```

**Actual Result:**

```text
9:00 AM - Feed Max
2:00 PM - Afternoon walk

Both tasks kept their original times.
Plan validation: Passed
```

**Result:** Passed. The agent recognized that both requested time slots were available and did not unnecessarily move either task.

### Example 3: Invalid Task Duration

**Input:**

```text
Task: Long walk
Duration: 300 minutes
Priority: High
```

**Application Output:**

```text
Error: Number is outside the allowed range.
Please enter a value between 1 and 240.
```

**Result:** Passed. The application rejected the invalid duration and prevented it from being entered through the task form.


## Design Decisions and Trade-offs

I chose a rule-based agentic workflow because pet care scheduling depends on clear constraints such as task priority, duration, and available time.

The agent uses predictable scheduling rules instead of relying on a generative AI model. This makes its decisions easier to understand and test.

One trade-off is that the system does not understand natural language requests or learn individual owner preferences. Its scheduling decisions are based on the rules implemented in Python.

Owner approval is required before proposed changes are applied. This provides a human checkpoint and helps prevent unwanted schedule changes.

## Testing and Reliability

PawPal+ uses automated tests with pytest to check its scheduling logic and agent behavior.

The test suite includes checks for:

- Original PawPal+ functionality.
- Priority-based scheduling.
- Resolving overlapping tasks.
- Invalid task durations.
- Invalid task priorities.
- Excluding completed tasks.
- Requiring owner approval before applying changes.

**Latest verified test results:**

```text
============================================================================= test session starts =============================================================================
platform win32 -- Python 3.13.2, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\Cesar\AppData\Local\Programs\Python\Python313\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Cesar\pawpal-ai-final
plugins: anyio-4.15.1
collected 12 items                                                                                                                                                             

tests/test_agent.py::test_high_priority_task_is_scheduled_first PASSED                                                                                                   [  8%]
tests/test_agent.py::test_agent_resolves_overlapping_tasks PASSED                                                                                                        [ 16%]
tests/test_agent.py::test_invalid_duration_is_rejected PASSED                                                                                                            [ 25%]
tests/test_agent.py::test_invalid_priority_is_rejected PASSED                                                                                                            [ 33%]
tests/test_agent.py::test_completed_tasks_are_not_scheduled PASSED                                                                                                       [ 41%]
tests/test_agent.py::test_owner_approval_is_required PASSED                                                                                                              [ 50%]
tests/test_pawpal.py::test_task_completion PASSED                                                                                                                        [ 58%]
tests/test_pawpal.py::test_task_addition PASSED                                                                                                                          [ 66%]
tests/test_pawpal.py::test_tasks_are_sorted_by_time PASSED                                                                                                               [ 75%]
tests/test_pawpal.py::test_daily_task_creates_next_occurrence PASSED                                                                                                     [ 83%]
tests/test_pawpal.py::test_conflict_detection_finds_duplicate_times PASSED                                                                                               [ 91%]
tests/test_pawpal.py::test_empty_schedule_returns_no_tasks PASSED                                                                                                        [100%]

============================================================================= 12 passed in 0.06s ==============================================================================
```

The application also uses logging and schedule validation to help identify errors and prevent invalid scheduling changes.

### Manual Testing Results

Three additional manual tests were performed using the Streamlit application.

| Test | Expected Behavior | Result |
|---|---|---|
| Overlapping tasks | Move lower-priority task to an available time | Passed |
| No scheduling conflicts | Keep original task times | Passed |
| Invalid duration | Reject duration above 240 minutes | Passed |

**Overall manual testing: 3 out of 3 passed.**

## Reflection

This project helped me understand how an existing Python application can be extended into an applied AI system. I learned how an agentic workflow can plan tasks, make decisions, validate results, and involve a human before taking action.

I also learned the importance of testing scheduling behavior and making sure the system handles conflicts instead of simply creating a schedule that looks correct.