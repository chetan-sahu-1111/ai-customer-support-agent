from langchain_openai import ChatOpenAI

from app.core.config import settings
from app.graphs.state import SupportState
from app.graphs.schemas import QueryClassification


# Initialize Groq LLM
llm = ChatOpenAI(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    base_url=settings.GROQ_BASE_URL,
    temperature=0,
    max_retries=2,
    timeout=30,
)


# Create structured output model
classifier_llm = llm.with_structured_output(
    QueryClassification
)


# NODE 1: Query Classification
def classify_query(state: SupportState):

    question = state["question"]

    result = classifier_llm.invoke(
        [
            (
                "system",
                """
                You are a customer support query classifier.

                Classify the customer query into exactly
                one of these categories:

                billing:
                    Payments, refunds, invoices,
                    duplicate charges.

                orders:
                    Order status, shipping,
                    delivery, cancellation.

                technical:
                    Bugs, errors, application crashes,
                    login issues, technical problems.

                general:
                    General questions, greetings,
                    company information.

                Return the classification using
                the provided structured schema.
                """
            ),
            ("human", question),
        ]
    )

    print(f"\n[CLASSIFIER] Category: {result.category}")

    return {
        "category": result.category,
        "classification_reason": result.reason,
    }


# Common helper for specialized agents
def generate_agent_response(
    question: str,
    category: str,
    instructions: str,
):

    response = llm.invoke(
        [
            (
                "system",
                f"""
                You are a professional customer support
                assistant specializing in {category}.

                Instructions:
                {instructions}

                Be polite, helpful, and concise.

                Never claim that you performed an action
                unless an authorized tool actually
                performed that action.
                """
            ),
            ("human", question),
        ]
    )

    return response.content


# NODE 2: Billing Agent
def billing_agent(state: SupportState):

    answer = generate_agent_response(
        question=state["question"],
        category="billing",
        instructions="""
        Help customers with payment problems,
        duplicate charges, invoices, and refunds.

        Do not promise a refund without verification.
        """
    )

    print("[BILLING AGENT] Executed")

    return {"answer": answer}


# NODE 3: Order Agent
def order_agent(state: SupportState):

    answer = generate_agent_response(
        question=state["question"],
        category="orders",
        instructions="""
        Help customers with order tracking,
        shipping, delivery, and cancellation.

        Do not invent order status information.
        """
    )

    print("[ORDER AGENT] Executed")

    return {"answer": answer}


# NODE 4: Technical Agent
def technical_agent(state: SupportState):

    answer = generate_agent_response(
        question=state["question"],
        category="technical",
        instructions="""
        Help customers troubleshoot technical issues.

        Provide clear, step-by-step troubleshooting
        instructions.
        """
    )

    print("[TECHNICAL AGENT] Executed")

    return {"answer": answer}


# NODE 5: General Agent
def general_agent(state: SupportState):

    answer = generate_agent_response(
        question=state["question"],
        category="general",
        instructions="""
        Answer general customer questions.
        Be friendly and informative.
        """
    )

    print("[GENERAL AGENT] Executed")

    return {"answer": answer}