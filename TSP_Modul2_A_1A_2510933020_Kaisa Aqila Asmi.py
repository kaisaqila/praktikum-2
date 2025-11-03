#informasi
NIM = input ("Masukkan NIM anda : ")
Nama = input ("Masukkan Nama anda : ")
Kelompok = input ("Masukkan Kelompok anda : ")
Asisten = input ("Masukkan nama Asisten Pembimbing : ")
print (" ")

#data
ABC=int(input("masukkan nilai ABC:"))
D=int(input("masukkan nilai D:"))
Masukkan__nilai_ABC =int(input ("Nilai total belanja : "))

#total belanja pelanggan
print ("total belanja pelanggan= Rp",Masukkan__nilai_ABC)
print ("kode membership=",D)

if  1<=D <= 4 : 
    membership = "silver"
    diskon=5/100
elif 5<=D<= 7 : 
    membership = "gold"
    diskon=10/100
elif 8<=D<= 9 : 
    membership = "platinum"
    diskon=15/100   
else :
    membership="bukan member"
    diskon=0
print ("membership =", membership) 
besar_diskon = Masukkan__nilai_ABC * diskon
print ("besar diskon = Rp",besar_diskon)
total_setelah_diskon=Masukkan__nilai_ABC-besar_diskon
print ("total belanja setelah diskon = Rp",total_setelah_diskon)
print (" ")

print ("Metode Pembayaran")
print ("1=Tunai")
print ("2=QRIS")
print ("3=Debit")
print (" ")

pilih = int(input ("Pilih Metode Pembayaran :"))

if pilih == 1:
    Metode_Pembayaran = "Tunai"
    total_biaya_akhir = total_setelah_diskon
elif pilih == 2:
    Metode_Pembayaran = "QRIS"
    total_biaya_akhir = total_setelah_diskon + 2500
elif pilih == 3:
    Metode_Pembayaran ="Debit"
    total_biaya_akhir = total_setelah_diskon + 5000
else :
    print ("Metode tidak terdeteksi")

print ("total biaya akhir adalah Rp",total_biaya_akhir)