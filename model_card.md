# PawPal+ Model Card

## 1. System Overview

PawPal+ is a pet care scheduling application built with Python and Streamlit. Its AI Scheduling Assistant uses a rule-based agentic workflow to organize pet care tasks, prioritize important activities, detect scheduling conflicts, and recommend alternative times.

The system follows a plan, schedule, validate, and approve process.

## 2. How the System Works

The `PetCareAgent` performs the following steps:

1. Reviews incomplete pet care tasks.
2. Sorts tasks based on priority.
3. Finds available time slots using task durations.
4. Checks the proposed schedule for overlapping tasks.
5. Explains why tasks were kept or moved.
6. Waits for owner approval before applying changes.

The system uses Python scheduling logic rather than a generative AI model.

## 3. Limitations and Potential Biases

The system has several limitations:

- It relies on predefined scheduling rules.
- It does not learn an owner's personal preferences.
- Its scheduling decisions depend on the task information entered by the user.
- Incorrect task durations or priorities can lead to less useful schedules.

The priority system may also favor high priority tasks even when an owner would prefer a different arrangement.

## 4. Potential Misuse and Prevention

A user could rely too heavily on the generated schedule and assume every pet care need has been handled correctly.

To reduce this risk:

- The owner reviews the proposed schedule.
- The agent validates scheduling conflicts.
- The owner must approve changes before they are applied.
- Users should verify important care instructions, especially medication schedules.

## 5. Reliability and Testing

The project uses pytest to evaluate the original PawPal+ functionality and the new scheduling agent.

The latest verified test results were:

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
tests/test_pawpal.py::test_task_completion PASSED                                                                                                                        [ 58%]
tests/test_pawpal.py::test_task_addition PASSED                                                                                                                          [ 66%]
tests/test_pawpal.py::test_tasks_are_sorted_by_time PASSED                                                                                                               [ 75%]
tests/test_pawpal.py::test_daily_task_creates_next_occurrence PASSED                                                                                                     [ 83%]
tests/test_pawpal.py::test_conflict_detection_finds_duplicate_times PASSED                                                                                               [ 91%]
tests/test_pawpal.py::test_empty_schedule_returns_no_tasks PASSED                                                                                                        [100%]

============================================================================= 12 passed in 0.06s ==============================================================================
```

Tests cover priority scheduling, overlapping tasks, invalid task information, completed tasks, and owner approval.

Manual testing also confirmed that the agent can move an overlapping task to an available time slot and produce a validated schedule.

## 6. What Surprised Me During Testing

One thing that surprised me was that checking whether two tasks start at the exact same time was not enough to detect scheduling conflicts.

For example, a task from 8:00 AM to 8:30 AM conflicts with another task starting at 8:15 AM, even though their start times are different.

I improved the conflict detection logic to compare task durations and identify overlapping time periods.

## 7. AI Collaboration

I used ChatGPT and GitHub Copilot to help develop, debug, and improve PawPal+.

One suggestion I accepted was improving conflict detection to compare task durations instead of checking only whether two tasks had the same start time. This made the scheduling system more reliable.

One suggestion I revised was the scheduling approach. Instead of adding a more complicated AI model or external service, I kept the agent deterministic and rule-based. This made the project easier to understand, test, and maintain while still demonstrating an agentic workflow.

## 8. Responsible AI Reflection

This project taught me that an AI system should not only produce results but should also explain its decisions and allow people to review important actions.

PawPal+ includes validation, logging, automated testing, and owner approval to make its scheduling process more understandable and reliable.