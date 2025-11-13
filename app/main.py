from fastapi import FastAPI, status, HTTPException
from datetime import datetime
from typing import List, Optional, Dict
from .database import db
from . import queries
# from .controller import home
import logging
import time
from . models  import User, Usercreate
from . models import Todos, TodosCreate


logger = logging.getLogger(__name__)

app = FastAPI(
    title = "Todo App",
    version = "0.0.1",
    description = "Our Integrated docker fastApi + mySQL"
    )

database_ready = False

@app.on_event("startup")
async def startup_event():
    """Initialize database connection on startup"""
    global database_ready
    
    logger.info("Starting application...")
    
    # Wait for database with retry logic
    max_retries = 30
    for attempt in range(max_retries):
        try:
            logger.info(f"Database connection attempt {attempt + 1}/{max_retries}")
            
            # Test if database is ready first
            if db.wait_for_db(max_retries=1, retry_interval=2):
                # Then create tables
                with db.get_cursor() as cursor:
                    cursor.execute(queries.CREATE_USERS_TABLE)
                    logger.info("users table initialized successfully")

                    cursor.execute(queries.CREATE_TODOS_TABLE)
                    logger.info("todos table initialized successfully")  

                    database_ready = True
                    logger.info("🎉 Application started successfully!")

                    
                break
            else:
                raise Exception("Database not ready")
            
        except Exception as e:
            logger.warning(f"⚠️ Startup attempt {attempt + 1}/{max_retries} failed: {e}")
            if attempt < max_retries - 1:
                wait_time = 5
                logger.info(f"Waiting {wait_time} seconds before retry...")
                time.sleep(wait_time)
    else:
        logger.error("Failed to connect to database after all retries")
        database_ready = False
        # Don't raise exception - let the app start and retry on first request

     
   
    


# @app.get("/")(home)
@app.get("/")
def index():
    return {"message":"Welcome"}




  
@app.post("/users/create", status_code=status.HTTP_201_CREATED)
def create_user(user:User):
    try:
        with db.get_cursor() as cursor:
            cursor.execute(
                queries.INSERT_USER_QUERY,
                (user.username, user.email, user.password)
            )
            logger.info(f"User created successfully")
            # db.connection.commit()
    except Exception as e:
        logger.error(f"Failed to create user: {e}" )
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail={
                "status":"error",
                "message":f"Failed to create user: {e}",
                "timestamp":f"{datetime.utcnow()}"
            }
        )


    return {"status": "success", "message": "User created", "username": user.username}

  
@app.get("/all_users", status_code=status.HTTP_200_OK)
def get_all_users():
    """
    Retrieves all users from the database.
    """
    try:
       
        with db.get_cursor() as cursor:
            
            cursor.execute(queries.GET_ALL_USERS)
          
            all_user_records = cursor.fetchall()

        if not all_user_records:
           
            return [] 
            
        return all_user_records

    except Exception as e:
        logger.error(f"Failed to retrieve all users: {e}")
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving users: {e}"
        )


# @app.get("/users/{id}", status_code=status.HTTP_200_OK)


@app.get("/users/{id}", status_code=status.HTTP_200_OK)
def get_user(id: int):
    try:
       
        with db.get_cursor() as cursor: 
            
          
            cursor.execute(queries.GET_USER_BY_ID, (id,))
            user_record = cursor.fetchone()
        
        if user_record is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
            
        return user_record

    except Exception as e:
        logger.error(f"Failed to retrieve user: {e}")
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving user: {e}"
        )

@app.post("/todos/creat", status_code=status.HTTP_201_CREATED)
def create_todos(todo:Todos):
    try:
        with db.get_cursor() as cursor:
            cursor.execute(
                queries.INSERT_TODO_QUERY,
                (todo.user_id, todo.title, todo.description)
            )
            logger.info(f"Todo created successfully")
           
    except Exception as e:
        logger.error(f"Failed to create todo: {e}" )
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail={
                "status":"error",
                "message":f"Failed to create todo: {e}",
                "timestamp":f"{datetime.utcnow()}"
            }
        )


    return {"status": "success", "message": "Todo created", "Title": todo.title}
 
@app.get("/todos/{id}")
def get_todos_byid(id:int):
    try:
       
        with db.get_cursor() as cursor: 
            
          
            cursor.execute(queries.GET_TODOS_BY_ID, (id,))
            todo_record = cursor.fetchone()
        
        if todo_record is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
            
        return todo_record

    except Exception as e:
        logger.error(f"Failed to retrieve todo: {e}")
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving todo: {e}"
        )
 

@app.get("/all_todos", status_code=status.HTTP_200_OK)
def get_all_todods():
    """
    Retrieves all tasks from the database.
    """
    try:
       
        with db.get_cursor() as cursor:
            
            cursor.execute(queries.GET_ALL_TODOS)
          
            all_todos_records = cursor.fetchall()

        if not all_todos_records:
           
            return [] 
            
        return all_todos_records

    except Exception as e:
        logger.error(f"Failed to retrieve all todos: {e}")
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving todos: {e}"
        )




