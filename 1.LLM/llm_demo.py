from langchain_huggingface  import HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()
llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation"
    )
result=llm.invoke("what is the capital of USA")
print(result)

