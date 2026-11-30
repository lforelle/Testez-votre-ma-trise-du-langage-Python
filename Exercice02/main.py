students = {
    'Alice': {
         'Mathematiques': 90,
         'Francais': 80,
         'Histoire': 95
    },
    'Bob': {
         'Mathematiques': 75,
         'Francais': 85,
         'Histoire': 70
    },
    'Charlie': {
         'Mathematiques': 88,
         'Francais': 92,
         'Histoire': 78
    }
}

student_name = input("Entrez le nom de l’étudiant : ").strip()

while student_name != "":
    student_found = False

    for student in students:
        number_of_notes = len(students[student])
        notes_student = []

        if student.lower() == student_name.lower():
            student_found = True
            print(f"\nNotes de {student} :")
            for subject in students[student]:
                note = students[student][subject]
                notes_student.append(note)
                print(f"{subject} : {note}")
            print(f"Moyenne de {student_name} :"
                  f"{(sum(notes_student))/number_of_notes}")

    if student_found is False:
        print(f"\nL'étudiant {student_name} n'existe pas dans la liste.")

    student_name = input("\nEntrez le nom de l’étudiant "
                         "(<Enter pour sortir>): ").strip().lower()
