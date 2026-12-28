
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        cannoteat = 0
        while students and cannoteat<len(students):
            if sandwiches[0]==students[0]:
                sandwiches.pop(0)
                students.pop(0)
                cannoteat=0
            else:
                students.append(students.pop(0))
                cannoteat+=1
        return cannoteat









        
        