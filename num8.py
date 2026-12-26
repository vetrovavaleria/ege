##a = 'АЕКНТЦ'
##k = 0
##for i in a:
##    for i2 in a:
##        for i3 in a:
##            for i4 in a:
##                for i5 in a:
##                    s = i + i2 + i3 + i4 + i5
##                    k += 1
##                    if k % 2 == 0 and s[0] not in 'АЕК' and s.count('Т') >= 1:
##                        print(k,s)
##                        exit()


##a = '0123456789ABCDEFGHIJKL'
##for x in a:
##    num = int(f"27{x}98876",22) + int(f"26{x}51",22) + int(f"711{x}5", 22)
##    if num % 21 == 0:
##        print(num//21)

##a = 3*3125**8 + 2*625**7 - 4*625**6 + 3*125**5 - 2*25**4 - 2025
##c = 0
##while a != 0:
##    if ( a % 25) == 0:
##        c += 1
##    a //= 25
##print(c)
s = str()
c = 0
for x in range(0,2030):
    num = 7**170 + 7**100 - x
    while num != 0:
        s = s + str(num % 7)
        num //= 7
    if s.count('0') == 71:
        print(x)
    s=''
##        if s.count == 0:
##            c += 1
        
    
    
    
    
    
 

