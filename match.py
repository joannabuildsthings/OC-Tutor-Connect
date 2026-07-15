import csv

def load_tutors(filename):
    tutors = []
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            tutors.append(row)
    return tutors

def load_students(filename):
    students = []
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append(row)
    return students

def score_match(tutor, student):
    score = 0
    
    # Subject overlap
    tutor_subjects = set(tutor['subjects'].split(','))
    student_subjects = set(student['subjects'].split(','))
    if tutor_subjects & student_subjects:  # intersection
        score += 3
    
    # Schedule overlap
    tutor_avail = set(tutor['availability'].split(','))
    student_avail = set(student['availability'].split(','))
    overlap = len(tutor_avail & student_avail)
    score += overlap
    
    # Language match
    if tutor['language'] == student['language']:
        score += 2
    elif 'Both' in tutor['language']:
        score += 1
    
    return score

def find_matches(students, tutors):
    results = []
    for student in students:
        scored = []
        for tutor in tutors:
            s = score_match(tutor, student)
            if s > 0:
                scored.append((s, tutor))
        scored.sort(reverse=True)
        top3 = [t for _, t in scored[:3]]
        results.append({'student': student, 'matches': top3})
    return results

tutors = load_tutors('tutors.csv')
students = load_students('students.csv')
matches = find_matches(students, tutors)

for m in matches:
    print(f"\nStudent: {m['student']['name']}")
    for i, t in enumerate(m['matches']):
        print(f"  Match {i+1}: {t['name']} ({t['school']})")
