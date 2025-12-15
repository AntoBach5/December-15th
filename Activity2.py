amount = int(input("Enter a note amount: "))
note1 = amount//100
note2 = (amount%100)//50
note3 = ((amount%100)%50)//20
print("Notes of 100 rupees ",note1)
print("Notes of 50 rupees ",note2)
print("Notes of 20 rupees ",note3)