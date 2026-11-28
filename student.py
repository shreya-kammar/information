import sys 
def student_details(n,u,c,ci,m1,m2,m3,m4,m5):
    total = m1+m2+m3+m4+m5 
    per = total/5
    print("Name:",n)
    print("USN:",u)
    print("College:",c)
    print("city:",ci) 
    print("total:",total)
    print("percentage:",per)
    return n , u,c,ci,total,per
if __name__=="__main__":
    name = sys.argv[1]
    USN = sys.argv[2]
    college= sys.argv[3]
    city = sys.argv[4]
    m1 = int(sys.argv[5])
    m2 =  int(sys.argv[5])
    m3 =  int(sys.argv[5]) 
    m4 =  int(sys.argv[5])
    m5 =  int(sys.argv[5])

    student_details(name,USN,college,city,m1,m2,m3,m4,m5)
    print("filename:",sys.argv[0])
    