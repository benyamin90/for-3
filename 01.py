#number_list = []
#for i in range (1,5000,1):
#    if i % 2 == 0:
#        number_list.append(i)
#
#else:
#    print(number_list)


car_list = []
while True:
    print("slect option\n"
          "1)add car\n"
          "2)show car\n"
            "3)remove car\n"
            "4)quit")
    option = input("enter your option: ")


    if option == "1":
        name = input("enter car name: ")
        car_list.append(name)

    if option == "2":
        print(car_list)

    if option == "3":
        remove_car = input("enter car name you want to remove: ")
        if remove_car in car_list:
            car_list.remove(remove_car)
        print("car removed!")
    if option == "4":
     print("bye")
     break
