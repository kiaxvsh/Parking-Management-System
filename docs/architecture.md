\# Software Architecture



\## 1. Introduction



The Parking Management System uses a modular, layered architecture. The application separates the graphical interface, business logic, database operations, and utility functions.



This structure improves code organization, maintainability, and testing.



\## 2. Architectural Layers



\### Presentation Layer



Location: `gui/`



The presentation layer provides the graphical user interface using Python Tkinter. Users can register vehicles, calculate parking fees, confirm payments, and view parking records.



\### Business Logic Layer



Location: `services/`



The service layer manages the main application operations, including vehicle registration, parking capacity validation, fee calculation, and payment processing.



\### Data Access Layer



Location: `database/`



This layer communicates with the SQLite database. It stores vehicle information, parking records, payment status, and historical data.



\### Model Layer



Location: `models/`



This layer contains the main object-oriented classes:



\- Vehicle

\- Car

\- Motorcycle

\- Truck

\- Ticket

\- Parking



\### Utility Layer



Location: `utils/`



The utility layer provides reusable functionality:



\- Input validation using regular expressions.

\- Application logging.

\- JSON, XML, and binary serialization.

\- Language selection and localization support.



\## 3. Application Workflow



1\. The user enters vehicle information through the graphical interface.

2\. The service layer validates the input.

3\. The database layer stores the vehicle record.

4\. The system assigns an available parking space.

5\. When the vehicle exits, the service calculates the parking fee.

6\. The payment status is updated after confirmation.

7\. The dashboard displays updated statistics.



\## 4. Design Principles



The application follows these principles:



\- Separation of concerns.

\- Encapsulation.

\- Inheritance.

\- Polymorphism.

\- Code reusability.

\- Modular design.



\## 5. Conclusion



The layered architecture makes the Parking Management System easier to maintain, extend, and test. Each module has a clear responsibility and communicates with other modules through defined interfaces.

