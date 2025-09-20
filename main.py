from src.indexer import build_index
from src.preprocessor import preprocess
from src.query_processor import process_and_query

# Define file paths
corpus_text = 'data/nytimes_corpus.txt'
queries_text = 'data/queries.txt'
inverted_index_text = 'processed/inverted_index.txt'
results_text = 'processed/query_results.txt'

def main():
    """Main function to run the IR system."""
    print("Building inverted index...")
    inverted_index = build_index(corpus_text)
    print("Index built successfully.")
    
    # Write inverted index to file
    with open(inverted_index_text, 'w') as f_out:
        for term, head in sorted(inverted_index.items()):
            postings_str = []
            current = head
            while current:
                postings_str.append(f"(Doc: {current.doc_id}, TF-IDF: {current.tf_idf:.4f})")
                current = current.next
            f_out.write(f"'{term}': -> {' -> '.join(postings_str)}\n")
    print(f"Inverted index saved to {inverted_index_text}")

    # Boolean Query Processing 
    print("\nProcessing queries_text...")
    with open(queries_text, 'r') as f_queries, open(results_text, 'w') as f_results:
        for query in f_queries:
            query = query.strip()
            if not query:
                continue
            

            f_results.write(f"Original Query: {query}\n")
            processed_terms = preprocess(query)
            f_results.write(f"Processed Terms: {processed_terms}\n")

            # Displaying documents for each individual term of query
            for term in processed_terms:
                if term in inverted_index:
                    # Traverse the linked list to get all doc IDs
                    term_docs = []
                    current = inverted_index[term]
                    while current:
                        term_docs.append(current.doc_id)
                        current = current.next
                    f_results.write(f"'{term}' is present in docs: {sorted(list(set(term_docs)))}\n")
                else:
                    f_results.write(f"'{term}' is present in docs: []\n")

            matching_docs = process_and_query(processed_terms, inverted_index)
            f_results.write(f"Matching Docs: {matching_docs}\n\n")

    print(f"Query results saved to {results_text}")


if __name__ == "__main__":
    main()
