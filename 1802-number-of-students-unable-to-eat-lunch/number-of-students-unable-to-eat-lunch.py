
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        cannotEat = 0

        while students and cannotEat<len(students):
            if students[0]==sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                cannotEat = 0
            else:
                students.append(students.pop(0))
                cannotEat+=1
        return cannotEat
                










        
        