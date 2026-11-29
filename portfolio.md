# PawPal+ — AI-Powered Pet Care Scheduling System

**Project Type:** Applied AI System  
**Course:** AI110  
**Developer:** Cesar Ramirez  
**Technologies:** Python, Streamlit, pytest, Git, GitHub

## Project Overview

PawPal+ is a pet care scheduling application designed to help pet owners organize daily activities for their pets. I expanded the original application by developing a rule-based AI Scheduling Assistant that prioritizes tasks, identifies scheduling conflicts, recommends alternative time slots, and explains its decisions.

The system uses an agentic workflow that follows four main stages: planning, scheduling, validation, and owner approval.

## Key Features

- Pet profile management
- Pet care task creation and editing
- Task priorities and durations
- Daily scheduling
- Automatic resolution of overlapping tasks
- Explanations for scheduling decisions
- Schedule validation
- Owner approval before applying changes
- Logging of scheduling activity

## AI Implementation

I developed a Python class called `PetCareAgent` in `agent.py`.

The agent reviews incomplete tasks, prioritizes them, finds available time slots, and checks the proposed schedule for conflicts. It also explains why tasks were kept at their original times or moved to different times.

The agent uses deterministic, rule-based logic rather than a generative AI model. This approach makes the scheduling process easier to understand, test, and maintain.

## Testing and Reliability

I used pytest to test the original PawPal+ functionality and the new scheduling agent.

**Automated testing:** 12 tests passed.

**Manual testing:** 3 out of 3 tests passed.

The tests covered task prioritization, overlapping schedules, invalid task information, completed tasks, and owner approval.

## Design Decisions

I chose a rule-based scheduling agent because I wanted the system to make predictable decisions that could be tested. I also included owner approval so that the application would not automatically apply scheduling changes without user permission.

One important improvement was changing conflict detection to compare task durations instead of checking only whether two tasks had identical start times.

## What I Learned

This project helped me improve my Python skills and learn how to integrate an agentic workflow into an existing application.

I learned the importance of modular programming, automated testing, input validation, logging, and explaining system decisions. I also learned that a useful AI application should keep people involved when important decisions or changes are being made.

## Project Repository

GitHub: https://github.com/cramirezcruz2/applied-ai-system-project
