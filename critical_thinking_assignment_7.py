room_num = {'CSC101': 3004,
            'CSC102': 4501,
            'CSC103': 6755,
            'NET110': 1244,
            'COM241': 1411}

instructor = {'CSC101': 'Haynes',
            'CSC102': 'Alvarado',
            'CSC103': 'Rich',
            'NET110': 'Burke',
            'COM241': 'Lee'}
meeting_time = {'CSC101': '8:00 a.m.',
            'CSC102': '9:00 a.m.',
            'CSC103': '10:00 a.m.',
            'NET110': '11:00 a.m.',
            'COM241': '1:00 p.m.'}


course = input("Enter a course number: ")

if course in room_num:
    print("Room number:", room_num[course])
    print("Instructor:", instructor[course])
    print("Meeting time:", meeting_time[course])
else:
    print("Course not found.")


