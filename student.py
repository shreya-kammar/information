import sys 
def student_details(n,u,c,ci):
    print("Name:",n)
    print("USN:",u)
    print("College:",c)
    print("city:",ci)
    return n , u,c,ci
if __name__=="__main__":
    name = sys.argv[1]
    USN = sys.argv[2]
    college= sys.argv[3]
    city = sys.argv[4]
    student_details(name,USN,college,city)
    print("filename:",sys.argv[0])
