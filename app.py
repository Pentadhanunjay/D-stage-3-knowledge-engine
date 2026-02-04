from search_engine import web_search
from summarizer import summarize
from memory import save, show

def main():
    user_query = input("Ask me anything: ")

    print("Searching the internet...")
    results = web_search(user_query)

    answer = summarize(results)
    save(user_query, answer)

    print("\nFINAL ANSWER:\n")
    print(answer)

    print("\nMEMORY:\n")
    print(show())

if __name__ == "__main__":
    main()
