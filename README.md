# Electric-vehicle-analysis
A comprehensive MySQL and Python project that imports EV dataset into MySQL, performs 100+ SQL analytical queries, and explores insights like vehicle count, range, price, model trends, and manufacturer stats. Demonstrates database integration, data cleaning, and advanced SQL analysis with Pandas.
🚗 Electric Vehicle Data Analysis using MySQL & Python
📘 Project Overview

This project demonstrates the integration of Python (Pandas & MySQL Connector) with MySQL to perform large-scale data cleaning, loading, and analysis on an Electric Vehicle (EV) dataset.
It automates data import from CSV to a MySQL database and executes 100+ analytical SQL queries to uncover insights into EV trends, manufacturers, pricing, and performance.

🎯 Objectives

Automate data import from CSV to MySQL.

Perform efficient data cleaning and transformation.

Explore EV market trends through analytical SQL queries.

Combine SQL + Python (Pandas) for real-world database-driven insights.

Build a scalable backend for EV data analytics.

⚙️ Technologies Used
Category	Tools & Libraries
Database	MySQL
Programming Language	Python
Libraries	pandas, mysql-connector-python, os
IDE	VS Code / Jupyter Notebook
Dataset	Electric Vehicle Dataset (CSV format)
🧠 Key Features

✅ Reads and validates CSV file before importing
✅ Cleans and sanitizes column names for database compatibility
✅ Creates MySQL table automatically if it doesn’t exist
✅ Inserts all dataset records into MySQL using dynamic queries
✅ Runs 100+ analytical SQL queries to explore:

Total EV count and growth

Vehicle distribution by make, model, and city

Range and price comparison (BEV vs PHEV)

Manufacturer market share

Top performing cities, states, and models

Range and MSRP trend analysis

Clean fuel eligibility impact on price and range

🧩 Project Workflow
1️⃣ Import and Clean Data
df = pd.read_csv("ev.csv")
df.columns = [col.strip().replace(" ", "_").replace("-", "_") for col in df.columns]

2️⃣ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="my_sql_project"
)

3️⃣ Create and Load Table
create_table_query = f"CREATE TABLE IF NOT EXISTS ev_data (...columns...)"
cursor.execute(create_table_query)

4️⃣ Run Analytical Queries

Examples:

# Total EVs
query = "SELECT COUNT(*) AS total_vehicles FROM ev_data;"
# Top 5 EV Manufacturers
query = "SELECT Make, COUNT(*) AS total FROM ev_data GROUP BY Make ORDER BY total DESC LIMIT 5;"
# Average Range
query = "SELECT ROUND(AVG(Electric_Range),2) AS avg_range FROM ev_data;"

📊 Sample Insights

Top Manufacturer: Tesla dominates EV registrations.

Average EV Range: 200+ miles.

Growth: Continuous rise in new EV models after 2020.

Price Trends: BEVs generally have higher MSRP than PHEVs.

State Analysis: Certain states lead in EV adoption and clean fuel eligibility.

🧮 SQL Query Categories

📈 Aggregation & Grouping (COUNT, AVG, SUM)

🧩 Window Functions (RANK, LAG, OVER)

🔁 Year-over-Year Growth Analysis

⚡ Range & Price Comparisons

🏷️ Market Share & Eligibility Insights

🏆 Top/Bottom Ranking by City, Model, Make

📁 Folder Structure
├── mysql project.py
├── ev.csv
├── README.md
└── requirements.txt

💡 Future Improvements

Add visual dashboards using Power BI / Tableau.

Integrate with Flask or Streamlit for web-based interaction.

Automate ETL pipeline for live EV datasets.

Apply statistical correlation and machine learning for predictive insights.

📚 Learning Outcomes

Hands-on experience with Python-MySQL integration.

Advanced SQL data analysis and window functions.

Building end-to-end data pipelines.

Real-world application of data-driven decision making.

👨‍💻 Author

Priyanshu Tiwari
🎓 MBA in Finance & IT | Aspiring Financial Analyst
📍 Greater Noida, India
💼 Passionate about Data Analytics, Finance, and Automation
📧 LinkedIn https://www.linkedin.com/in/priyanshu-tiwari-b61938228?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app
 | GitHub https://share.google/xjzwIgvDQCW01SPvx
