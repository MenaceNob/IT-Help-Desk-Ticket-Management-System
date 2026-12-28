# IT Help Desk Ticket and Asset Management System

## Project Overview

The IT Help Desk Ticket and Asset Management System is a Python-based application designed to help IT support teams manage support requests and keep track of organisational equipment.

The application uses an SQLite database to store ticket and asset information, allowing records to remain available between program sessions.

## Features

### Support Ticket Management
- Create new support tickets.
- View all registered support tickets.
- Search for tickets using their unique ID.
- Update ticket statuses.
- Close support tickets.
- Assign ticket priorities (Low, Medium, High).

### IT Asset Management
- Register new IT assets.
- View all registered assets.
- Search for assets using their unique ID.
- Update asset statuses.
- Prevent duplicate asset serial numbers.

### Help Desk Reports
- View the total number of support tickets.
- View open, in-progress and closed tickets.
- View the total number of registered assets.
- View available, in-use and maintenance assets.

## Technologies Used

- Python
- SQLite
- SQL
- Git
- GitHub

## Requirements

- Python 3 installed on your computer.
- No external Python packages are required.

## Installation and Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/MenaceNob/IT-Help-Desk-Ticket-Management-System.git
   ```

2. Open the project folder:

   ```bash
   cd IT-Help-Desk-Ticket-Management-System
   ```

3. Run the application:

   ```bash
   py main.py
   ```

The application automatically creates the SQLite database and required tables when it starts.

## Database Structure

The application uses two SQLite tables:

### Tickets Table
Stores:
- Ticket ID
- User name
- Issue description
- Priority
- Status

### Assets Table
Stores:
- Asset ID
- Asset name
- Asset type
- Serial number
- Status

## What I Learned

Through this project, I practised:

- Building menu-driven Python applications.
- Designing and managing relational database tables.
- Performing SQL operations such as INSERT, SELECT, UPDATE and COUNT.
- Using parameterised SQL queries.
- Handling invalid input and duplicate records.
- Connecting Python applications to SQLite databases.
- Using Git and GitHub for version control and project management.

## Future Improvements

- Add a graphical user interface.
- Link support tickets to registered IT assets.
- Add user authentication and role-based access.
- Generate downloadable reports.

## Author

GitHub: [MenaceNob](https://github.com/MenaceNob)