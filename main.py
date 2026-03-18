import os
from pageindex import PageIndexClient


from dotenv import load_dotenv

load_dotenv()

pi_client = PageIndexClient(api_key=os.getenv("PAGE_INDEX_KEY"))

result = pi_client.submit_document("./docs/attention-is-all-you-need.pdf")
doc_id = result["doc_id"]

status = pi_client.get_document(doc_id)["status"]
if status == "completed":
    print("Document processing completed")

    response = pi_client.chat_completions(
        messages=[{"role": "user", "content": "What are the types of attention?"}],
        doc_id=doc_id,
    )

    print(response["choices"][0]["message"]["content"])


def main():
    print("Hello from ragpageindex!")


if __name__ == "__main__":
    main()
