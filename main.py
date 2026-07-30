from fastapi import FastAPI,UploadFile,File,Form
from typing import Annotated
from resume_summarizer import fetch,create_vector_db,vector_creation,pdf_reader,text_splitter
import chromadb
from dotenv import load_dotenv
from anthropic import Anthropic
from models import QuerySession
from database import session
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

anthropic=Anthropic()




app=FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post('/upload-resume')
async def upload_resume(file:UploadFile=File(description='resume in pdf format')):
    content=await file.read()
    with open(f'./uploads/{file.filename}','wb') as f:
        f.write(content)
    text=pdf_reader(f'./uploads/{file.filename}')
    chunks=text_splitter(text)
    vectors=vector_creation(chunks)
    vector_db=create_vector_db(vectors,chunks)
    return {'message':'The file has been uploaded successfully'}   

@app.post("/upload-jd")
async def upload_jd(job_description: Annotated[str, Form()]):
    with open('./uploads/job_description.txt','w') as f:
        f.write(job_description)

    return {"Job description uploaded successfully"}

@app.post('/query')
def llm_response(user_query:str):
    
    with open('./uploads/job_description.txt','r') as f:
        job_description=f.read()

    client=chromadb.PersistentClient('./database')
    my_collection=client.get_or_create_collection(name='my_collection')
    relevant_chunks=fetch(my_collection,user_query)
    response=anthropic.messages.create(model='claude-sonnet-4-6',system="You are an interview guide assistant, give the user their score, skill gap and interview Q&A relevant to their resume and job description. Give a line made with '*' and a line break after each of the three things above. Response should be clean and well formatted",max_tokens=1024,messages=[{'role':'user','content':f'{user_query},{relevant_chunks},{job_description}'}])
    record=QuerySession(user_query=user_query,llm_response=response.content[0].text,time_stamp=datetime.now())
    session.add(record)
    session.commit()
    return response.content[0].text

