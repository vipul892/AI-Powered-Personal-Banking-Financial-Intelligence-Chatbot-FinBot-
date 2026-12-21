<div align="center">

💰 FinBot

AI-Powered Personal Banking & Financial Intelligence Chatbot

An intelligent conversational banking assistant for smarter personal financial management.

<p> <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white" /> <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white" /> <img src="https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white" /> <img src="https://img.shields.io/badge/NLP-Text_Processing-green" /> <img src="https://img.shields.io/badge/Machine_Learning-Scikit--learn-orange?logo=scikitlearn&logoColor=white" /> <img src="https://img.shields.io/badge/Status-Development-orange" /> </p>

Python | NLP | Machine Learning | Streamlit | MySQL | Financial Analytics

<p> <a href="#overview">Overview</a> • <a href="#features">Features</a> • <a href="#screenshots">Screenshots</a> • <a href="#architecture">Architecture</a> • <a href="#installation">Installation</a> </p>

</div>

<a id="overview"></a>

📌 1. Project Overview

FinBot is an AI-powered personal banking and financial intelligence chatbot developed using Python, Natural Language Processing (NLP), Streamlit, and MySQL.

It enables users to interact with their personal financial information through natural language queries instead of manually navigating banking records or writing SQL queries.

FinBot processes user queries using an NLP pipeline, identifies user intentions, extracts relevant entities, generates SQL queries, retrieves financial information from MySQL, and provides meaningful conversational responses.

The application also provides an interactive financial dashboard to monitor accounts, transactions, budgets, bills, and financial goals.

🎯 Project Objectives

Build an intelligent conversational banking assistant.

Implement NLP-based intent classification and entity extraction.

Convert natural language queries into dynamic SQL queries.

Integrate Python with MySQL for financial data management.

Develop interactive financial dashboards and analytics.

Implement secure user authentication and session management.

Simplify personal financial tracking through conversational interaction.

<a id="features"></a>

🚀 2. Key Features

🤖 Intelligent Banking Chatbot

Natural Language Processing: Understand banking-related user queries.

Intent Classification: Identify the purpose of user requests.

Entity Extraction: Extract banks, account types, dates, categories, and amounts.

Dynamic SQL Generation: Generate SQL queries based on detected intents and entities.

Conversational Responses: Return structured and readable financial information.

General Conversation: Handle greetings, thanks, and general chatbot interactions.

🏦 Account Management

View all registered bank accounts.

Check individual account balances.

Calculate total balances across multiple accounts.

Retrieve accounts based on bank name and account type.

💳 Transaction Management

Retrieve recent financial transactions.

Analyze income and expenses.

Perform category-wise transaction analysis.

Compare monthly and yearly expenses.

Retrieve transaction details and history.

📊 Financial Dashboard

Monitor total account balances.

Analyze income and expense summaries.

Visualize monthly spending trends.

Analyze category-wise expenses.

Display financial KPIs and transaction insights.

💰 Budget Management

View allocated budgets.

Track total spending.

Calculate remaining budgets.

Monitor category-wise budget utilization.

🎯 Financial Goal Tracking

View financial savings goals.

Monitor savings progress.

Track target and saved amounts.

Calculate remaining amounts required to achieve goals.

🧾 Bill Management

View upcoming bills.

Check pending bills.

Monitor payment status.

Track bill due dates.

🔐 User Authentication

User registration and login.

Password hashing using bcrypt.

Session-based authentication.

User-specific financial data access.

<a id="screenshots"></a>

🖥️ 3. Application Screenshots

🤖 Chatbot Interface

<div align="center"> <img src="assets/screenshots/chatbot.png" width="95%" alt="FinBot Chatbot Interface"/> <p><b>Figure 1: Interactive Personal Banking Chatbot</b></p> </div>

📊 Financial Dashboard

<div align="center"> <img src="assets/screenshots/dashboard.png" width="95%" alt="FinBot Financial Dashboard"/> <p><b>Figure 2: Financial Dashboard and Analytics</b></p> </div>

