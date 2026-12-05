from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root() -> dict[str, str]:
    """Base endpoint."""
    return {"message": "API is running"}


# Example route using the Firestore connector:
#
# from fastapi import Depends
# from google.cloud.firestore import AsyncClient
# from app.db.firestore import get_db
#
# @router.get("/items")
# async def list_items(db: AsyncClient = Depends(get_db)):
#     docs = [doc.to_dict() | {"id": doc.id} async for doc in db.collection("items").stream()]
#     return {"items": docs}
