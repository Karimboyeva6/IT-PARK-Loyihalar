import cmath
signal = [0,1,0,-1,0,1,0,-1]#Signal ma'lumotlarni yaratish
#Signal uzunligini aniqlash
N = len(signal)
print("Bizning signal:",signal)
print("Signal uzunligi",N)
#Eng katta amplituda va uning chastota indexsini saqlash
max_amplituda = 0
best_k= 0
#Barcha chastota indexslarini tekshirish
for k in range(N):
#Har bir chastota uchun yigindini noldan boshlash
    total = 0
#Signal qiymatlarini aylanish
    for n in range(N):
#Fourier formulasining eksponent qismini hisoblash
        term = signal[n]*cmath.exp(-1j*2*cmath.pi*k*n/N)
#Hisoblangan qiymatlarni yigish
        total += term
#Chastota amplitudasini hisoblash 
    amplituda = abs(total)
#DFT natijasini cqarish
    print("DFT natijasi:",total)
    print("Amplituda:",amplituda)
#Eng katta amplitudani  aniqlash
    if amplituda > max_amplituda:
        max_amplituda = amplituda
        best_k = k
print("Eng kuchli chastota:",best_k)
print("Eng katta amplituda:",max_amplituda)



  
    
    
    



