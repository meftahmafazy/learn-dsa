# Program Print angka genap

number = 2 #definisikan variabel angka

def print_number_version_one(number): #membuat method function 
    
    while number <= 100: #menetapkan batas perulangan
        if number% 2==0: #membuat kondisi jika angka dibagi habis dgn 2 maka dia adalah genap
          print(number)
        number+=1

def print_number_version_two(number):
    while number <=100:
        print(number)
        number+=2

print_number_version_two(number)