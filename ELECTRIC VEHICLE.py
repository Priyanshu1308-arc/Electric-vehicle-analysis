import mysql.connector
import pandas as pd
import os

# --- CONFIG ---
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "21272013"
DB_NAME = "my_sql_project"
CSV_FILE = r"C:\Users\Priyanshu Tiwari\ev.csv"
TABLE_NAME = "ev_data"

# --- CHECK CSV FILE ---
if not os.path.exists(CSV_FILE):
    print(f"CSV file not found: {CSV_FILE}")
    exit()

# --- READ CSV ---
df = pd.read_csv(CSV_FILE)
print("CSV loaded successfully!")
print(df.head())       # first 5 rows
print(df.tail())       # last 5 rows
print(df.sample())     # random row

# --- SHOW FULL DATA (all columns) ---
# pd.set_option('display.max_columns', None)
# pd.set_option('display.max_rows', None)  # careful with very large CSVs
print(df)

# --- SANITIZE COLUMN NAMES ---
df.columns = [
    col.strip().replace(" ", "_").replace("(", "").replace(")", "").replace("-", "_")
    for col in df.columns
]
print("Sanitized column names:", df.columns)

# --- CONNECT TO MYSQL ---
try:
    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=3306
    )
    cursor = conn.cursor()
    print("Connected to MySQL successfully!")
except mysql.connector.Error as err:
    print(f"Error connecting to MySQL: {err}")
    exit()

# --- CREATE TABLE (if not exists) ---
columns = ", ".join([f"{col} VARCHAR(255)" for col in df.columns])
create_table_query = f"CREATE TABLE IF NOT EXISTS {TABLE_NAME} ({columns})"
cursor.execute(create_table_query)
print(f"Table '{TABLE_NAME}' created (or already exists).")

# --- INSERT CSV DATA INTO TABLE ---
for _, row in df.iterrows():
    # Convert NaN to None for MySQL
    row_values = [None if pd.isna(x) else x for x in row]
    placeholders = ", ".join(["%s"] * len(row_values))
    insert_query = f"INSERT INTO {TABLE_NAME} VALUES ({placeholders})"
    cursor.execute(insert_query, tuple(row_values))

conn.commit()
print("CSV data inserted into MySQL successfully!")

# --- FETCH DATA INTO PANDAS ---
# All rows, all columns
df_mysql = pd.read_sql_query(f"SELECT * FROM {TABLE_NAME}", conn)
print("Data from MySQL table:")
print(df_mysql)

# --- EXAMPLE ANALYSIS QUERIES ---

# 1️⃣ Count total rows
query_count = f"SELECT COUNT(*) AS total_rows FROM {TABLE_NAME}"
df_count = pd.read_sql_query(query_count, conn)
print("\nTotal rows in table:")
print(df_count)

# 2️⃣ Count vehicles per County
query_county = f"""
SELECT County, COUNT(*) AS vehicle_count
FROM {TABLE_NAME}
GROUP BY County
ORDER BY vehicle_count DESC
"""
df_county = pd.read_sql_query(query_county, conn)
print("\nVehicle count per County:")
print(df_county)

# 3️⃣ Vehicles in a specific City (example: Seattle)
query_city = f"SELECT * FROM {TABLE_NAME} WHERE City='Seattle'"
df_city = pd.read_sql_query(query_city, conn)
print("\nVehicles in Seattle:")
print(df_city)

query = """
SELECT * FROM ev_data
WHERE State = 'WA' AND City = 'Seattle'
"""
df = pd.read_sql_query(query, conn)
print(df)

# 5. Minimum Range find karo
query = """
SELECT MIN(electric_Range) FROM ev_data
"""
df = pd.read_sql_query(query, conn)
print(df)

# 6. Average range find karo
query = """
SELECT AVG(Electric_range) FROM ev_data
"""
df = pd.read_sql_query(query, conn)
print(df)

