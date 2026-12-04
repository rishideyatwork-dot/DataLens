import pandas as pd
import time
import os

def search_data(data):

    while True:
        print()
        print('-' * 15)
        print("1. Search by ID")
        print("2. Search a range of index")
        print("3. Back to main menu")

        choice_user = input("Enter your choice: ")

        if choice_user == '1':
            try:
                select_coloumn = input("Enter coloumn Name: ")
                id = input("Enter id: ")
                if select_coloumn not in data.columns:
                    print("NOT FOUND/ WRONG NAME")
                    continue
                column = data[select_coloumn]
                if pd.api.types.is_numeric_dtype(column):
                    try:
                        id = pd.to_numeric(id)
                    except (ValueError, TypeError):
                        print("NOT FOUND/ WRONG NAME")
                        continue
                print(data[column == id])
            except (TypeError, KeyError):
                print("NOT FOUND/ WRONG NAME")

        elif choice_user == '2':
            try:
                idex_id = int(input("Enter start range: "))
                idex_id2 = int(input("Enter end range: "))
                print(data.iloc[idex_id:idex_id2])
            except ValueError:
                print("Enter numbers!!!")
        elif choice_user == '3':
            break
        else:
            print("Invalid!")

def filter_data(data):

    while True:
        print("-" * 15)
        print('Search Data')
        print('-' * 15)
        print("1. Show specific coloumn")
        print("2. show id")
        print("3. Show first 10 coloumns ")
        print("4. Back to main menu")
        print("-" * 15)

        choice_user = input("chose (1,2,3,4,5): ")
        print()

        if choice_user == "1":
            try:
                coloumn = input("Enter coloumn Name: ")
                if coloumn not in data.columns:
                    print("not found!")
                    continue
                print(data[coloumn])
            except (KeyError, TypeError):
                print("not found!")
        elif choice_user == "2":
            try:
                print(data["order_id"])
            except KeyError:
                print("Csv does not contain order_id!")
        elif choice_user == "3":
            print(data.iloc[0:11])
        elif choice_user == "4":
            break
        else:
            print("INVALID!")

def clean_data(data):
    while True:
        print()
        print("-" * 15)
        print("   Data Cleaning   ")
        print('-' * 15)
        print("1. Remove rows that do not contain values")
        print("2. Fill in NAN values")
        print("3. Remove duplicates")
        print("4. Standardise Texts")
        print("5. Remove a Coloumn")
        print("6. Remove extra whitespace")
        print("7. View missing value summery")
        print("8. Convert coloumn data types")
        print("9. Reset Index")
        print("10. Back to main menu")
        print()
        user_choice = input("Enter a choice(1,2,3,4,5,6,7,8,9,10): ")

        if user_choice == '1':
            print()
            try:
                coloumn = input("Choose a coloumn: ")
                data = data.dropna(subset=coloumn)

                print("Successfully removed rows!")
            except (KeyError,TypeError):
                print("Coloumn not found!")

        elif user_choice == '2':
            print()
            try:
                choose_replace = input("Enter coloumn : ")
                if choose_replace not in data.columns:
                    print("Coloumn not found!")
                    continue
                replace_value = input("Replace NAN values with: ")

                data = data.fillna({choose_replace: replace_value})
                print(f"Replaced NAN values with {replace_value}")
            except (KeyError, TypeError):
                print("Coloumn not found!")

        elif user_choice == '3':
            print()
            data = data.drop_duplicates()
            print("duplicates has been removed!")
            print('-' * 15)

        elif user_choice == '4':
            print()
            upper_lower = input("Do you want lowercase or uppercase the texts(U/L): ").lower()
            if upper_lower == 'u':
                try:              
                    choose_coloumn = input("Enter a coloumn: ")
                    if choose_coloumn not in data.columns:
                        print("Coloumn not found! ")
                        continue
                    if not pd.api.types.is_string_dtype(data[choose_coloumn]):
                        print("Please select a text coloumn!")
                        continue
                    data[choose_coloumn] = data[choose_coloumn].str.upper()
                    print(f"{choose_coloumn} has been uppercased!")
                except (KeyError, TypeError, AttributeError):
                    print("Coloumn not found! ")
            elif upper_lower == 'l':
                try:              
                    choose_coloumn = input("Enter a coloumn: ")
                    if choose_coloumn not in data.columns:
                        print("Coloumn not found! ")
                        continue
                    if not pd.api.types.is_string_dtype(data[choose_coloumn]):
                        print("Please select a text coloumn!")
                        continue
                    data[choose_coloumn] = data[choose_coloumn].str.lower()
                    print(f"{choose_coloumn} has been lowercased!")
                except (KeyError, TypeError, AttributeError):
                    print("Coloumn not found! ")               

            else:
                print('Invalid')

        elif user_choice == '5':
            print()
            try:
                remove_coloumn_name = input("Choose coloumn you want to remove: ")
                data = data.drop(columns=[remove_coloumn_name])
                print("Coloumn removed!")
                print('-' * 15)
            except (KeyError,TypeError):
                print("Coloumn not found!")

        elif user_choice == '6':
            print()
            try:
                select = input("Enter coloumn name: ")
                data[select] = data[select].str.replace(r'\s+',' ', regex=True).str.strip()
                print("removed whitespace!")
                print('-' * 15)
            except (TypeError, KeyError, AttributeError):
                print("Coloumn not found/Select a string coloumn!")

        elif user_choice == '7':
            print()
            print(data.isnull().sum())

        elif user_choice == '8':
            print()
            convert_column(data)

        elif user_choice == '9':
            print()
            data = data.reset_index(drop=True)
            print("Index reset successfully")


        elif user_choice == '10':
            return data



