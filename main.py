from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from my_select import *
from models import Student, Group, Teacher

DATABASE_URL = "postgresql://postgres:mysecretpassword@localhost:5432/postgres"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)


def main():
    session = Session()

    top_students = select_1(session)
    print("Top 5 students by average grade:")
    for student, avg_grade in top_students:
        print(f"{student.name}: {avg_grade:.2f}")

    session.close()


if __name__ == "__main__":
    main()
