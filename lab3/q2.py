def process_numbers():
    total=0
    count=0

    try:
        with open("numbers.txt","w") as file:
            file.write("2.4\n")
            file.write("6.8\n")
            file.write("5.9\n")
            file.write("4.7\n")
        with open("numbers.txt","r") as file:
            for line in file:
                try:
                    num=float(line.strip())
                    total+=num
                    count+=1
                except ValueError:
                    continue

            if count>0:
                print("sum:",total)
                print("average:",total/count)
            else:
                print("no valid numbers found.")

    except FileNotFoundError:
        print("numbers.txt file not found")

process_numbers()