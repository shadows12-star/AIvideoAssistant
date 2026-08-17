from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate, load_prompt
from langchain_core.output_parsers import StrOutputParser

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_core.runnables import RunnablePassthrough,RunnableLambda
import os

def get_llm():
    return ChatMistralAI(model="mistral-small-latest",mistral_api_key=os.getenv("MISTRAL_API_KEY")
                         ,temperature=0.2,max_output_tokens=2048)





def split_transcript(transcript:str) -> list:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=5000,
        chunk_overlap=300,
        length_function=len,
    )
    return text_splitter.split_text(transcript)

def summarize(transcript:str) -> str:
    llm = get_llm()
    map_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Summarize this transcript into a concise summary, highlighting the key points and main ideas. Avoid including unnecessary details or filler content."),
            ("human", "{text}"),

        ]

        )
    map_chain= map_prompt | llm | StrOutputParser()
    chunks=split_transcript(transcript)
    chunk_summaries=[map_chain.invoke(chunk) for chunk in chunks]
    combined_summary="\n".join(chunk_summaries)
    combined_prompt = ChatPromptTemplate.from_messages(

      [
          ("system","You are an expert summarizer.Combine these partial summaries into a single coherent summary, ensuring that the final output is clear, concise, and captures the essence of the original transcript."),
          ("human","{text}"),
      ]
    )
    combined_chain=(
        RunnablePassthrough() | RunnableLambda(lambda x: {"text":x}) | combined_prompt | llm | StrOutputParser()
    )
    return combined_chain.invoke(combined_summary)

def generate_title(transcript:str) -> str:
    llm = get_llm()
    title_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are an expert title generator. Create a concise and engaging title that accurately reflects the content of the provided summary. The title should be attention-grabbing and informative, giving readers a clear idea of what to expect from the content."),
            ("human", "{text}"),
        ]
    )
    title_chain = RunnablePassthrough() | RunnableLambda(lambda x: {"text":x}) | title_prompt | llm | StrOutputParser()
    return title_chain.invoke(transcript[:2000])

