"""
Azure AI Search Client Query Tool

This script connects to an Azure AI Search index using configuration credentials
loaded from an environment file (`.env`). It allows users to execute interactive
keyword searches, view total document counts, and inspect enriched metadata fields
such as titles, locations, people, and key phrases.
"""

from dotenv import load_dotenv
import os
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient


def main():

    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")

    try:
        # Get config settings
        load_dotenv()
        search_endpoint = os.getenv("SEARCH_ENDPOINT")
        query_key = os.getenv("QUERY_KEY")
        index = os.getenv("INDEX_NAME")

        # [DEBUG] Print configuration setup details
        print(f"[DEBUG] Loaded configuration settings:")
        print(f"[DEBUG] - Endpoint : {search_endpoint}")
        print(f"[DEBUG] - Index    : {index}")
        print(f"[DEBUG] - Key found: {'Yes' if query_key else 'No'}\n")

        # Get a search client
        search_client = SearchClient(
            search_endpoint, index, AzureKeyCredential(query_key)
        )

        # Loop until the user types 'quit'
        while True:
            # Get query text
            query_text = input("Enter a query (or type 'quit' to exit): ")
            if query_text.lower() == "quit":
                break
            if len(query_text) == 0:
                print("Please enter a query.")
                continue

            # Clear the console
            os.system("cls" if os.name == "nt" else "clear")

            # [DEBUG] Log query payload details before executing the search call
            print(f"[DEBUG] Executing search...")
            print(f"[DEBUG] - Query text  : '{query_text}'")
            print(
                f"[DEBUG] - Select fields: ['title', 'locations', 'persons', 'keyPhrases']"
            )
            print(f"[DEBUG] - Order by    : ['title']")

            # Search the index
            found_documents = search_client.search(
                search_text=query_text,
                select=["title", "locations", "persons", "keyPhrases"],
                include_total_count=True,
            )

            # Parse the results
            print(f"\nSearch returned {found_documents.get_count()} documents:")
            for document in found_documents:
                print(f"\nDocument: {document['title']}")

                # [DEBUG] Trace individual fields being parsed
                print(" - Locations:")
                for location in document["locations"]:
                    print(f"   - {location}")
                print(" - People:")
                for person in document["persons"]:
                    print(f"   - {person}")
                print(" - Key phrases:")
                for phrase in document["keyPhrases"]:
                    print(f"   - {phrase}")

    except Exception as ex:
        # [DEBUG] Catch and display any runtime exceptions clearly
        print(f"\n[DEBUG ERROR] An exception occurred during execution:")
        print(ex)


if __name__ == "__main__":
    main()
