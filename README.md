# Employee-Data-Storage
A simple Python application to store and manage employee information in a text file using OOP concepts and file handling.
# 📋 Employee Record Manager (Python)

A beginner-friendly Python project that stores employee details in a text file using Object-Oriented Programming (OOP) and file handling.

## 🚀 Features

* Add multiple employee records
* Store employee details in a text file
* Option to clear previous records before adding new ones
* Validate user input

  * Employee name contains only letters
  * Programming language contains only letters
  * Phone number must contain exactly 10 digits
* Display all saved employee records

## 🛠 Technologies Used

* Python 3
* Object-Oriented Programming (Classes & Objects)
* File Handling
* Loops
* Conditional Statements
* Input Validation

## 📂 Project Structure

```text
.
├── main.py
├── Working_at_Microsoft.txt
└── README.md
```

## ▶️ How to Run

1. Make sure Python 3 is installed.
2. Clone this repository.

```bash
git clone <repository-url>
```

3. Open the project folder.

```bash
cd <repository-folder>
```

4. Run the program.

```bash
python main.py
```

## 📖 Example

```text
Enter the number of employee : 2

Do you want to remove previous content of the file? yes

Enter name : Suyash
Enter Language : Java script
Enter Phone number : 9876543210

Enter name : rajamouli
Enter Language : C++
Enter Phone number : 9123456789

Do you want to fetch the uploaded content of the file? yes
```

Output:

```text
Name : Shabd
Language : Python
Phone number : 9876543210

-----------------------------------

Name : Siddharth
Language : Java
Phone number : 9123456789

-----------------------------------
```

## 🎯 What I Learned

Through this project, I practiced:

* Creating and using classes and objects
* Calling methods using objects
* Reading from and writing to text files
* Using loops for repeated input
* Validating user input with `isdigit()`, `isalpha()`, and `len()`
* Working with strings and conditional statements

## 🔮 Future Improvements

* Add employee search functionality
* Update existing employee records
* Delete employee records
* Store data in JSON or CSV instead of plain text
* Use constructors (`__init__`) to represent each employee as an object
* Build a menu-driven interface
* Create a GUI version using Tkinter
* Build a web version using Flask or Django

## 👨‍💻 Author

**Shabd**

This project is part of my Python learning journey. Feedback and suggestions are always welcome.
