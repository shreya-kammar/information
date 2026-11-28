from student import student_details
def test_student_details():
    student_details("shreya","01FE25BCA026","KLETECH","Hubli")==("shreya","01FE25BCA026","KLETECH","Hubli")
def test_student_details_null():
    student_details("null","null","null","null",)==("null","null","null","null",)