💳 Transaction Management

<div align="center"> <img src="assets/screenshots/transactions.png" width="95%" alt="FinBot Transaction Management"/> <p><b>Figure 3: Transaction History and Analysis</b></p> </div>

💰 Budget Management

<div align="center"> <img src="assets/screenshots/budgets.png" width="95%" alt="FinBot Budget Management"/> <p><b>Figure 4: Budget Tracking Interface</b></p> </div>

🎯 Financial Goals

<div align="center"> <img src="assets/screenshots/financial_goals.png" width="95%" alt="FinBot Financial Goals"/> <p><b>Figure 5: Financial Goal Tracking</b></p> </div>

🛠️ 4. Technology Stack

Category

Technologies

Programming Language

Python

Frontend Framework

Streamlit

Database

MySQL

Database Connectivity

MySQL Connector

Natural Language Processing

NLP

Machine Learning

Scikit-learn

Data Processing

Pandas, NumPy

Data Visualization

Plotly, Matplotlib

Authentication

Bcrypt

Development Environment

Jupyter Notebook, VS Code

Version Control

Git, GitHub

<a id="architecture"></a>

🧠 5. System Architecture

FinBot follows a structured NLP-based chatbot architecture to understand user queries and retrieve financial information.

NLP Processing Workflow

Step

Component

Description

1

User Input

Accept natural language queries through Streamlit.

2

Text Preprocessing

Clean and normalize user input.

3

Intent Classification

Identify the purpose of the query.

4

Entity Extraction

Extract relevant banking and financial entities.

5

SQL Query Builder

Generate database queries based on intent and entities.

6

Database Execution

Retrieve relevant information from MySQL.

7

Response Formatter

Format database results into readable responses.

8

Chatbot Output

Display the final response to the user.

Architecture Diagram

                  USER
                    |
                    ▼
           STREAMLIT INTERFACE
                    |
                    ▼
             USER QUERY INPUT
                    |
                    ▼
            TEXT PREPROCESSING
                    |
                    ▼
           INTENT CLASSIFICATION
                    |
                    ▼
             ENTITY EXTRACTION
                    |
                    ▼
             SQL QUERY BUILDER
                    |
                    ▼
              MYSQL DATABASE
                    |
                    ▼
              QUERY EXECUTION
                    |
                    ▼
             RESPONSE FORMATTER
                    |
                    ▼
              CHATBOT RESPONSE

🔍 6. NLP & Intent Classification

FinBot uses NLP techniques to understand and process banking-related user queries.

Supported Banking Intents

Intent

Functionality

list_accounts

Retrieve all bank accounts.

check_balance

Check individual account balance.

total_balance

Calculate total account balance.

recent_transactions

Retrieve recent transactions.

financial_goals

Display financial goals.

budget_remaining

Calculate remaining budget.

check_budget

Retrieve budget information.

check_bills

Display bill information.

monthly_comparison

Compare monthly expenses.

yearly_category_expense

Analyze yearly category expenses.

Conversational Intents

Intent

Functionality

greeting

Handle greeting messages.

goodbye

Handle conversation endings.

thanks

Respond to appreciation.

bot_identity

Explain chatbot identity.

bot_capabilities

Explain chatbot capabilities.

bot_status

Respond to status-related queries.

general_conversation

Handle general conversations.

🗄️ 7. Database Design

FinBot uses a MySQL relational database to store and manage financial information.

Table Name

Description

users

User registration and authentication details.

accounts

Bank account information and balances.

transactions

Income and expense records.

budgets

User-defined financial budgets.

bills

Bill information and payment status.

financial_goals

Financial savings goals.

intent_dataset

Intent classification training data.

Data Security: The application uses the authenticated user ID to retrieve user-specific financial records and maintain data separation between users.

📂 8. Project Directory Structure

