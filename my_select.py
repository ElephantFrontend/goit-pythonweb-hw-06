from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Student, Grade, Subject, Teacher, Group


def select_1(session: Session):
    # 5 студентів із найбільшим середнім балом
    return (
        session.query(Student, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .group_by(Student.id)
        .order_by(func.avg(Grade.grade).desc())
        .limit(5)
        .all()
    )


def select_2(session: Session, subject_id: int):
    # Студент із найвищим середнім балом з певного предмета
    return (
        session.query(Student, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(func.avg(Grade.grade).desc())
        .first()
    )


def select_3(session: Session, subject_id: int):
    # Середній бал у групах з певного предмета
    return (
        session.query(Group.name, func.avg(Grade.grade).label("avg_grade"))
        .join(Group.students)
        .join(Student.grades)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id)
        .all()
    )


def select_4(session: Session):
    # Середній бал на потоці (всі оцінки)
    return session.query(func.avg(Grade.grade)).scalar()


def select_5(session: Session, teacher_id: int):
    # Курси, які читає певний викладач
    return session.query(Subject).filter(Subject.teacher_id == teacher_id).all()


def select_6(session: Session, group_id: int):
    # Студенти певної групи
    return session.query(Student).filter(Student.group_id == group_id).all()


def select_7(session: Session, group_id: int, subject_id: int):
    # Оцінки студентів у групі з певного предмета
    return (
        session.query(Student.name, Grade.grade)
        .join(Grade)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .all()
    )


def select_8(session: Session, teacher_id: int):
    # Середній бал, який ставить певний викладач зі своїх предметів
    return (
        session.query(func.avg(Grade.grade))
        .join(Grade.subject)
        .filter(Subject.teacher_id == teacher_id)
        .scalar()
    )


def select_9(session: Session, student_id: int):
    # Курси, які відвідує певний студент
    return (
        session.query(Subject)
        .join(Grade)
        .filter(Grade.student_id == student_id)
        .distinct()
        .all()
    )


def select_10(session: Session, student_id: int, teacher_id: int):
    # Курси, які певному студенту читає певний викладач
    return (
        session.query(Subject)
        .join(Grade)
        .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
        .distinct()
        .all()
    )
