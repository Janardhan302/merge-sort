def mergeArrays(a,b):
        # code here
        n1=len(a)
        n2=len(b)
        l=0
        r=0
        out=[]
        while l<n1 and r<n2:
            if a[l]<=b[r]:
                out.append(a[l])
                l+=1
            else:
                out.append(b[r])
                r+=1
        while l<n1:
            out.append(a[l])
            l+=1
        while r<n2:  
            out.append(b[r])
            r+=1
        return out      
a=[1,4,5,3,6]
b=[1,4,3,5,7,8]
print(mergeArrays(a,b))

        