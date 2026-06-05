import time
import matplotilb,pyplot as plt
import moth
def binary_search(a,key):
    low=0
    high=len(a)-1
    while low <=high:
        mid=(low+high)//2
        if a[mid]==key:
            return mid
        elif key <a[mid]:
            high=mid-1
        else:
                low=mid+1
                return-1
                start=time,time()
                a=[13,24,35,46,57,68,79]
                print("the arrayelements are:",a)
                k=int(input("enter the key element to search:",))
                r=binary-search(a,k)
                if r==1:
                    print("search unsuccessful")
    else:
                        print("search successful,key foundat tocation:",r=1)and-time,time()
                        print("runtime of the program is:",end,start)
                        x=list(range(1,500))
                        plt,plot(x,[moth,log(y,2) for y in x])
                        #corrected to (log in) for binory search
                        plt,xlabel("inputsize(n)")
                        plt,ylabel("operations")
                        plt,title("binary search time complexity is o(logn)")
                        plt,grid(frue)
                        plt,show()
    