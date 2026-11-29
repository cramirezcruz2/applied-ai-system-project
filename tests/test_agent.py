
from datetime import date, time

import pytest

from agent import PetCareAgent
from pawpal_system import Owner, Pet, Scheduler, Task


TEST_DATE = date(2026, 11, 25)


def create_agent(tasks):
    """Create a test owner, pet, scheduler, and agent."""

    owner = Owner(name="Jordan")
    pet = Pet(name="Max", species="Dog", age=3)

    owner.add_pet(pet)

    for task in tasks:
        pet.add_task(task)

    scheduler = Scheduler(owner=owner)

    return PetCareAgent(scheduler), pet


def create_task(description, task_time, priority="medium",
                duration=20, completed=False):

    return Task(
        description=description,
        time=task_time,
        priority=priority,
        duration_minutes=duration,
        scheduled_date=TEST_DATE,
        completed=completed
    )


def test_high_priority_task_is_scheduled_first():
    tasks = [
        create_task("Walk Max", time(8, 0), "low"),
        create_task("Feed Max", time(8, 0), "high")
    ]

    agent, pet = create_agent(tasks)

    plan = agent.plan_day(TEST_DATE)

    assert plan.scheduled[0].task.description == "Feed Max"
    assert plan.scheduled[0].proposed_time == time(8, 0)
    assert plan.scheduled[1].proposed_time == time(8, 20)


def test_agent_resolves_overlapping_tasks():
    tasks = [
        create_task("Walk Max", time(8, 0), duration=30),
        create_task("Feed Max", time(8, 15), duration=20)
    ]

    agent, pet = create_agent(tasks)

    plan = agent.plan_day(TEST_DATE)

    assert len(plan.scheduled) == 2
    assert plan.scheduled[0].proposed_time == time(8, 0)
    assert plan.scheduled[1].proposed_time == time(8, 30)
    assert plan.errors == []


def test_invalid_duration_is_rejected():
    tasks = [
        create_task("Walk Max", time(8, 0), duration=0)
    ]

    agent, pet = create_agent(tasks)

    plan = agent.plan_day(TEST_DATE)

    assert len(plan.scheduled) == 0
    assert len(plan.unscheduled) == 1


def test_invalid_priority_is_rejected():
    tasks = [
        create_task("Walk Max", time(8, 0), priority="urgent")
    ]

    agent, pet = create_agent(tasks)

    plan = agent.plan_day(TEST_DATE)

    assert len(plan.scheduled) == 0
    assert "Invalid priority" in plan.unscheduled[0]


def test_completed_tasks_are_not_scheduled():
    tasks = [
        create_task("Feed Max", time(8, 0), completed=True)
    ]

    agent, pet = create_agent(tasks)

    plan = agent.plan_day(TEST_DATE)

    assert len(plan.scheduled) == 0


def test_owner_approval_is_required():
    tasks = [
        create_task("Walk Max", time(8, 0), duration=30),
        create_task("Feed Max", time(8, 15), duration=20)
    ]

    agent, pet = create_agent(tasks) 

    plan = agent.plan_day(TEST_DATE)

    original_time = tasks[1].time

    with pytest.raises(PermissionError):
        agent.apply_plan(plan)

    assert tasks[1].time == original_time

    agent.apply_plan(plan, approved=True)

    assert tasks[1].time == time(8, 30)
