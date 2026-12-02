
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Initialize the language model
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=1,
)

# Define the chat prompt
prompt = ChatPromptTemplate.from_messages([
    ("human", "{content}")
])

# Build the chain
chain = prompt | llm | StrOutputParser()

# Interactive chat loop
while True:
    content = input(">> ")

    if content.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not content.strip():
        continue

    result = chain.invoke({
        "content": content
    })

    print(f"Assistant: {result}")
