

\# UML Class Diagram



The following diagram illustrates the main classes and their relationships in the Parking Management System.



```mermaid

classDiagram

&#x20;   class Vehicle {

&#x20;       -plate\_number

&#x20;       -owner\_name

&#x20;       -brand

&#x20;       -color

&#x20;       +get\_hourly\_rate()

&#x20;       +get\_details()

&#x20;   }



&#x20;   class Car {

&#x20;       +get\_hourly\_rate()

&#x20;   }



&#x20;   class Motorcycle {

&#x20;       +get\_hourly\_rate()

&#x20;   }



&#x20;   class Truck {

&#x20;       +get\_hourly\_rate()

&#x20;   }



&#x20;   class Ticket {

&#x20;       +calculate\_cost()

&#x20;       +close\_ticket()

&#x20;       +mark\_as\_paid()

&#x20;   }



&#x20;   class Parking {

&#x20;       +park\_vehicle()

&#x20;       +remove\_vehicle()

&#x20;       +available\_spaces()

&#x20;       +find\_vehicle()

&#x20;   }



&#x20;   class Database {

&#x20;       +add\_vehicle()

&#x20;       +get\_active\_vehicles()

&#x20;       +get\_history()

&#x20;       +get\_statistics()

&#x20;   }



&#x20;   Vehicle <|-- Car

&#x20;   Vehicle <|-- Motorcycle

&#x20;   Vehicle <|-- Truck

&#x20;   Ticket --> Vehicle

&#x20;   Parking --> Ticket

```



