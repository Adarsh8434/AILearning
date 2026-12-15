import os
import numpy
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL= os.getenv("EMBED_MODEL")
KB_FOLDER= os.getenv("KB_FOLDER")



# print("Current directory:", os.getcwd())
# print("Folder exists:", os.path.exists(KB_FOLDER))
# print(KB_FOLDER)

# Load the documents

def load_documents( folder=KB_FOLDER):
            documents=[]
            for filename in sorted(os.listdir(folder)):
                if not filename.endswith(".txt"): continue
                path=os.path.join(folder,filename)
                with open(path,"r",encoding="utf-8") as f:
                        documents.append(
                                {
                                        "source":filename,
                                        "text":f.read()
                                }
                        )
            return documents

#Get the embedding of a text from embedding model
def get_embedding(text):
        response = client.embeddings.create(
                model=EMBED_MODEL,
                input=text
        )
        return response.data[0].embedding
# Checking similarity between two sentences
def cosine_similarity(A,B):
        dot_prod=numpy.dot(A,B)
        norm_a= numpy.linalg.norm(A)
        norm_b=numpy.linalg.norm(B)
        return dot_prod / (norm_a * norm_b)        

#Add embedding 

def add_embeddings(documents):
        for document in documents:
                vector=get_embedding(document["text"])
                document["vector"]=vector
        return documents

# Search 
def search(query,documents,top_k=3):
        query_vector= get_embedding(query)
        results=[]
        for document in documents:
                score =cosine_similarity(query_vector,document["vector"])
                results.append(
                        {
                            "score": float(score),
                            "source" : document["source"],
                            "text":document["text"],
                            "size": len(document["text"])
                       }
                 )
        results.sort(key=lambda rec: rec["score"],reverse=True)
        return results[:top_k]

# testing method

def test(user_query,documents,top_k=3):
        print(f"\nUser Query: {user_query}\n")
        results= search(user_query,documents,top_k)

        print(f"Top {top_k} results:\n")
        for i,r in enumerate(results,start=1):
                # print(f"{r['score']:.2f}- {r['source']}- {r['size']} characters")
                print(f"{i}. {r['score']:.2f} - {r['source']} - {r['size']} characters")
# Let`s start testing
documents=load_documents()
documents=add_embeddings(documents)
# print(documents)
print(f"We have embedded {len(documents)} documents")

user_query="How many casual leave i can get"

test(user_query,documents,3)