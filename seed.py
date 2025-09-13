from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Group, Student, Teacher, Subject, Grade
from faker import Faker
import random

DATABASE_URL = "postgresql://postgres:mysecretpassword@localhost:5432/postgres"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

fake = Faker()


def seed():
    Base.metadata.create_all(engine)
    session = Session()

    # Групи
    groups = [Group(name=f"Group {i}") for i in range(1, 4)]
    session.add_all(groups)
    session.commit()

    # Викладачі
    teachers = [Teacher(name=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    session.commit()

    # Предмети
    subjects = []
    for i in range(1, 9):
        subjects.append(Subject(name=f"Subject {i}", teacher=random.choice(teachers)))
    session.add_all(subjects)
    session.commit()

    # Студенти
    students = []
    for _ in range(40):
        group = random.choice(groups)
        students.append(Student(name=fake.name(), group=group))
    session.add_all(students)
    session.commit()

    # Оцінки
    for student in students:
        count = random.randint(10, 20)
        for _ in range(count):
            subject = random.choice(subjects)
            grade_value = round(random.uniform(60, 100), 2)
            date_received = fake.date_time_between(start_date="-1y", end_date="now")
            grade = Grade(
                student=student,
                subject=subject,
                grade=grade_value,
                date_received=date_received,
            )
            session.add(grade)
    session.commit()
    session.close()


if __name__ == "__main__":
    seed()
