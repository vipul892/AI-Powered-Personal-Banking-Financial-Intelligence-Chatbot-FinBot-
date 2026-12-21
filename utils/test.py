from utils.intent_classification import extract_intent
from utils.entity_extraction import extract_personal_info_entities
from database.connection import get_db_connection
from utils.sql_query_builder import build_personal_info_sql
from utils.response_genrator import generate_personal_info_response


text = "goodbye"

intent_predict = extract_intent(text)

intent = intent_predict['intent']
print(intent)

entities = extract_personal_info_entities(text)

print(entities)

#---------------------------------------------------------------------------------------------

def execute_sql_query(sql, params):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        return rows

    finally:
        cursor.close()
        connection.close()

#--------------------------------------------------------------------

authenticated_user_id = 10

sql, params = build_personal_info_sql(
    entities,
    authenticated_user_id
)

print("SQL parameters:", params)

result = execute_sql_query(sql, params)

print("Matching transactions:", len(result))


# ----------------------------------------------------------

response = generate_personal_info_response(result,entities)

print(response)

