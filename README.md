\<div align="center">

# 💰 FinBot

### AI-Powered Personal Banking & Financial Intelligence Chatbot

**An intelligent conversational banking assistant for smarter personal financial management.**

\<p>   \<img src="[https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/NLP-Text%20Processing-green](https://img.shields.io/badge/NLP-Text%20Processing-green)" />   \<img src="[https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn\&logoColor=white)" /> \</p>

\<p>   \<a href="#overview">Overview\</a> •   \<a href="#features">Features\</a> •   \<a href="#screenshots">Screenshots\</a> •   \<a href="#architecture">Architecture\</a> •   \<a href="#installation">Installation\</a> \</p>

\</div>

---

\<a id="overview">\</a>

## 📌 1. Project Overview

**FinBot** is an AI-powered personal banking and financial intelligence chatbot developed using Python, Natural Language Processing (NLP), Streamlit, and MySQL.

The application allows users to interact with their personal financial information using natural language instead of manually navigating banking records or writing SQL queries.

FinBot understands user queries, identifies their intentions, extracts relevant entities, generates appropriate SQL queries, retrieves information from the MySQL database, and provides meaningful conversational responses.

The platform also provides an interactive financial dashboard to monitor account balances, transactions, budgets, bills, and financial goals.

### 🎯 Project Objectives

- Develop an intelligent conversational personal banking assistant.
- Implement NLP-based intent classification and entity extraction.
- Convert natural language queries into SQL database queries.
- Integrate Python with MySQL for financial data management.
- Develop interactive financial dashboards and analytics.
- Implement secure user authentication and session management.
- Simplify personal financial tracking through conversational interaction.

---

\<a id="features">\</a>

## 🚀 2. Key Features

### 🤖 Intelligent Banking Chatbot

- Natural language-based banking conversations.
- NLP-based intent classification.
- Entity extraction from user queries.
- Dynamic SQL query generation.
- Structured financial response generation.
- Support for greetings and general conversations.

### 🏦 Account Management

- View all registered bank accounts.
- Check individual account balances.
- Calculate total balances across accounts.
- Retrieve accounts based on bank and account type.

### 💳 Transaction Management

- View recent financial transactions.
- Analyze income and expenses.
- Category-wise transaction analysis.
- Monthly and yearly expense comparisons.
- Retrieve transaction details.

### 📊 Financial Dashboard

- Total account balance.
- Income and expense summaries.
- Monthly spending analysis.
- Transaction analytics.
- Category-wise expense visualizations.

### 💰 Budget Management

- View allocated budgets.
- Monitor total spending.
- Calculate remaining budgets.
- Track category-wise budget utilization.

### 🎯 Financial Goal Tracking

- View financial savings goals.
- Monitor savings progress.
- Track target and saved amounts.
- Calculate remaining amounts.

### 🧾 Bill Management

- View upcoming bills.
- Check pending bills.
- Track payment status.
- Monitor bill due dates.

### 🔐 User Authentication

- User registration and login.
- Password hashing using bcrypt.
- Session-based authentication.
- User-specific financial data access.

---

\<a id="screenshots">\</a>

## 🖥️ 3. Application Screenshots

The following section showcases the FinBot application interface.

### 🤖 Chatbot Interface

\<div align="center">
&#x20; \<img src="assets/screenshots/chatbot.png" width="90%" alt="FinBot Chatbot Interface" />
&#x20; \<p>\<b>Figure 1:\</b> Interactive Personal Banking Chatbot\</p>
\</div>

### 📊 Financial Dashboard

\<div align="center">
&#x20; \<img src="assets/screenshots/dashboard.png" width="90%" alt="FinBot Financial Dashboard" />
&#x20; \<p>\<b>Figure 2:\</b> Financial Dashboard and Analytics\</p>
\</div>

### 💳 Transaction Management

\<div align="center">
&#x20; \<img src="assets/screenshots/transactions.png" width="90%" alt="FinBot Transaction Management" />
&#x20; \<p>\<b>Figure 3:\</b> Transaction History and Analysis\</p>
\</div>

### 💰 Budget Management

\<div align="center">
&#x20; \<img src="assets/screenshots/budgets.png" width="90%" alt="FinBot Budget Management" />
&#x20; \<p>\<b>Figure 4:\</b> Budget Tracking Interface\</p>
\</div>

### 🎯 Financial Goals

\<div align="center">
&#x20; \<img src="assets/screenshots/financial_goals.png" width="90%" alt="FinBot Financial Goals" />
&#x20; \<p>\<b>Figure 5:\</b> Financial Goal Tracking\</p>
\</div>

> **Note:** Add your actual application screenshots using the filenames shown above. These image paths are placeholders until you upload the screenshots to GitHub.

---

## 🛠️ 4. Technology Stack

| Category                    | Technologies              |
| --------------------------- | ------------------------- |
| Programming Language        | Python                    |
| Frontend Framework          | Streamlit                 |
| Database                    | MySQL                     |
| Database Connectivity       | MySQL Connector           |
| Natural Language Processing | NLP                       |
| Machine Learning            | Scikit-learn              |
| Data Processing             | Pandas, NumPy             |
| Data Visualization          | Plotly, Matplotlib        |
| Authentication              | Bcrypt                    |
| Environment                 | Jupyter Notebook, VS Code |
| Version Control             | Git and GitHub            |

---

\<a id="architecture">\</a>

