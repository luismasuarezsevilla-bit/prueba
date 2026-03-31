def request_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Error: You must enter a valid number")
            
            
def option_error():
    print("Invalid option, please choose an option from 1 to 6 (if you wish to exit)")
    

