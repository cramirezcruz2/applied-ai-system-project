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

This project helped me improve my Python skills and learn how to add an AI agent to an existing application.

I learned how to organize code, test my program, check for errors, and make the system explain its decisions. I also learned why it's important to let users approve changes instead of having the system make every decision on its own

## What This Project Says About Me as an AI Engineer

This project shows that I can take an existing application and improve it by adding practical AI functionality. I can approach problems by breaking them into smaller steps, developing solutions, testing results, and making improvements. 

## Project Repository

GitHub: https://github.com/cramirezcruz2/applied-ai-system-project
