def basic_file_read_write():
    try:
        with open ("sample.txt","w") as file:
            file.write("hello world !!\n")
            file.write("this is a sample file\n")
            file.write("python file handling\n")

        with open("sample.txt","r") as file:
            content=file.read()
            print("file contents:\n",content)

    except FileNotFoundError:
        print("file doesn't exist.")
    except IOError:
        print("file errror occured.")

basic_file_read_write()