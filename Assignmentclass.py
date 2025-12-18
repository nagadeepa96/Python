class Multiplefunction:
    def subfields():
        print("Subfields in AI are:")
        print("\nMachine Learning\nNeural Networks\nVision\nRobotics\nSpeech Processing \nNatural Language Processing")
    
    def oddeven():
        x=int(input("Enter the number"))
        if(x%2==0):
            print(f"{x} is Even number")
        else:
            print(f"{x} is Odd number")
            
    def percentage():
        s1=int(input("Subject1="))
        s2=int(input("Subject2="))
        s3=int(input("Subject3="))
        s4=int(input("Subject4="))
        s5=int(input("Subject5="))
        tot=s1+s2+s3+s4+s5
        print("total=",tot)
        perc=tot/500*100
        print("percentage=",perc)
 
    def eligibility():
        gender=input("Enter your Gender")
        age=int(input("Enter your age"))
        if gender=='male' and age>=21:
            print("You're Eligible")
        elif gender=='female' and age>=18:
            print("You're Eligible")
        else:
            print("Not Eligible")
    
    def triangle():
        h=int(input("Height:"))
        b=int(input("Base:"))
        aot=(h*b)/2
        print("Area formula:(Height*Base)/2")
        print(f"Area of Triangle:{aot}")
        S1=int(input("Side1:"))
        S2=int(input("Side2:"))
        S3=int(input("Side3:"))
        p=S1+S2+S3
        print("Perimeter formula: Side1+Side2+Side3")
        print("Perimeter of Triangle:",p) 





            