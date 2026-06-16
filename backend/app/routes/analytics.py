from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.habit import Habit
from app.models.habit_log import HabitLog

router = APIRouter()


@router.get("/weekly-progress")
def weekly_progress(
    user_id: int,
    db: Session = Depends(get_db)
):

    habits = db.query(Habit).filter(
        Habit.user_id == user_id
    ).all()

    total_habits = len(habits)

    completed_logs = 0

    for habit in habits:
        logs = db.query(HabitLog).filter(
            HabitLog.habit_id == habit.id,
            HabitLog.completed == True
        ).all()

        completed_logs += len(logs)

    percentage = 0

    if total_habits > 0:
        percentage = (
            completed_logs /
            total_habits
        ) * 100

    return {
        "user_id": user_id,
        "habits": total_habits,
        "completed_logs": completed_logs,
        "percentage": round(percentage, 2)
    }

from datetime import date, timedelta
@router.get("/current-streak")
def current_streak(
    habit_id: int,
    db: Session = Depends(get_db)
):

    streak = 0
    current_day = date.today()

    while True:

        log = db.query(HabitLog).filter(
            HabitLog.habit_id == habit_id,
            HabitLog.date == current_day,
            HabitLog.completed == True
        ).first()

        if log:
            streak += 1
            current_day -= timedelta(days=1)
        else:
            break

    return {
        "habit_id": habit_id,
        "current_streak": streak
    }
