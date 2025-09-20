from .structures import Node

def _intersect(p1, p2):
    """Helper function to intersect two sorted postings lists."""
    result_head = None
    result_tail = None
    
    while p1 and p2:
        if p1.doc_id == p2.doc_id:
            if result_head is None:
                result_head = Node(p1.doc_id)
                result_tail = result_head
            else:
                result_tail.next = Node(p1.doc_id)
                result_tail = result_tail.next
            p1 = p1.next
            p2 = p2.next
        elif p1.doc_id < p2.doc_id:
            p1 = p1.next
        else:
            p2 = p2.next
    return result_head

def process_and_query(query_terms, index):
    """Processes an AND query and returns a list of matching doc_ids."""
    if not query_terms or not index:
        return []

    # Get all postings lists for the query terms
    postings = [index[term] for term in query_terms if term in index]
    
    if len(postings) != len(query_terms): # One term was not in the index
        return []
    
    # Sort postings by length to optimize intersection
    postings.sort(key=lambda p: _get_list_length(p))

    # Iteratively intersect the lists
    result_list = postings[0]
    for i in range(1, len(postings)):
        result_list = _intersect(result_list, postings[i])
        if not result_list: # Early exit if intersection is empty
            return []

    # Convert linked list to a unique, sorted list of doc_ids
    doc_id_set = set()
    current = result_list
    while current:
        doc_id_set.add(current.doc_id)
        current = current.next
        
    return sorted(list(doc_id_set))

def _get_list_length(head):
    """Helper to find the length of a postings list."""
    length = 0
    current = head
    while current:
        length += 1
        current = current.next
    return length
