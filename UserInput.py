#User Input program to obtain from the user within a specified ranf
#Coded by Carrar Almoaiber

class UserInput:
    @staticmethod
    def getInt(prompt, floor, ceiling=None):
        # prompt is displayed to the user
        # floor is the minimum value allowed
        # ceiling is the max value allowed
        goodval = False
        while not goodval:
            v = None
            try:
                v = int(input(prompt))  # obtain value from user and convert to Integer
                if v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    goodval = True
            except ValueError as ex:
                print("Illegal input - not an integer. " + str(ex))
        return v

    @staticmethod
    def getFloat(prompt, floor, ceiling=None):
        v = None
        goodval = False
        while not goodval:
            try:
                v = float(input(prompt))  # FIXED: use float here
                if v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    goodval = True
            except ValueError as ex:
                print("Illegal input - not a float. " + str(ex))
        return v

    # Extra Credit: combine getInt and getFloat into one method
    @staticmethod
    def getValue(prompt, atype="f", floor=None, ceiling=None):
        v = None
        goodval = False
        while not goodval:
            try:
                if atype == "i":
                    v = int(input(prompt))
                elif atype == "f":
                    v = float(input(prompt))  # FIXED: was int before
                else:
                    v = input(prompt)  # default to string if needed

                if floor is not None and v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    goodval = True
            except ValueError as ex:
                if atype == "i":
                    print("Illegal input - not an integer. " + str(ex))
                elif atype == "f":
                    print("Illegal input - not a float. " + str(ex))
                else:
                    print("Illegal input. " + str(ex))
        return v