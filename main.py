def shut_down(s):
    if s == "yes":
        print("Shutting down")
    elif s == "no":
        print("Shutdown cancelled")
    else:
        print("Sorry, I don't understand")


ans = input("Enter yes or no: ")

shut_down(ans)