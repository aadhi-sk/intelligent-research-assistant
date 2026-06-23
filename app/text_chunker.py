def chunk_text(text, chunk_size=500 , overlap=100):
    chunk = []
    
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        
        chunk.append(text[start:end])
        
        start += chunk_size - overlap
        
    return chunk