import random
from datetime import datetime, timedelta

def add_student(student_file):
    student_file = open('students.txt', 'a')
    s_list = []
    fst_name = input('Enter the first name of the student:\n')
    sec_name = input('Enter the last name of the student: \n')
    mid_name = input('Enter the middle name (just press emter and leave it blank if no middle name) of the student:\n')
    major = ("Select student's major:\n"
            "                CE: Computational Engineering\n"
            "                EE: Electrical Engineering\n"
            "                ET: Energy Technology\n"
            "                ME: Mechanical Engineering\n"
            "                SE: Software Engineering")
    print(major)
    selection = input('What is your selection?\n')
    student_id = random.randrange(10000, 100000)
    s_list.append(str(student_id))
    s_list.append(sec_name)
    s_list.append(fst_name)
    s_list.append(mid_name)
    mail = f'{s_list[2]}.{s_list[1]}@lut.fi'.lower()
    s_list.append(mail)
    now = datetime.now()
    year = now.strftime('%Y')
    s_list.append(str(year))
    if selection in ['CE', 'EE', 'ET', 'ME', 'SE']:
        s_list.append(selection)
    print(f'Student added successfully!')
    for items in s_list[:-1]:
        student_file.write(items + ',')
    student_file.write(s_list[-1] + '\n')
    student_file.close()

def search_student():
    student_file = open('students.txt', 'r')
    student_chars = input('Give at least 3 characters of the students first, middle or last name:\n')
    print('Matching students:')
    for lines in student_file:
        parts = lines.strip().split(',')
        try:
            id = parts[0]
            last_name = parts[1].lower()
            first_name = parts[2].lower()
            if len(parts) > 3:
                middle_name = parts[3].lower()
            else:
                ''

        except IndexError:
            continue 

        if student_chars in last_name or student_chars in first_name or student_chars in middle_name:
            full_name = f'{parts[2]}'
            if parts[3]:
                full_name += f' {parts[3]}'
            print(f'ID: {id}, {parts[1]}, {full_name}')

def search_course(course_file):
    course_file = open('courses.txt', 'r')
    course_chars = input('Give at least 3 characters of the name of the course or the teacher:\n')
    for c_lines in course_file:
        c_parts = c_lines.strip().split(',')
        try:
            c_id = c_parts[0]
            course_name = c_parts[1].lower()
            course_teacher = c_parts[3].lower()
            try:
                course_teacher2 = c_parts[4].lower()
            except IndexError:
                course_teacher2 = ''
        except IndexError:
            continue
        if course_chars in course_name or course_chars in course_teacher or course_chars in course_teacher2:
            try:
                print(f'ID: {c_id}, Name: {c_parts[1]}, Teacher(s): {c_parts[3]}, {c_parts[4]}')
            except IndexError:
                print(f'ID: {c_id}, Name: {c_parts[1]}, Teacher(s): {c_parts[3]}')


def add_course_completion(passed_file):
    course_file = open('courses.txt','r')
    student_file = open('students.txt', 'r')
    passed_file = open('passed.txt', 'r')
    students = []
    courses = []
    passed1 = []
    new_lst = []
    grade = ['1', '2', '3', '4', '5']
    for rows in course_file:
        course_id = rows.strip().split(',')[0]
        courses.append(course_id)
    for rows2 in student_file:
        student_id = rows2.strip().split(',')[0]
        students.append(student_id)
    for rows3 in passed_file:
        passed_students = rows3.strip().split(',')
        passed1.append(passed_students)

    passed_file.close()   
    passed_file = open('passed.txt', 'a')

    while True:
        course_id = input('Give the course ID:\n')
        if course_id in courses:
            new_lst.append(course_id)
            break
    while True:
        student_id = input('Give the student ID:\n')
        if student_id in students:
            new_lst.append(student_id)
            break
        else:
            print('Student not found. Try again!')

    while True:
        input_grade = input('Give the grade:\n')
        if input_grade in grade:   
            break
        else:
            print('Grade is not a correct grade.')

    valid_date = False
    while True:
        passed_date = input('Enter a date (YYYY-MM-DD):\n')
        try:
            today = datetime.today().date()
            d1 = datetime.strptime(passed_date, '%Y-%m-%d').date()
            time_difference = timedelta(days=30)
            past_date = today - time_difference

            if d1 > today:
                print('Input date is later than today. Try again!')
                continue
            if d1 < past_date:
                print('Input date is older than 30 days. Contact "opinto".')
                break

            new_lst.append(passed_date)
            new_lst.append(input_grade)
            valid_date = True
            break
        except ValueError:
            print('Invalid date format. Use YYYY-MM-DD. Try again!')    
    if valid_date:
        course_id = new_lst[0]
        student_id = new_lst[1]
        passed_date = new_lst[2]
        input_grade = int(new_lst[3])

        writing_to_file = True

        for records in passed1:
            if records[0] == course_id and records[1] == student_id:
                existing_grade = int(records[3])
                if input_grade < existing_grade:
                    print('The input grade is less than the grade registered')
                    return
                    
                elif input_grade == existing_grade:
                    print('The grade for this course already exists in the records')
                    return
                else:
                    writing_to_file = True

        if writing_to_file:
            for passed_items in new_lst[:-1]:
                passed_file.write(str(passed_items) + ',')
            passed_file.write(str(new_lst[-1]) + '\n')
            print('Course completion added.')
            
                        

