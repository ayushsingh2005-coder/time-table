import pandas as pd
import random

def generate_timetable(courses_csv, faculty_csv, rooms_csv, students_csv):
    courses = pd.read_csv(courses_csv)
    faculty = pd.read_csv(faculty_csv)
    rooms = pd.read_csv(rooms_csv)
    students = pd.read_csv(students_csv)

    timetable = []
    slots = ["Mon 9-11", "Mon 11-1", "Mon 2-4",
             "Tue 9-11", "Tue 11-1", "Tue 2-4",
             "Wed 9-11", "Wed 11-1", "Wed 2-4",
             "Thu 9-11", "Thu 11-1", "Thu 2-4",
             "Fri 9-11", "Fri 11-1", "Fri 2-4"]

    for _, row in courses.iterrows():
        course = row["course_name"]
        group = row["group_id"]
        possible_faculty = str(row["possible_faculty"]).split(";")
        faculty_id = random.choice(possible_faculty)

        available_fac = faculty[faculty["faculty_id"] == faculty_id]
        if not available_fac.empty:
            fac_slots = str(available_fac.iloc[0]["available_slots"]).split(";")
            slot = random.choice(fac_slots)
        else:
            slot = random.choice(slots)

        room = rooms.sample(1).iloc[0]["name"]
        timetable.append({
            "Course": course,
            "Group": group,
            "Faculty": faculty_id,
            "Room": room,
            "Slot": slot
        })

    df = pd.DataFrame(timetable)
    return df
