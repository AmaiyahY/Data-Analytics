department_code = 10

match department_code:
    case 1:
       print("Marketing")
    case 5:
       print("Human resources") #<--- Forgot to add "", they have been added
    case 10:
       print("Accounting")
    case 12:
        print("Legal")
    case 18:
        print("IT")
    case 20:
        print("Customer relations")

