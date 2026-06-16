from fastapi import FastAPI

from app.database import Base, engine
from app.models.user import User
from app.models.habit import Habit
from app.models.habit_log import HabitLog

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Discipline Monitor API"
)

@app.get("/")
def home():
    return {
        "message": "Discipline Monitor Running"
    }
@app.get("/health")
def health():
    return {"status": "database connected"}

from app.routes.auth import router as auth_router

app = FastAPI(
    title="Discipline Monitor API"
)

app.include_router(auth_router)

from app.routes.habits import router as habit_router

app.include_router(habit_router)

from app.routes.analytics import router as analytics_router
app.include_router(analytics_router)