def convert_column(data):

    coloumn = input("Choose a column: ")

    if coloumn not in data.columns:
        print("Column not found!")
        return data

    print()
    print("1. Integer")
    print("2. Float")
    print("3. String")
    print("4. Datetime")
    print("5. Exit")

    choice = input("Choose a data type: ")

    try:
        if choice == '1':
            data[coloumn] = data[coloumn].astype(int)

        elif choice == '2':
            data[coloumn] = data[coloumn].astype(float)

        elif choice == '3':
            data[coloumn] = data[coloumn].astype(str)

        elif choice == '4':
            data[coloumn] = pd.to_datetime(data[coloumn])

        elif choice == '5':
            pass
            return data

        else:
            print("Invalid choice!")
            return data

        print("Data type converted successfully!")

    except (ValueError, TypeError):
        print("Conversion failed! Check the values in your column.")

    return data

def statistics_data(data):
    while True:
        print()
        print("-" * 15)
        print("Statistical Methods")
        print('-' * 15)
        print()
        print("1. Descriptive statistics")
        print("2. central tendancy")
        print("3. Dispersion")
        print("4. Grouped Statistics ")
        print("5. Correlation analysis")
        print("6. Back to main menu")
        print()
        choice = input("Enter your choice: ")

        if choice == '1':
            print()
            print(data.columns.tolist())
            print()
            column_name = input("Enter coloumn name: ")
            if column_name not in data.columns:
                print("Column not found!")
            else:
                print(data[column_name].describe())

        elif choice == '2':
            print()
            print(data.columns.tolist())
            print()
            column_title = input("Enter the column you want to analyse: ")

            if column_title not in data.columns:
                print("Not found")
            else:
                print("column found")
                print()
                print(f"Mean :{data[column_title].mean()}")
                print(f" Median: {data[column_title].median()}")
                print(f"Mode: {data[column_title].mode()}")

        elif choice == '3':
        

            print("\nAvailable columns:")
            print(data.columns.tolist())
            print()

            column_name = input("Select a numerical column: ")

            if column_name not in data.columns:
                print("Column not found!")
                return

            if not pd.api.types.is_numeric_dtype(data[column_name]):
                print("Please select a numerical column!")
                return

            print("\n--- Dispersion Analysis ---")

            data_range = data[column_name].max() - data[column_name].min()
            variance = data[column_name].var()
            std = data[column_name].std()

            print(f"Range: {data_range}")
            print(f"Variance: {variance}")
            print(f"Standard Deviation: {std}")


        elif choice == "4":
            

            print("\nAvailable columns:")
            print(data.columns.tolist())
            print()

            group_column = input("Enter the column to group by: ")

            if group_column not in data.columns:
                print("Column not found!")
                return

            numerical_column = input("Enter the numerical column to analyse: ")

            if numerical_column not in data.columns:
                print("Column not found!")
                return

            if not pd.api.types.is_numeric_dtype(data[numerical_column]):
                print("Please select a numerical column!")
                return

            result = data.groupby(group_column)[numerical_column].agg(["mean", "median", "std", "count"])

            print()
            print("--- Grouped Analysis ---")
            print(result)


        elif choice == "5":
        

            numerical_data = data.select_dtypes(include="number")

            if numerical_data.shape[1] < 2:
                print("You need at least two numerical columns!")
                return
            print()
            print("Available numerical columns:")
            print(numerical_data.columns.tolist())
            print()
            print("--- Correlation Matrix ---")
            print()
            result = numerical_data.corr()

            print(result)
            print()
            print("correlation < 0 = Weak correlation")
            print("correlation > 0.20 = moderate correlation")
            print("Correlation > 0.70 = strong correlation")


        elif choice == '6':
            break

        else:
            print("Invalid")


def save_file(data, original_file_path):
    print()
    print("-" * 15)
    print("   Export data   ")
    print('-' * 15)
    print()
    print("1. Save in original directory")
    print("2. Choose custom directory/path ")
    print("3. Back to main menu")
    print('-' * 15)
    choice = input("Enter your choice(1,2,3): ")

    if choice == '1':
        if not original_file_path:
            print("Original file path is unavailable!")
            return
        folder = os.path.dirname(os.path.abspath(original_file_path))
    elif choice == '2':
        print()
        folder = input("Enter folder destination: ").strip()

        if not os.path.isdir(folder):
            print("Invalid directory")
            return

    elif choice == '3':
        return
    else:
        print("Invalid choice!")
        return

    
    print()
    while True:
        print('-' * 15)
        print("1. save as csv")
        print("2. save as excel")

        format_ = input("Enter format: ")
    
        if format_ == '1':
            ext = '.csv'
            break
        elif format_ == '2':
            ext = '.xlsx'
            break 
        else:
            print("Invalid format")
            print()
            
    print()
    file_name = input("Enter filename: ").strip()

    if not file_name.lower().endswith(ext):
        file_name += ext

    file_path = os.path.join(folder, file_name)

    if os.path.exists(file_path):
        print()
        overwrite = input("Do you want to overwrite(y/n): ").lower()

        if overwrite != 'y':
            print("Cancelled!")
            return

    try:
        if format_ == '1':
            time.sleep(5)
            print()
            print("Downloading.....")
            data.to_csv(file_path, index=False)
            print("File successfully created")
        elif format_ == '2':
            time.sleep(5)
            print()
            print("Downloading....")
            data.to_excel(file_path, index=False)
            print("excel file successfully created")
    except PermissionError:
        print("Permission denied!")
    except ImportError:
        print("Missing dependancy!")
    except OSError as e:
        print(f"File error: {e}")

