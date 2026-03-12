import webbrowser

def open_bmi_calculator():
    print("\nOpening BMI Calculator Repo...")
    print("Repo URL: https://github.com/bidhyabhattarai/BMI_calculator")
    webbrowser.open("https://github.com/bidhyabhattarai/BMI_calculator")

def open_taxation_system():
    print("\nOpening Taxation System Repo...")
    print("Repo URL: https://github.com/Anujakhatri/Taxation-system-nepal")
    webbrowser.open("https://github.com/Anujakhatri/Taxation-system-nepal")

def open_currency_converter():
    print("\nOpening Currency Converter Repo...")
    print("Repo URL: https://github.com/sneharitas/currency_converter")
    webbrowser.open("https://github.com/sneharitas/currency_converter")

def open_remittance_calculator():
    print("\nOpening Remittance Calculator Repo...")
    print("Repo URL: https://github.com/binisha77/nepal_remittance_calculator")
    webbrowser.open("https://github.com/binisha77/nepal_remittance_calculator")

def open_lagani_kosh():
    print("\nOpening Lagani Kosh Repo...")
    print("Repo URL: https://github.com/kopiladevkota/nepal_lagani_kosh")
    webbrowser.open("https://github.com/kopiladevkota/nepal_lagani_kosh")

def menu():
    while True:
        print("\n=== Nepal Utility System ===")
        print("1. BMI Calculator")
        print("2. Taxation System")
        print("3. Currency Converter")
        print("4. Remittance Calculator")
        print("5. Lagani Kosh")
        print("6. Exit / Invalid Show")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            open_bmi_calculator()
        elif choice == '2':
            open_taxation_system()
        elif choice == '3':
            open_currency_converter()
        elif choice == '4':
            open_remittance_calculator()
        elif choice == '5':
            open_lagani_kosh()
        elif choice == '6':
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice. Please select from 1 to 6.")

if __name__ == "__main__":
    menu()