from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain


import argparse

parser = argparse.ArgumentParser(description="Generate code using OpenAI's GPT model.")
parser.add_argument("--langage", help="The programming language to generate code for.", default="python")
parser.add_argument("--task", help="The task to perform.", default="return a list of numbers")

args = parser.parse_args()

load_dotenv()


llm = ChatOpenAI(
    model = "gpt-6-luna",
    temperature = 1,
)

code_prompt = PromptTemplate(
    template = "Write a very short {langage} function that will {task}.",
    input_variables = ["langage", "task"],
)

test_prompt = PromptTemplate(
    template = "Write a {langage} test for {code}.",
    input_variables = ["langage", "code"],
)

code_chain = LLMChain(llm=llm, prompt=code_prompt, output_key="code")
test_chain = LLMChain(llm=llm, prompt=test_prompt, output_key="test")

chains = SequentialChain(
    chains=[code_chain, test_chain],
    input_variables=["langage", "task"],
    output_variables=["code", "test"]
)

result = chains({"langage": args.langage, "task": args.task})
print(">>>> Generated Code:")
print(result["code"])
print(">>>> END\n")
print(">>>> Generated Test:")
print(result["test"])