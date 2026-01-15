import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
# from read_chunks import create_embedding
import numpy as np
import joblib
import requests

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

def inference(prompt):
    r=requests.post("http://localhost:11434/api/generate",json={
        "model":"llama3.2",
        "prompt":prompt,
        "stream":False
    })

    response=r.json()
    return response

df=joblib.load('embeddings.joblib')

incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0] 

# Find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
print(similarities)
top_results = 3
max_indx = similarities.argsort()[::-1][0:top_results]
print(max_indx)
new_df = df.loc[max_indx] 
print(new_df[["title", "number", "text"]])

prompt=f'''I am teaching web development, here are videos subtitle chunks containing videos title, video number, start time in seconds, end time in seconds, the text at that time

{new_df[["title","number","start","end","text"]].to_json()(orient="records")}
----------------------------
{incoming_query}
user asking this question related to the video chunks, you have to answer where and how much content is taught in which video(in which video and at what timestamp) and guide the user to go to that particular video. If user asked unrelated question, tell him that you can only answer question related to the course
'''

response=inference(prompt)["response"]
print(response)

with open("response.txt","w") as f:
    f.write(response)