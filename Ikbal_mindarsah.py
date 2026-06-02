print("Soal Nomor 1")

jumlah = 0 
ganjil = 0 
genap = 0 

while True:
        angka =input("Masukkan Angka : ")
        if angka == "exit" :
            print("program selesai")
            break
        
        angka = int(angka)
        jumlah += 1 

        if angka > 0 :
             print("Bilangan Positif")
        elif angka < 0 : 
             print("bilangann Negatif")
        else : 
             print("bilangan Nol")

        if angka % 2 == 0 :
             print("Bilangan Genap")
             genap += 1
        else :
             print("Bilangan Ganjil")
             ganjil +=1

        print(f"jumlah bilangan yang sudah diinput :{jumlah}")
        print(f"jumlah bilangan ganjil :{ganjil}")
        print(f"jumlah bilangan genap :{genap}")











