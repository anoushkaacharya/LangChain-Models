# from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
# llm=HuggingFacePipeline.from_model_id(
#     model_id="google-t5/t5-small",
#     task="text-generation",
#     pipeline_kwargs=dict(
#         temperature=0.5,
#         max_new_tokens=100
#     )
# )
# model=ChatHuggingFace(llm=llm)
# result=model.invoke("what is the capital of India")
# print(result.content)

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-0.5B-Instruct",
    task="text-generation",
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100,
        do_sample=True
    )
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("what is the capital of India")
print(result.content)
