from sqlalchemy import Column, Integer, Date, Boolean, ForeignKey
from app.database import Base


class HabitLog(Base):
    __tablename__ = "habit_logs"

    id = Column(Integer, primary_key=True, index=True)

    habit_id = Column(
        Integer,
        ForeignKey("habits.id")
    )

    date = Column(Date)

    completed = Column(Boolean, default=False)