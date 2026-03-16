from typing import Optional,List 
from fastapi import FastAPI , status ,Response, HTTPException, Depends 
from fastapi.params import Body 
from pydantic import BaseModel
from random import randrange 
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, Boolean
from . import models, schema
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)


app = FastAPI()

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id":1},{"title":"food","content": "pizza", "id":2}]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



while True:
    try:
         conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='1234567890',cursor_factory=RealDictCursor)
         cursor=conn.cursor()
         print("connection was succesfull")
         break
      
    except Exception as error:
     print("connecting to database failed")
     print("Error:",error)
     time.sleep(3)

    
    
 
def find_post(id):
    for p in my_posts:
        if p['id']==id:
            return p
    
def find_index_ofpost(id):
    for i, p in enumerate(my_posts):
        if p['id']==id:
            return i



@app.get("/")
def root():
    return {"message": "Hello Aathirai"}


@app.get("/posts",response_model=List[schema.Post])
def retrieve(db: Session = Depends(get_db)):
    #cursor.execute("""SELECT * FROM posts""")  
    #posts=cursor.fetchall()
    posts= db.query(models.Post).all()
    return posts

@app.post("/posts", status_code=status.HTTP_201_CREATED, response_model=schema.Post)
def create(post:schema.PostCreate, db: Session = Depends(get_db)):
    #cursor.execute("""insert into posts(title,content,published) values (%s, %s, %s) returning *""", (post.title, post.content, post.published))
    #new_post= cursor.fetchone()
    #conn.commit()
    #return{"data": new_post}
    #new_posts= models.Post(title= post.title, content = post.content, published= post.published)
    new_posts= models.Post(**post.model_dump())
    #print(post.model_dump())
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    return new_posts

@app.get("/posts/latest")
def get_latest_post():
    post= my_posts[len(my_posts)-1]
    return post


@app.get("/posts/{id}")
def get_post(id:int,db: Session = Depends(get_db)):
    #cursor.execute("""SELECT * FROM posts WHERE id = %s""", (str(id),))
    #post =cursor.fetchone()
    post=db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code =status.HTTP_404_NOT_FOUND, detail=f"data with {id} is not found")
        #response.status_code = status.HTTP_404_NOT_FOUND
        #return{"message":f"data with {id} is not found"}
    return post

@app.delete("/posts/{id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db: Session = Depends(get_db)):
    #cursor.execute("""delete from posts where id = %s returning *""", (str(id),))
    #deleted_post=cursor.fetchone()
    #conn.commit()
    post=db.query(models.Post).filter(models.Post.id == id)

    if post.first()== None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"post with id:{id} does not exist")
    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/posts/{id}")
def update_post(id: int, post:schema.PostCreate ,db: Session = Depends(get_db)):
    #cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",(post.title, post.content, post.published, id))

    #updated_post = cursor.fetchone()
    #conn.commit()
    post_query=db.query(models.Post).filter(models.Post.id == id)
    post=post_query.first()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id {id} does not exist"
        )
    db.query(models.Post)\
  .filter(models.Post.id == id)\
  .update(
      {
          models.Post.title: post.title,
          models.Post.content: post.content,
          models.Post.published: post.published
      },
      synchronize_session=False
  )
    db.commit()

    
    #post_query.update(post.dict(),synchronize_session=False)
    #db.commit()

    return post_query.first()

@app.post("/users", status_code=status.HTTP_201_CREATED, response_model=schema.Post)
def create_user(db: Session = Depends(get_db)):
    pass

   