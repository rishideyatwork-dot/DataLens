import pandas as pd
from functions import search_data, filter_data, clean_data, statistics_data, save_file
import time


def main():
    df = None
    original_file_path = None

    while True:
        time.sleep(2)
        print()
        print("-" * 15)
        print("menu")
        print("-" * 15)
        print("1. Import data")
        print("2. Show data")
        print("3. Filter data ")
        print("4. Search data ")
        print("5. Clean data")
        print("6. Perform statistical analysis")
        print("7. Data info ")
        print("8. Download the new csv file")
        print("9. Exit")
        print("-" * 15)        

        user_input = input("Enter a choice: ")

        if user_input == '1':
            try:
                file_name = input("Eneter file name: ")
                df = pd.read_csv(file_name)
                original_file_path = file_name
                print(f"{file_name} successfully retrieved!")

            except (FileNotFoundError, pd.errors.EmptyDataError, pd.errors.ParserError, PermissionError):
                print("Invalid name/file or unable to read CSV!")
            except (OSError, UnicodeDecodeError) as error:
                print(f"Unable to read CSV: {error}")

        elif user_input == "2":
            if df is not None:
                choice = input("Show full data(y/n): ").lower()
                if choice == 'y':
                    print(df.to_string())
                elif choice == 'n':
                    print(df)
                else:
                    print("Invalid!")
            else:
                print("import file first!")

        elif user_input == '3':
            if df is not None:
                filter_data(df)
            else:
                print("import data first!")

        elif user_input == '4':
            if df is not None:
                search_data(df)
            else:
                print("import data first!")  

        elif user_input == '5':
            if df is not None:
                df = clean_data(df)
            else:
                print("import data first!")            

        elif user_input == '6':
            if df is not None:
                statistics_data(df)
            else:
                print("import data first!")

        elif user_input == '7':
            if df is not None:
                df.info()
            else:
                print("import data first! ")


        elif user_input == '8':
            if df is not None:
                save_file(df, original_file_path)
            else:
                print("Import file first!")

        elif user_input == '9':
            print("Thank you for using DataLens")
            break

        else:
            print("Invalid")

if __name__ == '__main__':
    main()