# CS 340 Client/Server Development — Grazioso Salvare Dashboard

## About the Project

This repository holds the final code and documentation for a two-part course project built for Grazioso Salvare, a company that trains rescue dogs for search-and-rescue work. The project connects a MongoDB database of Austin Animal Center shelter records to an interactive Python dashboard, so that a non-technical staff member at Grazioso Salvare can filter through thousands of animal records and quickly find dogs that match the traits needed for water rescue, mountain and wilderness rescue, or disaster and individual tracking work.

The dashboard opens showing every record in the shelter database, along with the Grazioso Salvare logo and the author's name. A set of filter buttons lets a user narrow the table down to only the breeds, sexes, and age ranges best suited for a specific rescue type. Selecting a filter updates three things at once: the data table, a pie chart showing the breed makeup of the filtered group, and a live map that plots the shelter location of whichever animal is selected in the table.

## Files in This Repository

- `ProjectTwoDashboard.ipynb` — the Jupyter Notebook containing the full dashboard code, including the database connection, the layout, the filter buttons, the data table, the pie chart, and the geolocation map
- `CRUD_Python_Module (2).py` — the reusable Python class built in Project One that handles create, read, update, and delete operations against the MongoDB database, and is imported directly into the dashboard notebook
- `CS340 Project Two README - Matthew Cillo.docx` — the original Word document submitted for Project Two, including screenshots proving the dashboard's filtering, table, chart, and map functionality

## Tools Used

MongoDB served as the database layer because shelter records don't always follow a perfectly uniform structure, and MongoDB's flexible, document-based storage made it easy to import the dataset without redesigning it into rigid tables first. PyMongo, the official Python driver for MongoDB, was used inside the CRUD module to send queries to the database and get results back into Python. Dash, built on top of Plotly, was used to build the dashboard itself, since it allows an entire interactive web application to be written in Python without separately writing HTML, CSS, or JavaScript. dash-leaflet powered the geolocation map, and Plotly Express built the pie chart.

## Module Eight Journal Reflection

### Writing maintainable, readable, and adaptable code

The CRUD Python module from Project One is the clearest example of this in the whole project. Instead of writing separate, one-off database commands scattered throughout the dashboard notebook, all of the create, read, update, and delete logic was bundled into a single reusable class with clearly named methods. That meant the dashboard code in Project Two never had to worry about the details of how MongoDB connections or queries actually worked. It just called `db.read(query)` and got back a usable result. This separation made the code far easier to read, since anyone looking at the dashboard notebook can tell exactly what each function does without digging into raw database syntax. It also made the code more maintainable, because if the database connection details ever needed to change, only one file would need to be updated instead of hunting through every notebook that touches the database. Looking ahead, this same CRUD module could be reused almost as-is for a completely different dataset or a different client dashboard, since the class only needs a username, password, and a query to do its job. That kind of portability is exactly the point of writing modular code instead of tightly coupling everything into a single script.

### Approaching a problem as a computer scientist

Approaching the Grazioso Salvare project meant starting with the client's actual goals rather than jumping straight into code. Before writing a single query, it was necessary to understand what makes a dog a good candidate for water rescue versus mountain rescue versus disaster tracking, since that directly shaped how the database queries and filters needed to be built. This project differed from many earlier assignments in other courses because it wasn't just about producing a correct output for a single input; it was about building a tool that a non-technical person could use repeatedly, safely, and without needing to understand the code underneath it. That shifted the focus toward usability just as much as correctness, things like making sure the data table had pagination and sorting, and making sure the filter buttons had clear, plain-language labels instead of raw database field names. Going forward, this same strategy would apply to any new database request from a client: first understand the real-world decision the client is trying to make, then design the schema and queries around that decision, rather than designing the database first and hoping it happens to fit the client's needs later.

### What computer scientists do, and why it matters

Computer scientists build the tools that let other people make better decisions faster, often by turning large amounts of raw, hard-to-read data into something clear and actionable. In this project, that meant taking a spreadsheet-like dump of thousands of shelter animal records and turning it into a dashboard that answers a specific, practical question for Grazioso Salvare: which dogs in the shelter system right now are good candidates for a particular kind of rescue training. Without this kind of tool, someone at Grazioso Salvare would have to manually sort through raw records by hand, which is slow and error-prone, especially under the kind of time pressure that can come with rescue and training operations. By building this dashboard, the everyday decision of which dogs to evaluate for training becomes something that takes seconds instead of hours, which is a small but real example of how computer science work directly translates into saving time and reducing mistakes for the people who rely on it.