# 1️⃣ Total number of electric vehicles
query = """
SELECT COUNT(*) AS total_vehicles FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 2️⃣ Total number of distinct car manufacturers
query = """
SELECT COUNT(DISTINCT Make) AS total_makes FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 3️⃣ List all unique car manufacturers
query = """
SELECT DISTINCT Make FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 4️⃣ Count of vehicles for each make
query = """
SELECT Make, COUNT(*) AS vehicle_count FROM ev_data GROUP BY Make;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 5️⃣ Top 10 makes by vehicle count
query = """
SELECT Make, COUNT(*) AS total FROM ev_data
GROUP BY Make ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 6️⃣ Average electric range of all vehicles
query = """
SELECT ROUND(AVG(Electric_Range), 2) AS avg_range FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 7️⃣ Minimum and maximum electric range
query = """
SELECT MIN(Electric_Range) AS min_range, MAX(Electric_Range) AS max_range FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 8️⃣ Average base MSRP
query = """
SELECT ROUND(AVG(Base_MSRP), 2) AS avg_price FROM ev_data WHERE Base_MSRP > 0;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 9️⃣ Count of electric vehicle types
query = """
SELECT Electric_Vehicle_Type, COUNT(*) AS total FROM ev_data GROUP BY Electric_Vehicle_Type;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 🔟 Top 5 cities with most electric vehicles
query = """
SELECT City, COUNT(*) AS total FROM ev_data GROUP BY City ORDER BY total DESC LIMIT 5;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 11️⃣ Count by state
query = """
SELECT State, COUNT(*) AS total FROM ev_data GROUP BY State ORDER BY total DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 14️⃣ Latest model year
query = """
SELECT MAX(Model_Year) AS latest_model_year FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 15️⃣ Oldest model year
query = """
SELECT MIN(Model_Year) AS oldest_model_year FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 16️⃣ Count by model year
query = """
SELECT Model_Year, COUNT(*) AS total FROM ev_data GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 17️⃣ Average electric range by model year
query = """
SELECT Model_Year, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 18️⃣ Total vehicles per county
query = """
SELECT County, COUNT(*) AS total FROM ev_data GROUP BY County ORDER BY total DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 19️⃣ Count distinct models
query = """
SELECT COUNT(DISTINCT Model) AS total_models FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 20️⃣ Top 5 models
query = """
SELECT Model, COUNT(*) AS total FROM ev_data
GROUP BY Model ORDER BY total DESC LIMIT 5;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 21️⃣ Average MSRP by make
query = """
SELECT Make, ROUND(AVG(Base_MSRP),2) AS avg_price FROM ev_data
WHERE Base_MSRP > 0 GROUP BY Make ORDER BY avg_price DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 22️⃣ Average range by make
query = """
SELECT Make, ROUND(AVG(Electric_Range),2) AS avg_range FROM ev_data
GROUP BY Make ORDER BY avg_range DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 23️⃣ Count of vehicles with range > 200
query = """
SELECT COUNT(*) AS high_range_vehicles FROM ev_data WHERE Electric_Range > 200;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 24️⃣ Average range for BEV only
query = """
SELECT ROUND(AVG(Electric_Range),2) AS bev_avg_range
FROM ev_data WHERE Electric_Vehicle_Type LIKE '%BEV%';
"""
df = pd.read_sql_query(query, conn)
print(df)

# 25️⃣ Average range for PHEV only
query = """
SELECT ROUND(AVG(Electric_Range),2) AS phev_avg_range
FROM ev_data WHERE Electric_Vehicle_Type LIKE '%PHEV%';
"""
df = pd.read_sql_query(query, conn)
print(df)

# 26️⃣ Most common CAFV eligibility type
query = """
SELECT Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility, COUNT(*) AS total
FROM ev_data GROUP BY Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility
ORDER BY total DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 27️⃣ Top 5 utilities with most vehicles
query = """
SELECT Electric_Utility, COUNT(*) AS total FROM ev_data
GROUP BY Electric_Utility ORDER BY total DESC LIMIT 5;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 28️⃣ Vehicles per legislative district
query = """
SELECT Legislative_District, COUNT(*) AS total FROM ev_data
GROUP BY Legislative_District ORDER BY total DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 29️⃣ Count vehicles per postal code
query = """
SELECT Postal_Code, COUNT(*) AS total FROM ev_data GROUP BY Postal_Code ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 30️⃣ Number of Tesla vehicles
query = """
SELECT COUNT(*) AS tesla_count FROM ev_data WHERE Make = 'TESLA';
"""
df = pd.read_sql_query(query, conn)
print(df)

# 31️⃣ Vehicles launched after 2020
query = """
SELECT COUNT(*) AS recent_models FROM ev_data WHERE Model_Year > 2020;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 32️⃣ Vehicles with electric range below 100
query = """
SELECT COUNT(*) AS low_range FROM ev_data WHERE Electric_Range < 100;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 33️⃣ Top 10 models with highest average range
query = """
SELECT Model, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Model ORDER BY avg_range DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 34️⃣ Top 10 cities with highest average range
query = """
SELECT City, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY City ORDER BY avg_range DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 35️⃣ Vehicles with missing MSRP
query = """
SELECT COUNT(*) AS missing_price FROM ev_data WHERE Base_MSRP = 0 OR Base_MSRP IS NULL;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 36️⃣ Most common city for Tesla owners
query = """
SELECT City, COUNT(*) AS total FROM ev_data
WHERE Make = 'TESLA' GROUP BY City ORDER BY total DESC LIMIT 1;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 37️⃣ Average range of Tesla cars by model year
query = """
SELECT Model_Year, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data WHERE Make = 'TESLA'
GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 38️⃣ Number of unique electric utilities
query = """
SELECT COUNT(DISTINCT Electric_Utility) AS total_utilities FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 39️⃣ Vehicles per utility provider (Top 10)
query = """
SELECT Electric_Utility, COUNT(*) AS total FROM ev_data
GROUP BY Electric_Utility ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 40️⃣ Average MSRP by year for vehicles with known price
query = """
SELECT Model_Year, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data WHERE Base_MSRP > 0 GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 41️⃣ Top 10 models by vehicle count
query = """
SELECT Model, COUNT(*) AS total FROM ev_data GROUP BY Model ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 42️⃣ Compare BEV and PHEV average ranges
query = """
SELECT Electric_Vehicle_Type, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Electric_Vehicle_Type;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 43️⃣ Vehicles per make and type
query = """
SELECT Make, Electric_Vehicle_Type, COUNT(*) AS total
FROM ev_data GROUP BY Make, Electric_Vehicle_Type ORDER BY total DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 44️⃣ Vehicles with range greater than 250 miles
query = """
SELECT COUNT(*) AS long_range_vehicles FROM ev_data WHERE Electric_Range > 250;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 45️⃣ Distinct counties in the dataset
query = """
SELECT COUNT(DISTINCT County) AS total_counties FROM ev_data;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 46️⃣ Vehicles per CAFV eligibility status
query = """
SELECT Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility, COUNT(*) AS total
FROM ev_data GROUP BY Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 47️⃣ Average range by county
query = """
SELECT County, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY County ORDER BY avg_range DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 48️⃣ Average MSRP by county
query = """
SELECT County, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data WHERE Base_MSRP > 0
GROUP BY County ORDER BY avg_price DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 49️⃣ Vehicles from each year with range > 200
query = """
SELECT Model_Year, COUNT(*) AS total FROM ev_data
WHERE Electric_Range > 200 GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 50️⃣ Count of BEV vehicles per city
query = """
SELECT City, COUNT(*) AS total FROM ev_data
WHERE Electric_Vehicle_Type LIKE '%BEV%'
GROUP BY City ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 51️⃣ Count of PHEV vehicles per city
query = """
SELECT City, COUNT(*) AS total FROM ev_data
WHERE Electric_Vehicle_Type LIKE '%PHEV%'
GROUP BY City ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 52️⃣ Average range of BEV vs PHEV per year
query = """
SELECT Model_Year, Electric_Vehicle_Type, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Model_Year, Electric_Vehicle_Type ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 53️⃣ Vehicle count for each postal code (Top 5)
query = """
SELECT Postal_Code, COUNT(*) AS total FROM ev_data
GROUP BY Postal_Code ORDER BY total DESC LIMIT 5;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 54️⃣ Average MSRP by electric vehicle type
query = """
SELECT Electric_Vehicle_Type, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data WHERE Base_MSRP > 0 GROUP BY Electric_Vehicle_Type;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 55️⃣ Count of models by make
query = """
SELECT Make, COUNT(DISTINCT Model) AS model_count FROM ev_data GROUP BY Make ORDER BY model_count DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 56️⃣ Top 10 makes with the highest average MSRP
query = """
SELECT Make, ROUND(AVG(Base_MSRP),2) AS avg_price FROM ev_data
WHERE Base_MSRP > 0 GROUP BY Make ORDER BY avg_price DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 57️⃣ Count of vehicles per legislative district (top 10)
query = """
SELECT Legislative_District, COUNT(*) AS total FROM ev_data
GROUP BY Legislative_District ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 58️⃣ Cities with the most eligible clean fuel vehicles
query = """
SELECT City, COUNT(*) AS total FROM ev_data
WHERE Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility LIKE '%Eligible%'
GROUP BY City ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 59️⃣ Average range for Tesla vs Nissan
query = """
SELECT Make, ROUND(AVG(Electric_Range),2) AS avg_range FROM ev_data
WHERE Make IN ('TESLA','NISSAN') GROUP BY Make;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 60️⃣ Most recent Tesla model year
query = """
SELECT MAX(Model_Year) AS latest_tesla FROM ev_data WHERE Make = 'TESLA';
"""
df = pd.read_sql_query(query, conn)
print(df)

