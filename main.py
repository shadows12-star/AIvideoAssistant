from dotenv import load_dotenv
from utils.audio_processor import process_audio
from core.transcriber import transcribe_chunks
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.summarize import summarize, generate_title
from core.transcriber import transcribe
from core.rag_engine import ask_question, build_rag_chain,load_rag_chain

load_dotenv()


def run_pipeline(source:str)->dict:
    print(f"Processing source:{source}"
          )
    chunks=process_audio(source)
    transcript=transcribe_chunks(chunks,translation=False)
    title=generate_title(transcript)
    summary=summarize(transcript)

    action_items=extract_action_items(transcript)
    decisions=extract_key_decisions(transcript)
    
    questions=extract_questions(transcript)
    rag_chain=build_rag_chain(transcript)
    return{

        "title":title,
        "summary":summary,
        "action_items":action_items,
        "decisions":decisions,
        "questions":questions,
        "rag_chain":rag_chain
    }
if __name__ == "__main__":

    source = input("Enter YouTube URL or local file path: ").strip()
    result = run_pipeline(source)

    print("\n" + "=" * 60)
    print(f"📌 Title: {result['title']}")
    print(f"\n📋 Summary:\n{result['summary']}")
    print(f"\n✅ Action Items:\n{result['action_items']}")
    print(f"\n🔑 Key Decisions:\n{result['decisions']}")
    print(f"\n❓ Open Questions:\n{result['questions']}")
    print("=" * 60)

  
    print("\n💬 Chat with your meeting (type 'exit' to quit)\n")
    rag_chain = result["rag_chain"]
    while True:
        question = input("You: ").strip()
        if question.lower() in ["exit", "quit", "q"]:
            print("👋 Goodbye!")
            break
        if not question:
            continue
        answer = ask_question(rag_chain, question)
        print(f"\n🤖 Assistant: {answer}\n")