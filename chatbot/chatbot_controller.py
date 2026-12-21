
from utils.nlp_preprocessing import preprocess_user_query
from utils.intent_classification import extract_intent
from database.connection import get_db_connection

from utils.entity_extraction import (
    extract_account_entities,
    extract_budget_entities,
    extract_category_expense_entities,
    extract_balance_entities,
    extract_bill_entities,
    extract_transaction_entities,
    extract_financial_goal_entities,
    extract_recent_transaction_entities,
    extract_total_income_entities,
    extract_savings_entities,
    extract_user_profile_entities,
)

from utils.sql_query_builder import (
    build_account_sql,
    build_budget_sql,
    build_category_sql,
    build_balance_sql,
    build_bill_sql,
    build_transaction_sql,
    build_financial_goal_sql,
    build_recent_transaction_sql,
    build_total_income_sql,
    build_total_savings_sql,
    build_user_profile_sql,
   
)

from utils.response_genrator import (
    generate_account_response,
    generate_budget_response,
    generate_category_response,
    generate_balance_response,
    generate_bill_response,
    generate_transaction_response,
    generate_financial_goal_response,
    generate_recent_transaction_response,
    generate_total_income_response,
    generate_total_savings_response,
    generate_user_profile_response,
    generate_conversation_response,
    

)

# Execute SQL query

def execute_sql_query(sql, params):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(sql, params)
        result = cursor.fetchall()

        return result

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# Account query handler


def handle_account_query(user_query,intent, authenticated_user_id):

    entities = extract_account_entities(user_query, intent)

    sql, params = build_account_sql(
        entities,
        intent,
        authenticated_user_id
    )

    result = execute_sql_query(sql, params)

    response = generate_account_response(
        result,
        entities,
        intent
    )

    return {
        "response": response,
        "entities": entities
    }


#  Budget query handler

def handle_budget_query( user_query, intent, authenticated_user_id):

    entities = extract_budget_entities(user_query, intent)
    
    sql, params = build_budget_sql(
        entities,
        intent,
        authenticated_user_id
    )

    result = execute_sql_query(sql, params)

    response = generate_budget_response(
        result,
        entities,
        intent
    )
    
    return {
        "response": response,
        "entities": entities
    }
    

# Category query handler

def handle_category_query(
    user_query,
    intent,
    authenticated_user_id
):

    entities = extract_category_expense_entities(
        user_query,
        intent
    )

    sql, params = build_category_sql(
        entities,
        intent,
        authenticated_user_id
    )

    result = execute_sql_query(sql, params)

    response = generate_category_response(
        result,
        entities,
        intent
    )

    return {
        "response": response,
        "entities": entities
    }


# Balance query handler

def handle_balance_query(user_query, intent, authenticated_user_id):

    entities = extract_balance_entities(user_query, intent)
    
    sql, params = build_balance_sql(
        entities,
        intent,
        authenticated_user_id
    )
    
    result = execute_sql_query(sql, params)

    response = generate_balance_response(
        result,
        entities,
        intent
    )
    
    return {
        "response": response,
        "entities": entities
    }
      
    
# bills query handler

def handle_bills_query(user_query, intent, authenticated_user_id):

    entities = extract_bill_entities(user_query, intent)
    print("debug entities:", entities)
    
    sql, params = build_bill_sql(
        entities,
        authenticated_user_id
    )
    print("debug sql:", sql)
    print("debug params:", params)
    
    result = execute_sql_query(sql, params)
    print("debug result:", result)
    response = generate_bill_response(
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }


# Transactions query handler

def handle_transaction_query(
    user_query,
    intent,
    authenticated_user_id
):

    entities = extract_transaction_entities(
        user_query,
        intent
    )

    sql, params = build_transaction_sql(
        entities,
        authenticated_user_id
    )

    result = execute_sql_query(sql, params)

    response = generate_transaction_response(
        result,
        entities
    )

    return {
        "response": response,
        "entities": entities
    }


# 8. Financial goals query handler

def handle_financial_goals_query(
    user_query,
    authenticated_user_id
        
):

    entities = extract_financial_goal_entities(user_query)

    sql, params = build_financial_goal_sql(
        entities,
        authenticated_user_id
    )
   
    result = execute_sql_query(sql, params)
   
    response = generate_financial_goal_response(
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }
    
    
def financial_goals_handler(user_query, intent, authenticated_user_id):
    
    return handle_financial_goals_query(
        user_query,
        authenticated_user_id
        )


# Recent transaction query handler

def handle_recent_transaction_query(
    user_query,
    authenticated_user_id
        
):

    entities = extract_recent_transaction_entities(user_query)
    
    sql, params = build_recent_transaction_sql (
        entities,
        authenticated_user_id
    )
    
    result = execute_sql_query(sql, params)
    
    response = generate_recent_transaction_response (
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }
    
    
def recent_transaction_handler(user_query, intent, authenticated_user_id):
    
    return handle_recent_transaction_query(
        user_query,
        authenticated_user_id
        )


# Income query handler

def handle_income_query(
    user_query,
    authenticated_user_id
        
):

    entities = extract_total_income_entities(user_query)
    
    sql, params = build_total_income_sql (
        entities,
        authenticated_user_id
    )
    
    result = execute_sql_query(sql, params)
    
    response = generate_total_income_response(
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }
    
    
def income_handler(user_query, intent, authenticated_user_id):
    
    return handle_income_query(
        user_query,
        authenticated_user_id
        )


# Saving query handler

