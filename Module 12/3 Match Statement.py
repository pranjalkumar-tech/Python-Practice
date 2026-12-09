status = int(input("Enter status: "))

def http_status():
    match status:
        case 200:
            return "OK"
        case 400:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown status"

print(http_status())