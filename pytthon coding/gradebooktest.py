student_grades={                                                                                                                                      "Alice":69,
    "Bob":95, 
    "Siddharth":98, 
    "Keshava":88,
    "Carl":78                           
}
total_score=0 
for score in student_grades.values():
    total_score= total_score + score
avg=total_score/len(student_grades)
print("The average for the class is:",avg)
highest_score=max(student_grades,key=student_grades.get)
print(f"Top student is:",highest_score,"with a score of",student_grades[highest_score])
lowest_score=min(student_grades,key=student_grades.get)
print(f"Worst student is:",lowest_score,"with a score of",student_grades[lowest_score])

