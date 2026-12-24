import uuid
from fastapi import APIRouter, Depends, Query
from src.schemas.jews import JewsCreate, JewsOutput, JewsUpdate, JewsFilter
from pydantic import UUID4

router = APIRouter(prefix="/jews")

@router.get("/{uid}",
            response_model=JewsOutput,
            responses={
                401: {"description": "Token expired or invalid"},
                403: {"description": "Insufficient role. Required: student, teacher, admin or manager"},
                404: {"description": "Theme not found"},
            })
async def get_by_uid(uid: UUID4) -> JewsOutput:
    pass

@router.post("/{uid}",
             response_model=JewsOutput,
             responses={
                 401: {"description": "Token expired or invalid."},
                 403: {"description": "Insufficient role. Required: teacher"},
             })
async def create_by_uid(body: JewsCreate,  uid: UUID4)-> JewsOutput:
    pass

@router.put("/{uid}",
            response_model=JewsOutput,
            responses={
                401: {"description": "Token expired or invalid."},
                403: {"description": "Insufficient role. Required: teacher"},
                404: {"description": "Theme not found"},
            })
async def update_by_uid(body: JewsUpdate, uid: UUID4) -> JewsOutput:
    pass

@router.delete("/{uid}",
               response_model=JewsOutput,
               responses={
                   401: {"description": "Token expired or invalid."},
                   403: {"description": "Insufficient role. Required: teacher"},
                   404: {"description": "Theme not found"},
               })
async def delete_by_uid(uid: UUID4) -> JewsOutput:
    pass

@router.get('/list')
async def get_list(body: JewsFilter = Query(...)) -> JewsOutput:
    pass

@router.get("/",
            response_model=JewsOutput,
            responses={
                401: {"description": "Token expired or invalid."},
                403: {"description": "Insufficient role. Required: teacher"},
                404: {"description": "Theme not found"},
            })
async def get_count_by_filter(body: JewsFilter = Query(...)) -> int:
    pass