AI-Powered-Personal-Banking-Financial-Intelligence-Chatbot-FinBot/
│
├── authentication/
│   ├── auth.py
│   ├── password.py
│   └── session.py
│
├── data/
│   ├── users.csv
│   ├── accounts.csv
│   ├── transactions.csv
│   ├── budgets.csv
│   ├── bills.csv
│   ├── financial_goals.csv
│   └── intent_dataset.csv
│
├── database/
│   ├── connection.py
│   ├── queries.py
│   └── schema.sql
│
├── nlp/
│   ├── preprocessing.py
│   ├── intent_classifier.py
│   ├── entity_extraction.py
│   └── sql_query_builder.py
│
├── controllers/
│   └── chatbot_controller.py
│
├── ui_pages/
│   ├── login.py
│   ├── signup.py
│   ├── chatbot.py
│   ├── dashboard.py
│   ├── transactions.py
│   ├── financial_goals.py
│   ├── budgets.py
│   └── bills.py
│
├── utils/
│   ├── response_formatter.py
│   └── helpers.py
│
├── assets/
│   └── screenshots/
│       ├── chatbot.png
│       ├── dashboard.png
│       ├── transactions.png
│       ├── budgets.png
│       └── financial_goals.png
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

<a id="installation"></a>

⚙️ 9. Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/vipul892/AI-Powered-Personal-Banking-Financial-Intelligence-Chatbot-FinBot.git

Step 2: Navigate to Project Directory

cd AI-Powered-Personal-Banking-Financial-Intelligence-Chatbot-FinBot

Step 3: Create Virtual Environment

python -m venv venv

Activate Environment – Windows

venv\Scripts\activate

Activate Environment – Linux / macOS

source venv/bin/activate

Step 4: Install Dependencies

pip install -r requirements.txt

Step 5: Configure MySQL Database

Create a MySQL database:

CREATE DATABASE finbot_db;

Configure your database connection and execute the project database schema and data import scripts.

Step 6: Configure Environment Variables

Create a .env file in the project root directory.

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=finbot_db
DB_PORT=3306

Important: Never upload your actual database credentials or .env file to GitHub.

Step 7: Run the Application

streamlit run app.py

Open the local URL provided in the terminal to access FinBot.

💬 10. Example Chatbot Conversations

Example 1: Check Account Balance

User:
What is my account balance?

FinBot:
Here is your account information:

Bank: HDFC Bank
Account Type: Savings
Balance: ₹33,769.81

Example 2: Recent Transactions

User:
Show my recent transactions.

FinBot:
Here are your recent transactions,
including transaction dates,
categories, descriptions and amounts.

Example 3: Budget Management

User:
How much budget is remaining?

FinBot:
Your remaining budget is calculated
using your allocated budget
and total expenses.

Example 4: Financial Goals

User:
Show my financial goals.

FinBot:
Here are your current financial goals,
including target amounts,
saved amounts and remaining amounts.

🔒 11. Security Considerations

Password Security: Passwords are hashed using bcrypt.

Authentication: Session-based user authentication.

Data Isolation: User-specific financial data retrieval.

Database Security: Queries use the authenticated user ID.

Configuration Security: Database credentials are stored in environment variables.

GitHub Security: Sensitive credentials are excluded from version control.

Disclaimer: FinBot is an educational and portfolio project using sample/synthetic financial data. It is not connected to actual banking infrastructure and does not perform real financial transactions.

🔮 12. Future Enhancements

Advanced NLP models for improved intent classification.

Transformer-based entity extraction.

Multi-turn conversational memory.

Voice-based banking assistance.

Integration with authorized banking APIs.

Machine learning-based financial forecasting.

Unusual transaction and anomaly detection.

Personalized financial recommendations.

Cloud deployment and scalability improvements.

👨‍💻 13. Author

<div align="center">

Vipul Alsundkar

Python Developer | Machine Learning | NLP | Data Analytics

<p> <a href="https://github.com/vipul892">GitHub</a> • <a href="https://www.linkedin.com/in/vipul-alsundkar-6891593a0/">LinkedIn</a> </p>

</div>

<div align="center">

⭐ If you find this project useful, consider giving it a star!

FinBot – Making Personal Banking Smarter Through AI and NLP.

</div>
