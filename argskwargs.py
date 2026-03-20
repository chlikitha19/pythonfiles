def address_display(*args,**kwargs):
    for x in args:
        print(x ,end=" ")
    print()
    for keys,values in kwargs.items():
        print(f"{keys}:{values}")
address_display("dr","ram","rohan","rao",
                country="india",
                capital = "delhi",
                village = "bonthapally",
                pincode = "37875938")