from fastapi import FastAPI,HTTPException, Path, Query
import json 
from fastapi.responses import JSONResponse
from schemas import ProductCreate
from typing import Dict
from db import Post, create_db_and_tables,get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app  = FastAPI()

#loading the dataset
def load_data():
    with open('data.json','r') as f:
        data = json.load(f)
    return data

#saving the dataset from dict to json
def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)
    

#view all dataset from this endpoint
@app.get('/view')
def view_data():
    data = load_data()
    return data


#get endpoint to retrieve the specific product by using id
@app.get('/products/{id}')
def product_id(id : str = Path(...,description='Enter the id of the item', example='P001')):
    data = load_data()
    if id in data:
        return data.get(id)
    else:
        raise HTTPException(status_code= 404, detail='Item not Found')
    


# post endpointto add some new products in the dataset
@app.post('/add_product')
def create_products(products : ProductCreate):
    data = load_data()

    product_dict = products.model_dump()

    #new data id
    key = f"P{len(data)+1:03}"
    data[key] = product_dict

    # Save back to JSON
    save_data(data)
    return JSONResponse(status_code= 200, content=' Product is registered.')



#delete endpoint to remove the specific product from dataset
@app.delete('/delete')
def delete_product(product_id : str):
    data  = load_data()

    if product_id not in data:
        raise HTTPException(status_code= 404, detail="Product not found")
    
    deleted_product = data.pop(product_id)

    save_data(data)

    return JSONResponse(status_code=200, content={'product_id': product_id,
                                                  'message': f'{product_id} has deleted'})



#




    
