
nama_mahasiswa = input("masukan nama kamu:")
hari_lahir = input("masukan tanggal lahir kamu:")


if nama_mahasiswa:
    print("halo nama saya ",(nama_mahasiswa))
if hari_lahir:
    print("saya lahir pada hari ",(hari_lahir))
    


import datetime as dt
import locale


locale.setlocale(locale.LC_TIME, 'id_ID.UTF-8')

lahir = dt.datetime.today()


hari_lahir = dt.datetime.strptime (hari_lahir, "%A %d %B %Y")

tahun = "%Y"
bulan = "%B"
hari = "%d"

umur = lahir - hari_lahir
tahun = umur.days // 365
bulan = (umur.days % 365)// 30
hari = (umur.days % 365) % 30

print(f"artinya umur saya adalah, {tahun} tahun,{bulan} bulan, {hari} hari")
 
 
print("hari ini saya akan menghitung rumus pytagoras")

import math 

a = int(input("masukan sisi a: "))
b = int(input("masukan sisi b: "))
c = math.sqrt(a**2)+(b**2)


print("pada sebuah sisi segitiga dengan sisi siku siku",(a),"&",(b))

print("maka panjang sisi miringnya adalah",c)


 