from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Query parameter

@app.get('/blog')
def index(limit: int = 10, published: bool = True):
    if published:
        return {'data': f'{limit} published blogs from the db'}
    else:
        return {'data': f'{limit} blogs from the db'}


# Request body model
class Blog(BaseModel):
    title: str
    content: str
    published: bool = True

@app.post("/blog")
def create_blog(blog: Blog):
    return {
        "data": f"Blog created with title: {blog.title}, content: {blog.content}, published: {blog.published}"
    }