from sentence_transformers import SentenceTransformer
from explore_data import data_text
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
text = data_text() 
embeddeing= model.encode(text) 
print (len(embeddeing)) 