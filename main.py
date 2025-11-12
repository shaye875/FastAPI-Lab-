from http.client import HTTPException

from fastapi import FastAPI
import uvicorn
import json
from item import *
applic = FastAPI()

@applic.get("/items")
def items():
    with open('data.json','r') as f:
        red = json.loads(f.read())
        return red

@applic.put("/items/{item_id}")
def put(item_id:int,new_item:Item):
    bol = True
    with open('data.json','r') as f:
        red = json.loads(f.read())
        for prd in red:
            if prd["id"] == item_id:
                bol = False
                prd["price"] = new_item.price
        red = json.dumps(red)
    with open('data.json','w') as f:
            f.write(red)
            red = json.loads(red)

    if bol == False:
        return red
    else:
       raise HTTPException(status_code=404,decimal="item not found")
if __name__ == "__main__":
    uvicorn.run(applic,host='localhost',port=800 )
