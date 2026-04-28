# Python Inventory Management API

## Overview

This project is a RESTful API built using Python and Flask to manage inventory data. It allows users to perform CRUD operations on products and track stock efficiently.

## Features

* Add new products
* View all products
* Update product details
* Delete products
* SQLite database integration

## Technologies Used

* Python
* Flask
* SQLite

## My Contribution / Learning

In this project, I applied Python for backend development and integrated it with SQL for persistent data storage. I implemented REST APIs, handled database operations, and structured the application in a modular way. This helped me understand API development, database connectivity, and backend logic.

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Create database:
   python models.py

3. Run server:
   python app.py

4. Open browser:
   http://127.0.0.1:5000/

## API Endpoints

* GET /products
* POST /products
* PUT /products/{id}
* DELETE /products/{id}
