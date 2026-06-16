from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.habit import Habit
from app.schemas.habit import HabitCreate

router = APIRouter()


@router.post("/habits")
def create_habit(
    habit: HabitCreate,
    db: Session = Depends(get_db)
):

    new_habit = Habit(
        name=habit.name,
        user_id=habit.user_id
    )

    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)

    return {
        "message": "Habit created",
        "habit_id": new_habit.id,
        "name": new_habit.name
    }

@router.get("/habits")
def get_habits(
    user_id: int,
    db: Session = Depends(get_db)
):

    habits = db.query(Habit).filter(
        Habit.user_id == user_id
    ).all()

    return habits

from app.models.habit_log import HabitLog
from app.schemas.habit_log import HabitLogCreate

@router.post("/habit-log")
def create_habit_log(
    log: HabitLogCreate,
    db: Session = Depends(get_db)
):

    new_log = HabitLog(
        habit_id=log.habit_id,
        date=log.date,
        completed=log.completed
    )

    db.add(new_log)
    db.commit()
    db.refresh(new_log)

    return {
        "message": "Habit logged",
        "log_id": new_log.id
    }

@router.get("/habit-logs")
def get_habit_logs(
    habit_id: int,
    db: Session = Depends(get_db)
):

    logs = db.query(HabitLog).filter(
        HabitLog.habit_id == habit_id
    ).all()

    return logs

from app.services.auth_dependency import get_current_user
@router.get("/my-habits")
def my_habits(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    habits = db.query(Habit).filter(
        Habit.user_id == user_id
    ).all()

    return habits