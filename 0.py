def comb(n,k):
     if k==0 or n==k:
         return 1
     elif 0<k<n:
         return comb(n-1,k)+comb(n-1,k-1)
     else:
         return 0
print(comb(6,3))