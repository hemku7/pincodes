from pincodes import find_pincode


if __name__ == "__main__":

    location = input("Enter location to search:  ")

    result = find_pincode(location)

    print(result)