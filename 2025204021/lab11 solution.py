def scramble_string(s):
    mid = (len(s) + 1) // 2
    first_half = s[:mid]
    second_half = s[mid:]
    return first_half + second_half[::-1]


def sort_courses(course_list):
    return sorted(course_list, key=lambda x: x[1], reverse=True)


def set_operations(robotics_club, ai_club):
    robotics_set = set(robotics_club)
    ai_set = set(ai_club)   
    
    intersection = sorted(list(robotics_set & ai_set))
    union = sorted(list(robotics_set | ai_set))
    difference = sorted(list(robotics_set - ai_set))
    
    return intersection, union, difference


def create_student_dict(robotics_club, ai_club):
    student_dict = {}
    
    for student in robotics_club:
        if student not in student_dict:
            student_dict[student] = []
        student_dict[student].append("robotics_club")
    
    for student in ai_club:
        if student not in student_dict:
            student_dict[student] = []
        student_dict[student].append("ai_club")
    
    for student in student_dict:
        student_dict[student] = sorted(student_dict[student])
    
    return student_dict


def save_results_to_file():
    scrambled = scramble_string("AUTOMATION")
    
    courses = [('CS101', 50), ('MA202', 35), ('EE301', 45), ('PY451', 30)]
    sorted_courses = sort_courses(courses)
    
    robotics_club = ["Kunal", "Aditi", "Rohan", "Priya", "Vikram"]
    ai_club = ["Priya", "Sameer", "Aditi", "Neha", "Rohan"]
    
    intersection, union, difference = set_operations(robotics_club, ai_club)
    student_dict = create_student_dict(robotics_club, ai_club)
    
    with open('results.txt', 'w') as f:
        f.write("--- SCRABBLED STRING ---\n")
        f.write(f"{scrambled}\n")
        f.write("--- SORTED COURSES ---\n")
        f.write(f"{sorted_courses}\n")
        f.write("--- SET OPERATIONS ---\n")
        f.write(f"Intersection: {intersection}\n")
        f.write(f"Union: {union}\n")
        f.write(f"Difference: {difference}\n")
        f.write("--- STUDENT DICTIONARY ---\n")
        f.write(f"{student_dict}\n")


if __name__ == "__main__":
    save_results_to_file()
