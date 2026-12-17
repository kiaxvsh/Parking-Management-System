\# Parking Management System



\## 1. Project Overview



The Parking Management System is a desktop application developed in Python. It helps parking administrators manage vehicle entries, exits, parking spaces, payments, and parking history.



The application uses Tkinter for its graphical user interface and SQLite for data storage.



\## 2. Main Features



\- Register vehicle entry.

\- Automatically assign an available parking space.

\- Support Cars, Motorcycles, and Trucks.

\- Calculate parking fees based on parking duration and vehicle type.

\- Apply discounts.

\- Confirm payments.

\- Display currently parked vehicles.

\- View parking history.

\- Display parking statistics and unpaid amounts.

\- Export records to JSON, XML, and binary files.

\- Save application logs.

\- Support English and Russian language selection.



\## 3. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Tkinter | Graphical user interface |

| SQLite | Database management |

| JSON | Data serialization |

| XML | Data serialization |

| Pickle | Binary serialization |

| Regular Expressions | Input validation |

| Logging | Application activity records |

| unittest | Unit testing |

| Git | Version control |



\## 4. Project Architecture



The project follows a modular architecture:



\- `models/` — Vehicle, Ticket, and Parking classes.

\- `database/` — SQLite database operations.

\- `services/` — Main parking business logic.

\- `gui/` — Graphical user interface.

\- `utils/` — Validation, logging, serialization, and localization.

\- `tests/` — Unit tests.

\- `resources/` — Configuration files.

\- `logs/` — Application log files.



\## 5. Installation and Execution



Install the required dependencies:



```bash

pip install -r requirements.txt

```



Run the application:



```bash

python main.py

```



\## 6. Testing



Unit tests are implemented using Python's built-in `unittest` framework.



Run the tests:



```bash

python -m unittest discover -s tests -v

```



\## 7. Data Storage



The application stores parking records in an SQLite database named `parking.db`.



Export functionality supports JSON, XML, and binary formats.



\## 8. Author



Student Project — Parking Management System

