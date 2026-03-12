#User Interface for English-Metric by Carrar Almoaiber

# MainConverter.py
from UserInput import UserInput as UI
from Converter import Converter

def main():
    print("Welcome to the English-Metric Converter!")

    doK = False
    ans = input("On Temp conversions do you want degrees Kelvin? (Y/N): ")
    if len(ans) > 0 and ans[0].upper() == "Y":
        doK = True

    menu = "Conversion? (1=Mi-to-Km, 2=Oz-to-Gr, 3=F-to-C, 4=C-to-F, 5=M-to-Ft, 6=Li-to-Gal, 0=quit): "
    choice = UI.getValue(menu, "i", 0, 6)

    while choice != 0:
        try:
            # 1. Miles → Kilometers
            if choice == 1:
                mi = input("Enter your miles: ")
                km = Converter.MitoKm(mi)
                print(f"{mi} miles = {km} kilometers")

            # 2. Ounces → Grams
            elif choice == 2:
                oz = input("Enter ounces: ")
                gr = Converter.OtoGr(oz)
                print(f"{oz} ounces = {gr} grams")

            # 3. Fahrenheit → Celsius (+ optional Kelvin)
            elif choice == 3:
                f = input("Enter Fahrenheit temperature: ")
                c = Converter.FtoC(f)
                print(f"{f}°F = {c}°C")
                if doK:
                    k = Converter.degreesK(c)
                    print(f"   which is also {k} K")

            # 4. Celsius → Fahrenheit (+ optional Kelvin)
            elif choice == 4:
                c = input("Enter Celsius temperature: ")
                f = Converter.CtoF(c)
                print(f"{c}°C = {f}°F")
                if doK:
                    k = Converter.degreesK(c)
                    print(f"   which is also {k} K")

            # 5. Meters → Feet
            elif choice == 5:
                m = input("Enter meters: ")
                ft = Converter.MtoFt(m)
                print(f"{m} meters = {ft} feet")

            # 6. Liters → Gallons
            elif choice == 6:
                li = input("Enter liters: ")
                gal = Converter.LitoGal(li)
                print(f"{li} liters = {gal} gallons")

            else:
                print("Menu option not yet implemented.")

        except ValueError as e:
            print("Data error: " + str(e))
        except Exception as e:
            print("General error: " + str(e))

        # ask again
        choice = UI.getValue(menu, "i", 0, 6)

    print("Thanks for using the English-Metric Converter!")

if __name__ == "__main__":
    main()
