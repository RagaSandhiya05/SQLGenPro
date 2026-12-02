# 🧠 SQLGenPro
### AI-Powered Database Intelligence Platform

<i>**Transform natural-language questions into SQL. Explore database structures. Turn data into meaningful insights.**</i>

SQLGenPro is an AI-powered database intelligence platform designed to simplify the way users interact with relational databases. It combines Large Language Model capabilities with PostgreSQL database integration to help users generate SQL queries from natural-language questions, explore database schemas, visualize table relationships, and analyze query results through an interactive interface.

Built with Python and Streamlit, SQLGenPro brings essential database exploration, AI-assisted querying, and analytical capabilities together in one application.

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Key Features](#-key-features)
   - [AI-Powered Text-to-SQL](#1-ai-powered-text-to-sql)
   - [Intelligent Schema Explorer](#2-intelligent-schema-explorer)
   - [Automatic ER Diagram Generation](#3-automatic-er-diagram-generation)
   - [Interactive Analytics Dashboard](#4-interactive-analytics-dashboard)
   - [Query History](#5-query-history)
   - [Saved Queries](#6-saved-queries)
   - [Centralized Application Dashboard](#7-centralized-application-dashboard)
3. [System Architecture](#-system-architecture)
4. [Technology Stack](#-technology-stack)
5. [Project Structure](#-project-structure)
6. [Application Screenshots](#-application-screenshots)
7. [Installation & Setup](#️-installation--setup)
   - [Prerequisites](#prerequisites)
   - [Clone the Repository](#1-clone-the-repository)
   - [Create a Virtual Environment](#2-create-a-virtual-environment)
   - [Install Dependencies](#3-install-dependencies)
   - [Configure Environment Variables](#4-configure-environment-variables)
   - [Configure PostgreSQL](#5-configure-postgresql)
   - [Configure Graphviz](#6-configure-graphviz)
   - [Run the Application](#7-run-the-application)
8. [Application Workflow](#-application-workflow)
9. [Design Goals](#-design-goals)
10. [Future Enhancements](#-future-enhancements)
11. [Developer](#-developer)
12. [Let's Make Databases Smarter](#-lets-make-databases-smarter)

---

## 📌 Project Overview

Working with relational databases often requires users to understand SQL syntax, database structures, table relationships, and query execution. This can create a learning curve for beginners and slow down everyday database interactions.

SQLGenPro addresses this challenge by introducing an AI-assisted workflow that connects natural-language input with database operations.

Users can interact with their PostgreSQL database, obtain AI-generated SQL queries, inspect schema information, visualize entity relationships, and explore analytical insights through a unified dashboard.

**The objective:** Make database interaction more accessible, intelligent, and efficient without losing visibility into the underlying SQL and database structure.

---

## ✨ Key Features

### 1. AI-Powered Text-to-SQL
- Convert natural-language questions into SQL queries.
- Leverage Groq-powered LLM integration for SQL generation.
- Use database schema context to support query generation.
- Review generated SQL before execution.

### 2. Intelligent Schema Explorer
- Automatically inspect PostgreSQL database metadata.
- Discover tables and their columns.
- Identify primary keys, foreign keys, unique constraints, and column types.
- Display database relationships.
- Generate AI-ready schema context for natural-language-to-SQL workflows.

### 3. Automatic ER Diagram Generation
- Generate Entity Relationship Diagrams from database metadata.
- Visualize relationships between database tables.
- Identify foreign-key connections.
- Render database structures using Graphviz.

### 4. Interactive Analytics Dashboard
- Explore database information through visual analytics.
- Present query-derived insights using charts and metrics.
- Make structured data easier to interpret.

### 5. Query History
- Access previously executed queries.
- Review query activity and execution records.

### 6. Saved Queries
- Save useful SQL queries for future reference.
- Revisit and reuse stored queries.

### 7. Centralized Application Dashboard
- Access the platform's modules through a unified interface.
- Navigate between database exploration, AI-assisted querying, and analytics.
- View database-related information in one place.

---

## 🏗️ <a id="-system-architecture"></a>System Architecture

SQLGenPro follows a modular architecture that connects the user interface, AI processing layer, database intelligence components, and PostgreSQL database.

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Application"]
    B --> C["Application Dashboard"]
    C --> D["AI SQL Assistant"]
    C --> E["Schema Explorer"]
    C --> F["Analytics Dashboard"]
    C --> G["Query History & Saved Queries"]

    D --> H["Groq LLM API"]
    H --> D

    D --> I["SQL Execution Layer"]
    I --> J["PostgreSQL Database"]

    E --> K["Schema Intelligence"]
    K --> J
    K --> L["ER Diagram Generator"]
    L --> M["Graphviz"]

    I --> F
    I --> G
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Streamlit UI | Interactive application interface |
| AI SQL Assistant | Natural-language-to-SQL workflow |
| Groq API | LLM-powered SQL generation |
| SQLAlchemy | Database connectivity and inspection |
| PostgreSQL | Relational database backend |
| Schema Intelligence | Database metadata extraction |
| Graphviz | Entity Relationship Diagram generation |
| Analytics Module | Query-result visualization |
| History & Saved Queries | Query record management |

---

## 📸 Application Screenshots

## ⚡ System Overview & Live PostgreSQL Status

<p align = center>
   <img width="1731" height="668" alt="Screenshot 2026-12-01 213200" src="https://github.com/user-attachments/assets/1787dd21-da47-4bda-8d78-4c81a2fd1703" />
</p>

## 🚀 Core Platform Modules

<p align = center>
<img width="1735" height="653" alt="Screenshot 2026-12-01 213225" src="https://github.com/user-attachments/assets/aafd2f1f-bc21-43a4-86b7-038babe74f3b" />
</p>

## 🗄️ Automated Schema & Table Discovery

<p align = center>
   <img width="1752" height="630" alt="Screenshot 2026-12-01 213246" src="https://github.com/user-attachments/assets/6eab0670-66f9-40b9-9a16-15e80cb7e261" />
</p>

## 📈 Database Metrics & Architecture Capabilities

<p align = center>
   <img width="1777" height="733" alt="Screenshot 2026-12-01 213319" src="https://github.com/user-attachments/assets/ed6c38d4-df80-4e36-9584-b0245453cb41" />
</p>

---

## ⚡ Database Schema Overview

<p align = center>
   <img width="1735" height="378" alt="Screenshot 2026-12-01 215657" src="https://github.com/user-attachments/assets/afdc1685-3374-4afa-96a8-13a258de283d" />
</p>


## 📋 Interactive Table Explorer

<p align = center>
   <img width="1738" height="796" alt="Screenshot 2026-12-01 215721" src="https://github.com/user-attachments/assets/7c99515a-b53d-49cf-87d4-5934ee1d70fa" />
</p>

## 🔗 Foreign Key & Table Relationships

<p align = center>
   <img width="1727" height="485" alt="Screenshot 2026-12-01 215743" src="https://github.com/user-attachments/assets/aca1daa8-b1eb-413f-a7e0-7bc7f383d220" />
</p>

### 🤖 AI-Ready Schema Context
Database metadata formatted for intelligent natural-language-to-SQL generation.

<details>
<summary><b>Click to expand full schema & relationships</b></summary>

```text
TABLE: restaurants
  - restaurant_id (INTEGER) PRIMARY KEY NOT NULL
  - restaurant_name (VARCHAR(150)) NOT NULL
  - cuisine (VARCHAR(100))
  - city (VARCHAR(100))
  - rating (NUMERIC(2, 1))

TABLE: menu_items
  - item_id (INTEGER) PRIMARY KEY NOT NULL
  - restaurant_id (INTEGER) FOREIGN KEY
  - item_name (VARCHAR(150)) NOT NULL
  - category (VARCHAR(100))
  - price (NUMERIC(10, 2)) NOT NULL

TABLE: users
  - user_id (INTEGER) PRIMARY KEY NOT NULL
  - name (VARCHAR(100)) NOT NULL
  - email (VARCHAR(150)) UNIQUE NOT NULL
  - city (VARCHAR(100))
  - created_at (TIMESTAMP)

TABLE: orders
  - order_id (INTEGER) PRIMARY KEY NOT NULL
  - user_id (INTEGER) FOREIGN KEY
  - restaurant_id (INTEGER) FOREIGN KEY
  - order_date (TIMESTAMP)
  - status (VARCHAR(50))
  - total_amount (NUMERIC(10, 2))

TABLE: order_items
  - order_item_id (INTEGER) PRIMARY KEY NOT NULL
  - order_id (INTEGER) FOREIGN KEY
  - item_id (INTEGER) FOREIGN KEY
  - quantity (INTEGER) NOT NULL
  - subtotal (NUMERIC(10, 2))

TABLE: payments
  - payment_id (INTEGER) PRIMARY KEY NOT NULL
  - order_id (INTEGER) FOREIGN KEY
  - payment_method (VARCHAR(50))
  - payment_status (VARCHAR(50))
  - amount (NUMERIC(10, 2))

TABLE: reviews
  - review_id (INTEGER) PRIMARY KEY NOT NULL
  - user_id (INTEGER) FOREIGN KEY
  - restaurant_id (INTEGER) FOREIGN KEY
  - rating (INTEGER)
  - comment (TEXT)
  - review_date (TIMESTAMP)

TABLE: sqlgenpro_query_history
  - id (BIGINT) PRIMARY KEY NOT NULL
  - user_question (TEXT) NOT NULL
  - generated_sql (TEXT) NOT NULL
  - execution_time (DOUBLE PRECISION) NOT NULL
  - rows_returned (INTEGER) NOT NULL
  - executed_at (TIMESTAMP)

TABLE: sqlgenpro_saved_queries
  - id (BIGINT) PRIMARY KEY NOT NULL
  - title (VARCHAR(150)) NOT NULL
  - description (TEXT)
  - sql_query (TEXT) NOT NULL
  - created_at (TIMESTAMP)
  - updated_at (TIMESTAMP)

DATABASE RELATIONSHIPS:
  menu_items (restaurant_id) REFERENCES restaurants (restaurant_id)
  orders (restaurant_id) REFERENCES restaurants (restaurant_id)
  orders (user_id) REFERENCES users (user_id)
  order_items (item_id) REFERENCES menu_items (item_id)
  order_items (order_id) REFERENCES orders (order_id)
  payments (order_id) REFERENCES orders (order_id)
  reviews (restaurant_id) REFERENCES restaurants (restaurant_id)
  reviews (user_id) REFERENCES users (user_id)
```

---

## 🤖 Natural-Language-to-SQL Interface

<p align = center>
   <img width="1746" height="640" alt="Screenshot 2026-12-01 221246" src="https://github.com/user-attachments/assets/3b9d49e0-6940-42bb-95b0-cd65939f3f68" />
</p>

### ⚡ Generated SQL Query

> **Question:** *"Show me the top 3 restaurants by average customer rating."*

```sql
SELECT r.restaurant_id,
       r.restaurant_name,
       AVG(rev.rating) AS average_rating
FROM reviews rev
JOIN restaurants r ON rev.restaurant_id = r.restaurant_id
GROUP BY r.restaurant_id, r.restaurant_name
ORDER BY average_rating DESC
LIMIT 3;
```

## 📊 Query Execution & Results Preview

<p align = center>
   <img width="1727" height="498" alt="Screenshot 2026-12-01 221347" src="https://github.com/user-attachments/assets/9b4afcce-f7ba-4dea-8d57-aea592686b9e" />
</p>

---

## ✨ Smart Auto-Visualization & Charting

<p align = center>
   <img width="1534" height="450" alt="distribution-of-restaurantname" src="https://github.com/user-attachments/assets/df0faf19-ea3f-40c3-a542-fbcc60ba8818" />
</p>


## 📋 Query Data Preview & Analytics Export

<p align = center>
   <img width="1755" height="332" alt="Screenshot 2026-12-01 222521" src="https://github.com/user-attachments/assets/b5c5b044-e6ba-4bc3-9cfb-b3c21270e5b3" />
</p>


### 🧠 AI-Generated Data Insights
Automated analytical report generated from the query results.

<details>
<summary><b>Click to view full AI Insights Report</b></summary>

#### **Executive Summary**
The dataset is a very small snapshot (3 rows × 3 columns) of restaurant‑level rating information. For each restaurant we have an internal `restaurant_id`, the `restaurant_name`, and an `avg_rating` expressed as a high‑precision decimal string.

#### **Key Findings**

| restaurant_id | restaurant_name | avg_rating |
| :--- | :--- | :--- |
| 4 | Green Bowl | 5.0 |
| 2 | Urban Bites | 4.0 |
| 3 | Pizza Corner | 4.0 |

* The highest average rating in the sample is **5.0** (Green Bowl).
* Two restaurants (Urban Bites and Pizza Corner) share the same average rating of **4.0**.
* No rating lower than 4.0 appears in the sample.

#### **Patterns and Trends**
1. **Rating Distribution (Sample)** – All observed average ratings are ≥ 4.0, suggesting that the sampled restaurants are generally well‑rated.
2. **Duplicate Rating Values** – A tie at 4.0 indicates that multiple restaurants can achieve identical average scores; the dataset does not reveal any finer granularity (e.g., number of reviews) that might differentiate them.
3. **Precision Consistency** – All `avg_rating` values are stored with 16 decimal places, indicating a consistent formatting approach.

#### **Anomalies**
* No obvious anomalies are present in the three rows provided.
* The dataset is extremely limited (only three restaurants), so statistical outliers cannot be reliably identified.

#### **Actionable Recommendations**
1. **Enrich the Dataset** – Add columns such as `review_count`, `cuisine_type`, and `location` to enable deeper analysis (e.g., rating vs. volume of reviews or cuisine trends).
2. **Normalize Rating Storage** – Convert `avg_rating` from a string to a numeric type (e.g., `DECIMAL(3,2)`) to simplify calculations and aggregations.
3. **Expand Sample Size** – Pull a larger, representative sample of all restaurants to verify whether the high‑rating pattern holds across the full catalog.
4. **Investigate Rating Drivers** – If the goal is to improve underperforming venues, collect qualitative feedback (review text, sentiment scores) to understand why some restaurants may fall below the observed 4.0 threshold in a broader dataset.
5. **Implement Rating Alerts** – With a complete data feed, set up automated alerts for any restaurant whose average rating drops below a defined threshold (e.g., 3.5), enabling proactive quality management.

> *Note: All observations above are strictly based on the three rows supplied; conclusions may change when additional data are incorporated.*

</details>

---

## 🕒 Query History & Performance Summary

<p align = center>
   <img width="1732" height="507" alt="Screenshot 2026-12-02 120422" src="https://github.com/user-attachments/assets/91dd08b5-f3b4-453a-84df-b18973cec711" />
</p>


## 📜 Previously Executed Queries

<p align = center>
   <img width="1730" height="425" alt="Screenshot 2026-12-02 120443" src="https://github.com/user-attachments/assets/28e42983-8338-46e9-8685-f1d70d8a2c07" />
</p>


## 🔍 Query Audit, SQL Replay & Management

<p align = center>
   <img width="1702" height="767" alt="Screenshot 2026-12-02 120548" src="https://github.com/user-attachments/assets/1cbd1c5f-621e-42b7-b0c3-a65a36e1dabf" />
</p>

---

## ⭐ Personal SQL Library & Query Creation

<p align = center>
   <img width="1757" height="765" alt="Screenshot 2026-12-02 122022" src="https://github.com/user-attachments/assets/25341df8-aa2f-41e9-8231-2ba19b50cbd7" />
</p>


## 📚 Saved Query Library, Search & Replay

<p align = center>
   <img width="1723" height="686" alt="Screenshot 2026-12-02 122057" src="https://github.com/user-attachments/assets/d79a7fec-29bf-4391-a049-5fabbb328936" />
</p>


## ✏️ Edit & Update Saved Queries

<p align = center>
   <img width="1710" height="677" alt="Screenshot 2026-12-02 122154" src="https://github.com/user-attachments/assets/f0b99415-9768-4f4d-bcea-8efed25db688" />
</p>

---

## 🛠️ <a id="-technology-stack"></a>Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| AI Integration | Groq API, Large Language Models |
| Database | PostgreSQL |
| Database Toolkit | SQLAlchemy |
| Data Processing | Pandas |
| Diagram Generation | Graphviz |
| Development Environment | Visual Studio Code |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```text
SQLGenPro/
│
├── app/
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   ├── erd_generator.py
│   │   └── schema_intelligence.py
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── groq_client.py
│   │   └── sql_generator.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ai_insights.py
│   │   ├── analytics_engine.py
│   │   ├── query_executor.py
│   │   ├── query_history.py
│   │   ├── saved_queries.py
│   │   └── sql_validator.py
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── analytics_dashboard.py
│   │   ├── dashboard.py
│   │   ├── query_history.py
│   │   ├── saved_queries.py
│   │   ├── schema_explorer.py
│   │   ├── sql_assistant.py
│   │   └── style.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── scripts/
│   └── init.sql
│
├── tests/
│   ├── test_groq.py
│   └── test_sql_validator.py
│
├── .env
├── .env.example
├── .gitignore
├── docker-compose.yml
├── README.md
└── requirements.txt
```

<b><i>**Note:** Never commit your `.env` file to GitHub, as it contains sensitive API keys and database credentials. Keep it in `.gitignore`.</b></i>

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git
- Graphviz
- Groq API Key

### 1. Clone the Repository

```bash
git clone https://github.com/RagaSandhiya05/SQLGenPro.git
cd SQLGenPro
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/sqlgenpro
APP_NAME=SQLGenPro
```

Replace the placeholder values with your actual configuration.

**Security:** Never commit `.env` files, API keys, database passwords, or other sensitive credentials to GitHub.

### 5. Configure PostgreSQL

- Start your PostgreSQL server.
- Create a database named `sqlgenpro`.
- Configure the `DATABASE_URL` in your `.env` file.
- Ensure PostgreSQL is accessible to the application.

### 6. Configure Graphviz

Install Graphviz and ensure its `bin` directory is added to your system PATH.

Verify the installation:

```bash
dot -V
```

### 7. Run the Application

```bash
streamlit run app/main.py
```

Open the local URL provided by Streamlit in your browser to access SQLGenPro.

---

## 🔄 Application Workflow

1. Connect SQLGenPro to a PostgreSQL database.
2. Inspect the database structure through Schema Explorer.
3. Extract schema information and relationships.
4. Provide a natural-language question through the AI SQL Assistant.
5. Generate SQL using the AI integration and database schema context.
6. Review and execute the generated query.
7. Explore relevant results through the analytics interface.
8. Access query records and saved queries when needed.

---

## 🎯 Design Goals

SQLGenPro was developed around the following engineering goals:

- **Accessibility:** Reduce the SQL learning barrier through natural-language interaction.
- **Modularity:** Separate application responsibilities into dedicated components.
- **Database Awareness:** Use actual database metadata to understand schema structures.
- **Visualization:** Present database relationships and analytical results clearly.
- **Practical AI Integration:** Apply LLM capabilities to a real database interaction workflow.

---

## 🚀 Future Enhancements

Potential directions for extending SQLGenPro include:

- Support for additional relational database systems.
- Advanced query optimization recommendations.
- More detailed query execution analytics.
- Role-based access and authentication.
- Expanded database performance insights.

---

## 👩‍💻 <a id="-developer"></a>Developer

**Raga Sandhiya R**

B.E. Computer Science and Engineering

Interested in building practical applications at the intersection of Artificial Intelligence, Machine Learning, Generative AI, and Software Development.

**Focus Areas:** AI Engineering | GenAI | Python | Full-Stack Development

---

## 🚀 Let's Make Databases Smarter

What starts with a natural-language question can turn into meaningful database insights.

If SQLGenPro caught your interest, **show your support with a ⭐ on this repository!**

Every star, suggestion, and contribution helps this project grow. Let's make database interaction smarter, together!

---

<p align="center">
  <b><i>SQLGenPro — Making database interaction more intelligent, intuitive, and accessible.</b></i>
</p>
