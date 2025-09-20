from .structures import Node
from .preprocessor import preprocess

def build_index(corpus_path):
    """Builds an inverted index from the corpus file."""
    inverted_index = {}
    doc_info = {}
    total_docs = 0

    # First Pass: Populate index and get term frequencies
    with open(corpus_path, 'r') as f:
        for line in f:
            total_docs += 1
            parts = line.strip().split(None, 1)
            doc_id = int(parts[0])
            text = parts[1]
            
            tokens = preprocess(text)
            doc_info[doc_id] = {'total_tokens': len(tokens), 'term_freq': {}}

            for token in tokens:
                doc_info[doc_id]['term_freq'][token] = doc_info[doc_id]['term_freq'].get(token, 0) + 1
                
                if token not in inverted_index:
                    inverted_index[token] = Node(doc_id)
                else:
                    current = inverted_index[token]
                    while current.next and current.next.doc_id < doc_id:
                        current = current.next
                    if current.doc_id != doc_id:
                        new_node = Node(doc_id)
                        new_node.next = current.next
                        current.next = new_node

    # Second Pass: Calculate TF-IDF scores
    for term, head_node in inverted_index.items():
        postings_list_len = 0
        current = head_node
        while current:
            postings_list_len += 1
            current = current.next
        
        idf = total_docs / postings_list_len
        
        current = head_node
        while current:
            doc_id = current.doc_id
            tf = doc_info[doc_id]['term_freq'][term] / doc_info[doc_id]['total_tokens']
            current.tf_idf = tf * idf
            current = current.next
            
    return inverted_index