## 🧠 5. System Architecture

FinBot follows a structured NLP-based chatbot architecture to process user queries and retrieve financial information.

### NLP Processing Workflow

1. **User Input:** Accept natural language queries through the Streamlit interface.
2. **Text Preprocessing:** Clean, normalize, and prepare user input.
3. **Intent Classification:** Identify the purpose of the query.
4. **Entity Extraction:** Extract relevant information such as bank name, account type, dates, categories, and amounts.
5. **SQL Query Generation:** Generate SQL queries according to the identified intent and entities.
6. **Database Execution:** Retrieve relevant information from MySQL.
7. **Response Formatting:** Convert database results into understandable responses.
8. **Chatbot Output:** Display the final response to the authenticated user.

### Architecture Diagram

```text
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
```

---

## 🔍 6. NLP & Intent Classification

FinBot uses NLP techniques to understand and process banking-related user queries.

### Supported Banking Intents

| Intent                  | Functionality                    |
| ----------------------- | -------------------------------- |
| list_accounts           | Retrieve all bank accounts       |
| check_balance           | Check individual account balance |
| total_balance           | Calculate total account balance  |
| recent_transactions     | Retrieve recent transactions     |
| financial_goals         | Display financial goals          |
| budget_remaining        | Calculate remaining budget       |
| check_budget            | Retrieve budget information      |
| check_bills             | Display bill information         |
| monthly_comparison      | Compare monthly expenses         |
| yearly_category_expense | Analyze yearly category expenses |

### Conversational Intents

| Intent               | Functionality                     |
| -------------------- | --------------------------------- |
| greeting             | Handle greeting messages          |
| goodbye              | Handle conversation endings       |
| thanks               | Respond to appreciation           |
| bot_identity         | Explain chatbot identity          |
| bot_capabilities     | Explain chatbot capabilities      |
| bot_status           | Respond to status-related queries |
| general_conversation | Handle general conversations      |

---

## 🗄️ 7. Database Design

FinBot uses a MySQL relational database to store and manage financial information.

| Table Name      | Description                                  |
| --------------- | -------------------------------------------- |
| users           | User registration and authentication details |
| accounts        | Bank account information and balances        |
| transactions    | Income and expense records                   |
| budgets         | User-defined financial budgets               |
| bills           | Bill information and payment status          |
| financial_goals | Financial savings goals                      |
| intent_dataset  | Intent classification training data          |

The application retrieves user-specific information using the authenticated user ID to maintain data separation between users.

---

## 📂 8. Project Directory Structure

```text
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
```

*Adjust the directory structure to match your actual project.*

---

\<a id="installation">\</a>

## ⚙️ 9. Installation and Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/vipul892/AI-Powered-Personal-Banking-Financial-Intelligence-Chatbot-FinBot.git
```

### Step 2: Navigate to Project Directory

```bash
cd AI-Powered-Personal-Banking-Financial-Intelligence-Chatbot-FinBot
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL Database

Create the database:

```sql
CREATE DATABASE finbot_db;
```

Configure your database connection and execute the project database schema and data import scripts.

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory.

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=finbot_db
DB_PORT=3306
```

**Important:** Never upload your actual database credentials or `.env` file to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

Open the local URL provided in the terminal to access FinBot.

---

## 💬 10. Example Chatbot Conversations

### Example 1: Account Balance

```text
User:
What is my account balance?

FinBot:
Here is your account information:

Bank: HDFC Bank
Account Type: Savings
Balance: ₹33,769.81
```

### Example 2: Recent Transactions

```text
User:
Show my recent transactions.

FinBot:
Here are your recent transactions,
including transaction dates,
categories, descriptions and amounts.
```

### Example 3: Budget Management

```text
User:
How much budget is remaining?

FinBot:
Your remaining budget is calculated
using your allocated budget
and total expenses.
```

### Example 4: Financial Goals

```text
User:
Show my financial goals.

FinBot:
Here are your current financial goals,
including target amounts,
saved amounts and remaining amounts.
```

---

## 🔒 11. Security Considerations

- Password hashing using bcrypt.
- Session-based user authentication.
- User-specific financial data retrieval.
- Database access restricted using authenticated user IDs.
- Environment-based database configuration.
- Sensitive credentials excluded from version control.

**Disclaimer:** FinBot is an educational and portfolio project using sample/synthetic financial data. It is not connected to actual banking infrastructure and does not perform real financial transactions.

---

## 🔮 12. Future Enhancements

- Advanced NLP models for improved intent classification.
- Transformer-based entity extraction.
- Multi-turn conversational memory.
- Voice-based banking assistance.
- Integration with authorized banking APIs.
- Machine learning-based financial forecasting.
- Unusual transaction and anomaly detection.
- Personalized financial recommendations.
- Cloud deployment and scalability improvements.

---

## 👨‍💻 13. Author

\<div align="center">

### Vipul Alsundkar

**Python Developer | Machine Learning | NLP | Data Analytics**

\<a href="[https://github.com/vipul892](https://github.com/vipul892)">GitHub\</a> •
\<a href="[https://www.linkedin.com/in/vipul-alsundkar-6891593a0/](https://www.linkedin.com/in/vipul-alsundkar-6891593a0/)">LinkedIn\</a>

\</div>

---

\<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

**FinBot – Making Personal Banking Smarter Through AI and NLP.**

\</div>
