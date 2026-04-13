shoppingList = ['Milk', 'Cheese', 'Butter'] ##Membuat list (daftar) bernama shoppingList yang berisi 3 item:
for i in range(len(shoppingList)):          ##Perulangan berdasarkan jumlah data di shoppingList
    shoppingList[i] = shoppingList[i]+"+"   ##Mengambil item ke-i, lalu menambahkan "+" di belakangnya
    print(shoppingList[i])                  ##Menampilkan item yang sudah diubah
empty = []                                  ##Membuat list kosong
for i in empty:                             ##Perulangan untuk isi empty
    print("I am empty")                     ##kan mencetak tulisan ini jika ada isi di list
    myList = [1,2,3,4,5,6,7]                ##Membuat list angka dan mencetaknya
print(myList)                 
myList.insert(4,15)                         ##Menambahkan angka 15 di index ke-4
print(myList)
myList.append(55)                           ##Menambahkan 55 di akhir list
print(myList)                               
newList = [11,12,13,14]                     ##Menambahkan semua isi newList ke myList
myList.extend(newList)
print(myList)                             
myList =  [10,20,30,40,50,60,70,80,90]      ##Membuat list berisi angka 10 sampai 90

def searchinList(list, value):              ##Membuat fungsi untuk mencari nilai dalam list
    for i in list:                          ##mengecek satu per satu isi list
        if i == value:                      ##jika ditemukan
            return list.index(value)        ##kembalikan posisi (index)
    return 'The value does not exist in the list'   ##Mengembalikan pesan jika nilai tidak ada

print(myList)                               ##Menampilkan isi list
print(searchinList(myList, 60))             ##Mencari angka 60 dalam list
total = 0                                   ##nisialisasi dan loop terus-menerus
count = 0
while (True):
    inp = input('Enter a number: ')         ##Input dari user
    if inp == 'done': break                 ##Berhenti jika ketik done
    value = float(inp)                      ##Ubah input jadi angka
    total = total + value                   ##Menjumlahkan nilai & menghitung jumlah data
    count = count + 1 
    average = total / count                 ##Hitung rata-rata
					
print('Average:', average)                  ##Tampilkan hasil
numlist = list()                        ##Membuat list kosong
while (True):                               ##Loop input
    inp = input('Enter a number: ')         ##Input & berhenti jika “done”
    if inp == 'done': break
    value = float(inp)                      ##Ubah ke angka lalu simpan ke list
    numlist.append(value)
					
average = sum(numlist) / len(numlist) 
print('Average:', average)