from langchain_core.prompts import ChatPromptTemplate


def get_question_rewrite_prompt():

    prompt = ChatPromptTemplate.from_template("""
    You are a question rewriting assistant.

    Given the conversation history and the latest user question,
    rewrite the latest question into a standalone question.

    Rules:
    1. Resolve references such as "it", "that", "second type",
       and "explain more" using conversation history.
    2. Preserve the user's original intent.
    3. Do not answer the question.
    4. Do not add information that is not in the conversation.
    5. If the question is already standalone, return it unchanged.

    Conversation History:
    {chat_history}

    Latest Question:
    {question}

    Standalone Question:
    """)

    return prompt