from memvid import MemvidEncoder, MemvidRetriever
import os

VIDEO_PATH = "videos/indep.mp4"
INDEX_JSON = "videos/memory_index.json"
INDEX_FAISS = "videos/memory_index.faiss"

encoder = MemvidEncoder()
retriever = None

# Initialize retriever only if BOTH files exist
if os.path.exists(INDEX_JSON) and os.path.exists(INDEX_FAISS):
    retriever = MemvidRetriever(VIDEO_PATH, INDEX_JSON)

def add_entry(text):
    global retriever
    # Ensure videos folder exists
    os.makedirs("videos", exist_ok=True)

    # Encode and rebuild index
    encoder.add_chunks([text])
    encoder.build_video(VIDEO_PATH, INDEX_JSON)

    # After build, reinitialize retriever
    if os.path.exists(INDEX_JSON) and os.path.exists(INDEX_FAISS):
        retriever = MemvidRetriever(VIDEO_PATH, INDEX_JSON)

def search_entries(query, top_k=1):
    if retriever is None:
        return ["No entries yet. Add something first."]
    results = retriever.search(query, top_k=top_k)
    print(f"Search results for '{query}': {results}")
    return results
