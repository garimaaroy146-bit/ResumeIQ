import pymupdf
from sentence_transformers import SentenceTransformer
import chromadb
def pdf_reader(file_name):
    if file_name.endswith('.pdf'):
        doc=pymupdf.open(filename=file_name)

    else:
        raise ValueError('Enter a file with extension .pdf')
    content=""
    for pno in range(doc.page_count):
        page=doc.load_page(pno)
        content+=page.get_text()
    
    return content



def text_splitter(text):
    chunk_size = 1000
    overlap = 200
    chunk_index = 0
    chunks = []

# Loop until the starting index passes the end of the text
    while chunk_index < len(text):
    # Slice the text segment
        segment = text[chunk_index : (chunk_index + chunk_size)]
    
    # Append the segment into your list
        chunks.append(segment)
    
    # Advance the index by the effective step size
        chunk_index += (chunk_size - overlap)

    return chunks    


def vector_creation(chunks):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    vectors=model.encode(chunks)

    return vectors


              
text = pdf_reader("Garimaa_Resume.pdf")
chunks = text_splitter(text)
print(type(chunks))
print(len(chunks))
print(chunks[0])
embeddings=vector_creation(chunks)
print(type(embeddings))
print(embeddings.shape)

def create_vector_db(vectors,chunks):

    client=chromadb.PersistentClient('./database')
    my_collection=client.get_or_create_collection(name='my_collection')
    my_collection.add(ids=[f"id{count+1}" for count in range(len(chunks))],embeddings=vectors,documents=chunks)
    
    return my_collection

def fetch(collection,query):
    return collection.query(query_embeddings=vector_creation([query]))

