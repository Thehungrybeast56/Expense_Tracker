# 📊 Distributed Expense Tracker & Analytics System

A dual-service backend application that combines a robust Java Spring Boot API for transactional data management with a Python FastAPI microservice for advanced data analytics and predictive budgeting. 

This project demonstrates a strong separation of concerns, utilizing a microservices-inspired architecture to leverage the best tools for specific jobs: Java for enterprise-grade data handling and Python for machine learning and data science.

## 🏗️ System Architecture

The system is divided into two independent services that communicate over HTTP:

1. **Core Transaction API (Java/Spring Boot):** Handles all CRUD (Create, Read, Update, Delete) operations, input validation, and relational database management.
2. **Analytics Engine (Python/FastAPI):** A stateless microservice that receives transaction payloads from the Java backend. It uses data manipulation and supervised learning techniques to generate financial summaries and predict future spending.

## 💻 Tech Stack

**Data Management Layer (Port 8080)**
* **Language:** Java 17
* **Framework:** Spring Boot (Spring Web, Spring Data JPA)
* **Database:** MySQL
* **Build Tool:** Maven

**Analytics Layer (Port 8000)**
* **Language:** Python 3
* **Framework:** FastAPI / Uvicorn
* **Data Processing:** Pandas
* **Machine Learning:** Scikit-Learn (Linear Regression)

## ✨ Core Features

* **Transaction Logging:** Securely record financial expenses with categorized tags and timestamps.
* **Automated Schema Generation:** Utilizes Hibernate ORM to automatically generate and map SQL database tables.
* **Category Aggregation:** Leverages Pandas DataFrames to group and sum large datasets into digestible monthly category summaries.
* **Predictive Budgeting:** Uses Scikit-Learn to fit a linear regression model against historical spending data to forecast the upcoming month's required budget.

---

## 🚀 Getting Started

### Prerequisites
* Java 17 or higher installed.
* Python 3.8 or higher installed.
* MySQL Server installed and running locally.

### 1. Database Setup
Log into your MySQL command line or Workbench and create a blank database:
```sql
CREATE DATABASE expense_tracker_db;
