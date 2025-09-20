class Node:
    """A node in a postings list."""
    def __init__(self, doc_id, tf_idf=0):
        self.doc_id = doc_id
        self.tf_idf = tf_idf
        self.next = None
