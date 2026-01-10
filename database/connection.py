from typing import Any, List, Optional

from beanie import init_beanie, PydanticObjectId
from models.events import Event
from models.users import User
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel
from pydantic_settings import BaseSettings

# DATABASE_URL=mongodb://localhost:27017/planner
# mongodb:// → MongoDB protocol
# localhost:27017 → MongoDB server. MongoDB runs as a server process, not just a file. SQLite is file-based, not server-based, sqlite:///path/to/database.db
# planner → default database name
# “Connect to the MongoDB server on my computer, port 27017, and use the database named planner.”


class Settings(BaseSettings):
    DATABASE_URL: Optional[str] = None
    SECRET_KEY: Optional[str] = None

    async def initialize_database(self):
        client = AsyncIOMotorClient(self.DATABASE_URL)
        await init_beanie(database=client.get_default_database(),
                          document_models=[Event, User])

    class Config:
        env_file = ".env"


class Database:
    def __init__(self, model):
        self.model = model

    async def save(self, document) -> None:
        await document.create()
        return
    
    async def get(self, id: PydanticObjectId) -> Any:
        doc = await self.model.get(id)
        if doc:
            return doc
        return False
    
    async def get_all(self) -> List[Any]:
        docs = await self.model.find_all().to_list()
        return docs 
    
    async def update(self, id: PydanticObjectId, body: BaseModel) -> Any:
        doc_id = id
        des_body = body.dict()

        des_body = {k: v for k, v in des_body.items() if v is not None}
        update_query = {"$set": des_body}

        doc = await self.model.get(doc_id)
        if not doc:
            return False
        
        await doc.update(update_query)
        return doc
    

    async def delete(self, id: PydanticObjectId) -> bool:
        doc = await self.model.get(id)
        if not doc:
            return False
        
        await doc.delete()
        return True