# 61️⃣ Total vehicles per make and year
query = """
SELECT Make, Model_Year, COUNT(*) AS total FROM ev_data GROUP BY Make, Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 62️⃣ Vehicles with MSRP > 100000
query = """
SELECT COUNT(*) AS luxury_ev FROM ev_data WHERE Base_MSRP > 100000;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 63️⃣ Most expensive vehicle make
query = """
SELECT Make, MAX(Base_MSRP) AS max_price FROM ev_data WHERE Base_MSRP > 0 GROUP BY Make ORDER BY max_price DESC LIMIT 1;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 64️⃣ Average MSRP per CAFV eligibility status
query = """
SELECT Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data WHERE Base_MSRP > 0 GROUP BY Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 65️⃣ Vehicles with range between 100 and 200
query = """
SELECT COUNT(*) AS mid_range FROM ev_data WHERE Electric_Range BETWEEN 100 AND 200;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 66️⃣ Total vehicles grouped by make and city
query = """
SELECT Make, City, COUNT(*) AS total FROM ev_data GROUP BY Make, City ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 67️⃣ Vehicles per state sorted by range average
query = """
SELECT State, ROUND(AVG(Electric_Range),2) AS avg_range FROM ev_data GROUP BY State ORDER BY avg_range DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 68️⃣ Vehicles from cities starting with 'S'
query = """
SELECT COUNT(*) AS s_cities FROM ev_data WHERE City LIKE 'S%';
"""
df = pd.read_sql_query(query, conn)
print(df)

# 69️⃣ Total vehicles for each census tract
query = """
SELECT `2020_Census_Tract`, COUNT(*) AS total FROM ev_data GROUP BY `2020_Census_Tract` ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 70️⃣ Average range and price correlation summary (aggregate level)
query = """
SELECT ROUND(AVG(Electric_Range),2) AS avg_range, ROUND(AVG(Base_MSRP),2) AS avg_price FROM ev_data WHERE Base_MSRP > 0;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 71️⃣ Rank makes by total number of vehicles
query = """
SELECT Make, COUNT(*) AS total,
RANK() OVER (ORDER BY COUNT(*) DESC) AS rank_position
FROM ev_data GROUP BY Make;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 72️⃣ Rank cities by average electric range
query = """
SELECT City, ROUND(AVG(Electric_Range),2) AS avg_range,
RANK() OVER (ORDER BY AVG(Electric_Range) DESC) AS range_rank
FROM ev_data GROUP BY City;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 73️⃣ Top 5 vehicles with highest MSRP per make
query = """
SELECT Make, Model, Base_MSRP,
ROW_NUMBER() OVER (PARTITION BY Make ORDER BY Base_MSRP DESC) AS rnk
FROM ev_data WHERE Base_MSRP > 0
HAVING rnk <= 5;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 74️⃣ Calculate difference between max and min electric range for each make
query = """
SELECT Make, MAX(Electric_Range) - MIN(Electric_Range) AS range_difference
FROM ev_data GROUP BY Make ORDER BY range_difference DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 75️⃣ Year-over-year growth in vehicle count
query = """
SELECT Model_Year,
COUNT(*) AS total,
LAG(COUNT(*)) OVER (ORDER BY Model_Year) AS prev_year_total,
COUNT(*) - LAG(COUNT(*)) OVER (ORDER BY Model_Year) AS growth
FROM ev_data GROUP BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 76️⃣ Compare average MSRP change by model year
query = """
SELECT Model_Year,
ROUND(AVG(Base_MSRP),2) AS avg_price,
LAG(ROUND(AVG(Base_MSRP),2)) OVER (ORDER BY Model_Year) AS prev_year_price,
ROUND(AVG(Base_MSRP),2) - LAG(ROUND(AVG(Base_MSRP),2)) OVER (ORDER BY Model_Year) AS price_change
FROM ev_data GROUP BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 77️⃣ Find makes whose average range increased year over year
query = """
SELECT Make, Model_Year, ROUND(AVG(Electric_Range),2) AS avg_range,
LAG(ROUND(AVG(Electric_Range),2)) OVER (PARTITION BY Make ORDER BY Model_Year) AS prev_year_range
FROM ev_data GROUP BY Make, Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 78️⃣ Correlation-style: compare average range and MSRP by make
query = """
SELECT Make,
ROUND(AVG(Electric_Range),2) AS avg_range,
ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data GROUP BY Make ORDER BY avg_price DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 79️⃣ Find top 3 states contributing most to EV adoption
query = """
SELECT State, COUNT(*) AS total,
ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ev_data),2) AS percentage
FROM ev_data GROUP BY State ORDER BY total DESC LIMIT 3;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 80️⃣ Rank models within each make by range
query = """
SELECT Make, Model, ROUND(AVG(Electric_Range),2) AS avg_range,
RANK() OVER (PARTITION BY Make ORDER BY AVG(Electric_Range) DESC) AS rank_in_make
FROM ev_data GROUP BY Make, Model;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 81️⃣ Top 10 counties with most BEVs
query = """
SELECT County, COUNT(*) AS total FROM ev_data
WHERE Electric_Vehicle_Type LIKE '%BEV%'
GROUP BY County ORDER BY total DESC LIMIT 10;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 82️⃣ Find which make dominates each state
query = """
SELECT State, Make, COUNT(*) AS total,
RANK() OVER (PARTITION BY State ORDER BY COUNT(*) DESC) AS state_rank
FROM ev_data GROUP BY State, Make
HAVING state_rank = 1;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 83️⃣ Moving average of range by model year
query = """
SELECT Model_Year,
ROUND(AVG(Electric_Range),2) AS avg_range,
ROUND(AVG(AVG(Electric_Range)) OVER (ORDER BY Model_Year ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING),2) AS moving_avg_range
FROM ev_data GROUP BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 84️⃣ Models having above-average range of their make
query = """
SELECT Make, Model, Electric_Range FROM ev_data e1
WHERE Electric_Range > (
    SELECT AVG(Electric_Range) FROM ev_data e2 WHERE e2.Make = e1.Make
);
"""
df = pd.read_sql_query(query, conn)
print(df)

