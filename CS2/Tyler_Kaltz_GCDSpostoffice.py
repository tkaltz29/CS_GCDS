#******************************************************
#*  Name: Tyler Kaltz                                 *
#*  Date: 12/18/2026                                  *
#*  Assignment: Post Office                           *
#*  Description: finds the cost to mail something     *
#*  based on its size and the zip codes               *
#******************************************************




def getZone(zipcode):
# Description: finds which postal zone a zip code is in
# Parameters: zipcode - the zip code as a string
# Returns: the zone number 1-6, or -1 if the zip code is not valid
    zip_number = int(zipcode)
    if zip_number >= 1 and zip_number <= 6999:
        return 1
    elif zip_number >= 7000 and zip_number <= 19999:
        return 2
    elif zip_number >= 20000 and zip_number <= 35999:
        return 3
    elif zip_number >= 36000 and zip_number <= 62999:
        return 4
    elif zip_number >= 63000 and zip_number <= 84999:
        return 5
    elif zip_number >= 85000 and zip_number <= 99999:
        return 6
    else:
        return -1



def getMailClass(length, height, thickness):
# Description: figures out the postage class of a piece of mail based on its size
# Parameters: length, height, thickness - the size of the mail in inches
# Returns: the mail class as a string, or "UNMAILABLE" if it doesn't fit any class
    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and thickness >= .007 and thickness <= .016:
        return "POST CARD"
    elif length >= 4.25 and length <= 6 and height >= 6 and height <= 11.5 and thickness >= .007 and thickness <= .015:
        return "LARGE POST CARD"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and thickness >= .016 and thickness <= .25:
        return "ENVELOPE"
    elif length >= 6.125 and length <= 24 and height >= 11 and height <= 18 and thickness >= .25 and thickness <= .5:
        return "LARGE ENVELOPE"

    girth = length + 2 * (height + thickness)

    if length > 24 or height > 18 or thickness > .5:
        if girth <= 84:
            return "PACKAGE"
        elif girth <= 130:
            return "LARGE PACKAGE"

    return "UNMAILABLE"


def getCost(mail_class, zones):
# Description: calculates how much it costs to mail something
# Parameters: mail_class - the class of the mail, zones - how many zones it travels through
# Returns: the cost of mailing it in dollars
    if mail_class == "POST CARD":
        return .20 + .03 * zones
    elif mail_class == "LARGE POST CARD":
        return .37 + .03 * zones
    elif mail_class == "ENVELOPE":
        return .37 + .04 * zones
    elif mail_class == "LARGE ENVELOPE":
        return .60 + .05 * zones
    elif mail_class == "PACKAGE":
        return 2.95 + .25 * zones
    elif mail_class == "LARGE PACKAGE":
        return 3.95 + .35 * zones


def main():
# Description: reads in 5 lines of mail data and prints the cost for each one
# Parameters: none
# Returns: nothing
    for i in range(5):
        data = input("Enter data: ")
        data = data.split(",")
        length = float(data [0])
        height = float(data [1])
        thickness = float(data [2])
        starting_zipcode = data [3]
        ending_zipcode = data [4]

        start_zone = getZone(starting_zipcode)
        end_zone = getZone(ending_zipcode)
        zones = abs(end_zone - start_zone)

        mail_class = getMailClass(length, height, thickness)

        if mail_class == "UNMAILABLE" or start_zone == -1 or end_zone == -1:
            print("UNMAILABLE")
        else:
            cost = getCost(mail_class, zones)
            print(f"{cost:.2f}")
main()
