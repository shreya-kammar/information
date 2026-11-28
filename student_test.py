from student import student_details
def test_student_details():
    student_details("shreya","01FE25BCA026","KLETECH","Hubli",50,60,70,80,90,99)==("shreya","01FE25BCA026","KLETECH","Hubli",50,60,70,80,90,99)
def test_student_details_null():
    student_details("null","null","null","null",0,0,0,0,0)==("null","null","null","null",0,0,0,0,0)