def show_record():
    student_file = open('students.txt', 'r')
    course_file = open('courses.txt', 'r')
    passed_file = open('passed.txt', 'r')

    students = []
    courses = []
    passed = []

    for line in course_file:
        course_data = line.strip().split(',')
        courses.append(course_data)
    
    for line in student_file:
        student_data = line.strip().split(',')
        students.append(student_data)
    
    for line in passed_file:
        passed_data = line.strip().split(',')
        passed.append(passed_data)

    student_file.close()
    course_file.close()
    passed_file.close()

    ask_student_id = input('Give the student ID:\n')

    student_found = False
    for student in students:
        if student[0] == ask_student_id:
            student_found = True

            major = student[6]
            if major == 'CE':
                major_full = 'Computational Engineering'
            elif major == 'EE':
                major_full = 'Electrical Engineering'
            elif major == 'ET':
                major_full = 'Energy Technology'
            elif major == 'ME':
                major_full = 'Mechanical Engineering'
            elif major == 'SE':
                major_full = 'Software Engineering'
            else:
                major_full = major
            
            print(f'Student ID: {student[0]}')
            print(f'Name: {student[1]}, {student[2]}')
            print(f'Starting year: {student[5]}')
            print(f'Major: {major_full}')
            print(f'Email: {student[4]}\n')
            print('Passed courses:\n')

            student_has_passed_courses = False
            sum_credit = 0
            sum_grade = 0
            count = 0
            
            for passed_record in passed:
                if len(passed_record) >= 4:
                    course_id = passed_record[0]
                    student_id_in_passed = passed_record[1]
                    date = passed_record[2]
                    grade = passed_record[3]
                    
                    if student_id_in_passed == ask_student_id:
                        student_has_passed_courses = True
                        
                        for course in courses:
                            if course[0] == course_id:
                                course_name = course[1]
                                credits = course[2]
                                
                                teachers = ""
                                for i in range(3, len(course)):
                                    if course[i]:
                                        if teachers == "":
                                            teachers = course[i]
                                        else:
                                            teachers = teachers + ", " + course[i]
                                
                                print(f"Course ID: {course_id}, Name: {course_name}, Credits: {credits}")
                                print(f"Date: {date}, Teacher(s): {teachers}, Grade: {grade}\n")

                                sum_credit = sum_credit + int(credits)
                                sum_grade = sum_grade + int(grade)
                                count = count + 1
                                break
            
            if not student_has_passed_courses:
                print('No passed records found for this student.')
            else:
                avg_grade = sum_grade/count
                print(f'Total credits: {sum_credit}, average grade: {avg_grade:.1f}')
            break
    
    if not student_found:
        print('Student not found.')


def menu():
    student_file = open('students.txt', 'a')
    course_file = open('courses.txt', 'a')
    passed_file = open('passed.txt', 'a')
    while True:
        print('You may select one of the following:')
        print('1) Add a student \n2) Search student \n3) Search course \n4) Add course completion \n5) Show student records \n0) Exit')
        choice = input('What is your selection?\n')

        if choice == '1':
            add_student(student_file)
        elif choice == '2':
            search_student()
        elif choice == '3':
            search_course(course_file)
        elif choice == '4':
            add_course_completion(passed_file)
        elif choice == '5':
            show_record()
        elif choice == '0':
                break

menu()