# 85️⃣ Average MSRP and range grouped by fuel eligibility
query = """
SELECT Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility,
ROUND(AVG(Base_MSRP),2) AS avg_price,
ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Clean_Alternative_Fuel_Vehicle_(CAFV)_Eligibility;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 86️⃣ Cumulative number of EVs over years
query = """
SELECT Model_Year, COUNT(*) AS yearly_count,
SUM(COUNT(*)) OVER (ORDER BY Model_Year) AS cumulative_total
FROM ev_data GROUP BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 87️⃣ Compare top 3 models in each year by sales count
query = """
SELECT Model_Year, Model, COUNT(*) AS total,
RANK() OVER (PARTITION BY Model_Year ORDER BY COUNT(*) DESC) AS rnk
FROM ev_data GROUP BY Model_Year, Model
HAVING rnk <= 3;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 88️⃣ Find models with maximum range per year
query = """
SELECT Model_Year, Model, MAX(Electric_Range) AS max_range
FROM ev_data GROUP BY Model_Year, Model
ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 89️⃣ Count number of manufacturers introduced after 2020
query = """
SELECT COUNT(DISTINCT Make) AS new_makes FROM ev_data
WHERE Model_Year > 2020;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 90️⃣ Compare BEV and PHEV average range over time
query = """
SELECT Model_Year, Electric_Vehicle_Type, ROUND(AVG(Electric_Range),2) AS avg_range
FROM ev_data GROUP BY Model_Year, Electric_Vehicle_Type ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 91️⃣ Calculate each make's share of total vehicles
query = """
SELECT Make, COUNT(*) AS total,
ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ev_data),2) AS market_share
FROM ev_data GROUP BY Make ORDER BY market_share DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 92️⃣ Find top make in each year based on number of vehicles
query = """
SELECT Model_Year, Make, COUNT(*) AS total,
RANK() OVER (PARTITION BY Model_Year ORDER BY COUNT(*) DESC) AS rnk
FROM ev_data GROUP BY Model_Year, Make HAVING rnk = 1;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 93️⃣ Find total vehicles per decade (2020s, 2010s, etc.)
query = """
SELECT (Model_Year DIV 10) * 10 AS decade, COUNT(*) AS total
FROM ev_data GROUP BY decade ORDER BY decade;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 94️⃣ Average MSRP gap between BEV and PHEV
query = """
SELECT 
(SELECT ROUND(AVG(Base_MSRP),2) FROM ev_data WHERE Electric_Vehicle_Type LIKE '%BEV%') -
(SELECT ROUND(AVG(Base_MSRP),2) FROM ev_data WHERE Electric_Vehicle_Type LIKE '%PHEV%') AS price_difference;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 95️⃣ Top 3 expensive makes overall
query = """
SELECT Make, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data WHERE Base_MSRP > 0
GROUP BY Make ORDER BY avg_price DESC LIMIT 3;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 96️⃣ Find models with largest range gap within same make
query = """
SELECT Make, Model, MAX(Electric_Range) - MIN(Electric_Range) AS range_gap
FROM ev_data GROUP BY Make, Model ORDER BY range_gap DESC;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 97️⃣ Rank utilities by total vehicles served
query = """
SELECT Electric_Utility, COUNT(*) AS total,
RANK() OVER (ORDER BY COUNT(*) DESC) AS utility_rank
FROM ev_data GROUP BY Electric_Utility;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 98️⃣ Average MSRP by top 5 states in EV count
query = """
SELECT State, ROUND(AVG(Base_MSRP),2) AS avg_price
FROM ev_data
WHERE State IN (
    SELECT State FROM ev_data GROUP BY State ORDER BY COUNT(*) DESC LIMIT 5
)
GROUP BY State;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 99️⃣ Yearly ratio of BEV to PHEV
query = """
SELECT Model_Year,
SUM(CASE WHEN Electric_Vehicle_Type LIKE '%BEV%' THEN 1 ELSE 0 END) AS bev_count,
SUM(CASE WHEN Electric_Vehicle_Type LIKE '%PHEV%' THEN 1 ELSE 0 END) AS phev_count,
ROUND(SUM(CASE WHEN Electric_Vehicle_Type LIKE '%BEV%' THEN 1 ELSE 0 END) /
SUM(CASE WHEN Electric_Vehicle_Type LIKE '%PHEV%' THEN 1 ELSE 0 END),2) AS bev_to_phev_ratio
FROM ev_data GROUP BY Model_Year ORDER BY Model_Year;
"""
df = pd.read_sql_query(query, conn)
print(df)

# 100️⃣ Find total EV growth percentage from earliest to latest year
query = """
WITH yearly AS (
    SELECT Model_Year, COUNT(*) AS total FROM ev_data GROUP BY Model_Year
)
SELECT 
MIN(Model_Year) AS start_year,
MAX(Model_Year) AS end_year,
ROUND(((MAX(total) - MIN(total)) / MIN(total)) * 100, 2) AS growth_percent
FROM yearly;
"""
df = pd.read_sql_query(query, conn)
print(df)

