
"""
PawPal+ AI Scheduling Agent

Plans, prioritizes, and validates pet-care schedules.
The agent proposes changes but does not apply them
until the owner approves the plan.
"""

import logging
from dataclasses import dataclass, field
from datetime import date, time, datetime, timedelta

from pawpal_system import Scheduler, Task


# Record important agent activities and errors.
logging.basicConfig(
    filename="pawpal_agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

PRIORITY_ORDER = {
    "high": 0,
    "medium": 1,
    "low": 2
}


@dataclass
class PlannedTask:
    task: Task
    pet_name: str
    original_time: time
    proposed_time: time
    reason: str


@dataclass
class AgentPlan:
    plan_date: date
    scheduled: list[PlannedTask] = field(default_factory=list)
    unscheduled: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


class PetCareAgent:

    def __init__(
        self,
        scheduler: Scheduler,
        start_time: time = time(7, 0),
        end_time: time = time(21, 0)
    ):
        self.scheduler = scheduler
        self.start_time = start_time
        self.end_time = end_time

        if start_time >= end_time:
            raise ValueError("Start time must be before end time.")

    def plan_day(self, plan_date: date) -> AgentPlan:
        """Create a proposed schedule for one day."""

        logging.info("Starting schedule planning for %s", plan_date)

        plan = AgentPlan(plan_date=plan_date)

        # Find all incomplete tasks for the selected date.
        pet_tasks = []

        for pet in self.scheduler.owner.pets:
            for task in pet.tasks:
                if task.scheduled_date == plan_date and not task.completed:
                    pet_tasks.append((pet.name, task))

        # Prioritize high, medium, and low priority tasks.
        pet_tasks.sort(
            key=lambda item: (
                PRIORITY_ORDER.get(item[1].priority.lower(), 3),
                item[1].time
            )
        )

        # Keep track of time slots already assigned.
        occupied_slots = []

        for pet_name, task in pet_tasks:

            # Validate task information.
            if task.priority.lower() not in PRIORITY_ORDER:
                plan.unscheduled.append(
                    f"{task.description}: Invalid priority."
                )
                continue

            if (
                not isinstance(task.duration_minutes, int)
                or isinstance(task.duration_minutes, bool)
                or not 1 <= task.duration_minutes <= 240
            ):
                plan.unscheduled.append(
                    f"{task.description}: Invalid duration."
                )
                continue

            # Start at the requested time or the beginning
            # of the owner's available scheduling window.
            candidate = max(task.time, self.start_time)

            candidate_start = datetime.combine(plan_date, candidate)
            candidate_end = datetime.combine(
                plan_date, self.end_time
            )

            duration = timedelta(minutes=task.duration_minutes)

            # Find the next available time without overlapping.
            while candidate_start + duration <= candidate_end:

                conflict_end = None

                for occupied_start, occupied_end in occupied_slots:

                    if (
                        candidate_start < occupied_end
                        and candidate_start + duration > occupied_start
                    ):
                        conflict_end = occupied_end
                        break

                if conflict_end is None:
                    break

                candidate_start = conflict_end

            # Check whether the task fits within the available hours.
            if candidate_start + duration > candidate_end:
                plan.unscheduled.append(
                    f"{task.description}: No available time slot."
                )
                continue

            proposed_time = candidate_start.time()

            # Explain the agent's scheduling decision.
            if proposed_time == task.time:
                reason = (
                    f"Kept the requested time because the slot "
                    f"is available. Priority: {task.priority}."
                )
            else:
                reason = (
                    f"Moved from {task.time.strftime('%I:%M %p')} "
                    f"to {proposed_time.strftime('%I:%M %p')} "
                    f"to avoid a scheduling conflict. "
                    f"Priority: {task.priority}."
                )

            planned_task = PlannedTask(
                task=task,
                pet_name=pet_name,
                original_time=task.time,
                proposed_time=proposed_time,
                reason=reason
            )

            plan.scheduled.append(planned_task)

            occupied_slots.append((
                candidate_start,
                candidate_start + duration
            ))

        # Sort the proposed schedule by its final time.
        plan.scheduled.sort(
            key=lambda item: item.proposed_time
        )

        # Check the agent's work before returning the plan.
        plan.errors = self.validate_plan(plan)

        logging.info(
            "Planning complete. Scheduled: %s, Unscheduled: %s",
            len(plan.scheduled),
            len(plan.unscheduled)
        )

        return plan

    def validate_plan(self, plan: AgentPlan) -> list[str]:
        """Check for invalid times and overlapping tasks."""

        errors = []

        for item in plan.scheduled:

            start = datetime.combine(
                plan.plan_date, item.proposed_time
            )

            end = start + timedelta(
                minutes=item.task.duration_minutes
            )

            if item.proposed_time < self.start_time:
                errors.append(
                    f"{item.task.description} starts too early."
                )

            if end > datetime.combine(
                plan.plan_date, self.end_time
            ):
                errors.append(
                    f"{item.task.description} ends too late."
                )

        # Check every pair of proposed tasks for overlap.
        for i, first in enumerate(plan.scheduled):

            first_start = datetime.combine(
                plan.plan_date, first.proposed_time
            )
            first_end = first_start + timedelta(
                minutes=first.task.duration_minutes
            )

            for second in plan.scheduled[i + 1:]:

                second_start = datetime.combine(
                    plan.plan_date, second.proposed_time
                )
                second_end = second_start + timedelta(
                    minutes=second.task.duration_minutes
                )

                if (
                    first_start < second_end
                    and second_start < first_end
                ):
                    errors.append(
                        f"Conflict between {first.task.description} "
                        f"and {second.task.description}."
                    )

        return errors

    def apply_plan(
        self,
        plan: AgentPlan,
        approved: bool = False
    ) -> None:
        """Apply proposed times only after owner approval."""

        if not approved:
            raise PermissionError(
                "Owner approval is required before applying the plan."
            )

        if plan.errors:
            raise ValueError(
                "Cannot apply a plan with validation errors."
            )

        # Apply the approved schedule.
        for item in plan.scheduled:
            item.task.time = item.proposed_time

        logging.info("Owner approved and applied the schedule.")