def handle_saving_query(
    user_query,
    authenticated_user_id
        
):

    entities = extract_savings_entities(user_query)
    
    sql, params = build_total_savings_sql(
        entities,
        authenticated_user_id
    )
    
    result = execute_sql_query(sql, params)
    
    response = generate_total_savings_response(
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }
    
    
def saving_handler(user_query, intent, authenticated_user_id):
    
    return handle_saving_query(
        user_query,
        authenticated_user_id
        )


# personal information query handler

def handle_personal_info_query(
    user_query,
    authenticated_user_id
        
):

    entities = extract_user_profile_entities(user_query)
    
    sql, params = build_user_profile_sql(
        entities,
        authenticated_user_id
    )
    
    result = execute_sql_query(sql, params)
    
    response = generate_user_profile_response(
        result,
        entities
    )
    
    return {
        "response": response,
        "entities": entities
    }
    
    
def personal_info_handler(user_query, intent, authenticated_user_id):
    
    return handle_personal_info_query(
        user_query,
        authenticated_user_id
        )


# conversation query handler

def handle_conversation_query(intent):
    response = generate_conversation_response(intent)

    return {
        "response": response,
    }

    
def conversation_handler(user_query, intent, authenticated_user_id):
    
    return handle_conversation_query(intent)



# Intent handler registry


INTENT_HANDLERS = {
    # Account intents
    "account_type": handle_account_query,
    "account_name": handle_account_query,
    "list_accounts": handle_account_query,

    # # Category intents
    "category_expense": handle_category_query,
    "category_expense_transcation": handle_category_query,
    "spending_by_category": handle_category_query,
    "yearly_category_expense": handle_category_query,

    # # Budget intents
    "check_budget": handle_budget_query,
    "budget_remaining": handle_budget_query,
    "total_budget": handle_budget_query,

    # # Balance intent
    "check_balance" : handle_balance_query,
    "total_balance" : handle_balance_query,

    # # Bills intent
    "check_bills" : handle_bills_query,

    # # Transaction intent
    "check_transaction_transaction_filters": handle_transaction_query,
    "monthly_comparison_transcation": handle_transaction_query,
    "total_expense_transcation": handle_transaction_query,

    # # Financial_goals intent
    "financial_goals" : financial_goals_handler,

    # # Recent transaction intent
    "recent_transactions" : recent_transaction_handler,

    # # Income intent
    "total_income" : income_handler,

    # # Saving intent
    "total_savings" : saving_handler,

    # # Personal information
    "user_profile" : personal_info_handler,

    # # Conversation intents
    "greeting": conversation_handler,
    "goodbye": conversation_handler,
    "thanks": conversation_handler,
    "bot_identity": conversation_handler,
    "bot_capabilities": conversation_handler,
    "bot_status": conversation_handler,
    "general_conversation": conversation_handler

}


# Main chatbot controller


import traceback

def process_user_query(user_query, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError(
            "A valid authenticated user ID is required."
        )

    if not isinstance(user_query, str) or not user_query.strip():
        return {
            "success": False,
            "intent": None,
            "entities": {},
            "response": "Please enter a valid question."
        }

    intent = None
    entities = {}

    try:
        # Preprocess user query
        clean_query = preprocess_user_query(user_query)

        # Predict intent
        intent_result = extract_intent(clean_query)

        # Handle different intent classifier outputs
        if isinstance(intent_result, dict):
            intent = intent_result.get("intent")

        elif isinstance(intent_result, str):
            intent = intent_result

        else:
            raise TypeError(
                "extract_intent() must return a dictionary or string. "
                f"Received: {type(intent_result).__name__}"
            )

        if not intent:
            return {
                "success": False,
                "intent": None,
                "entities": {},
                "response": (
                    "I couldn't identify your question. "
                    "Please try rephrasing it."
                )
            }

        # Find intent handler
        handler = INTENT_HANDLERS.get(intent)

        if handler is None:
            return {
                "success": False,
                "intent": intent,
                "entities": {},
                "response": (
                    "I'm FinBot, your personal banking assistant. "
                    "I can help with bank accounts, balances, transactions, "
                    "budgets, bills, income, savings, and financial goals. "
                    "Please try asking a question about one of these topics."
                )
            }

        # Execute intent handler
        handler_result = handler(
            clean_query,
            intent,
            authenticated_user_id
        )

        # Validate handler output
        if not isinstance(handler_result, dict):
            raise TypeError(
                "Intent handler must return a dictionary. "
                f"Received: {type(handler_result).__name__}"
            )

        entities = handler_result.get("entities", {})

        if not isinstance(entities, dict):
            raise TypeError(
                "Handler entities must be a dictionary."
            )

        response = handler_result.get(
            "response",
            "I couldn't generate a response."
        )

        # Return result
        return {
            "success": True,
            "intent": intent,
            "entities": entities,
            "response": response
        }

    except ValueError as error:
        print(f"Validation error: {error}")

        return {
            "success": False,
            "intent": intent,
            "entities": entities,
            "response": str(error)
        }

    except Exception as error:
        print(
            f"Chatbot error: "
            f"{type(error).__name__}: {error}"
        )

        traceback.print_exc()

        return {
            "success": False,
            "intent": intent,
            "entities": entities,
            "response": (
                "Sorry, I couldn't process your request. "
                "Please check the terminal for details."
            )
        }


# Run chatbot interactively

if __name__ == "__main__":

    authenticated_user_id = 95

    while True:
        query = input(
            "\nWhat can I help you with? "
            "(type 'exit' to quit)\nYou: "
        )

        if query.strip().lower() in {"exit", "quit"}:
            print("Chatbot: Goodbye!")
            break

        result = process_user_query(
            query,
            authenticated_user_id
        )

        print("Intent:", result["intent"])
        print("Entities:", result["entities"])
        print("Chatbot:", result["response"])


