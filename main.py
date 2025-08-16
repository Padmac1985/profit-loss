
#Write to check if a person is buying oranges at 100 rs 
# and later selling it 1at 120 rs. Find that 
# he has profit or loss?

buying_price = float(input(" At what price are you buying? ")
                    )

selling_price = float(input(" At what price are you selling? ")
                      )

if buying_price < selling_price:
    print("It is a loss ")

else:
    print("It is a profit ")
