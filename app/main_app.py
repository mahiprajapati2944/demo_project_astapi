# from fastapi import FastAPI, File, UploadFile, Form, Depends, HTTPException
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy import select
# from contextlib import asynccontextmanager
# from uuid import UUID
# import shutil
# import os
# import tempfile
#
# from app.db import Post, create_db_and_tables, get_async_session, User
# from app.images import imagekit
# from imagekitio.models.UploadFileRequestOptions import UploadFileRequestOptions
#
# from app.users import auth_backend, current_active_user, fastapi_users
# from app.schemas import PostResponse, UserRead, UserCreate, UserUpdate
#
#
# # -----------------------
# # Lifespan for DB tables
# # -----------------------
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     await create_db_and_tables()
#     yield
#
#
# app = FastAPI(lifespan=lifespan)
#
#
# # -----------------------
# # Auth Routers
# # -----------------------
# app.include_router(
#     fastapi_users.get_auth_router(auth_backend),
#     prefix="/auth/jwt",
#     tags=["auth"],
# )
#
# app.include_router(
#     fastapi_users.get_register_router(UserRead, UserCreate),
#     prefix="/auth",
#     tags=["auth"],
# )
#
# app.include_router(
#     fastapi_users.get_reset_password_router(),
#     prefix="/auth",
#     tags=["auth"],
# )
#
# app.include_router(
#     fastapi_users.get_verify_router(UserRead),
#     prefix="/auth",
#     tags=["auth"],
# )
#
# app.include_router(
#     fastapi_users.get_users_router(UserRead, UserUpdate),
#     prefix="/auth",
#     tags=["users"],
# )
#
#
# # -----------------------
# # Upload endpoint
# # -----------------------
# @app.post("/upload", response_model=PostResponse)
# async def upload_file(
#     file: UploadFile = File(...),
#     caption: str = Form(""),
#     user: User = Depends(current_active_user),
#     session: AsyncSession = Depends(get_async_session),
# ):
#
#     temp_file_path = None
#
#     with tempfile.NamedTemporaryFile(
#         delete=False,
#         suffix=os.path.splitext(file.filename)[1],
#     ) as temp_file:
#
#         temp_file_path = temp_file.name
#         shutil.copyfileobj(file.file, temp_file)
#
#     try:
#
#         with open(temp_file_path, "rb") as f:
#
#             upload_result = imagekit.upload_file(
#                 file=f,
#                 file_name=file.filename,
#                 options=UploadFileRequestOptions(
#                     use_unique_file_name=True,
#                     tags=["backend-upload"],
#                 ),
#             )
#
#         if upload_result.response_metadata.http_status_code != 200:
#             raise HTTPException(status_code=500, detail="ImageKit upload failed")
#
#         post = Post(
#             user_id=user.id,
#             caption=caption,
#             url=upload_result.url,
#             file_type="video"
#             if file.content_type.startswith("video/")
#             else "image",
#             file_name=file.filename,
#         )
#
#         session.add(post)
#         await session.commit()
#         await session.refresh(post)
#
#         return post
#
#     finally:
#         if temp_file_path and os.path.exists(temp_file_path):
#             os.unlink(temp_file_path)
#
#         file.file.close()
#
#
# # -----------------------
# # Feed endpoint
# # -----------------------
# @app.get("/feed")
# async def get_feed(
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(current_active_user),
# ):
#
#     result = await session.execute(
#         select(Post).order_by(Post.created_on.desc())
#     )
#     posts = result.scalars().all()
#
#     result = await session.execute(select(User))
#     users = result.scalars().all()
#
#     user_dict = {u.id: u.email for u in users}
#
#     posts_data = []
#
#     for post in posts:
#         posts_data.append(
#             {
#                 "id": str(post.id),
#                 "user_id": str(post.user_id),
#                 "caption": post.caption,
#                 "url": post.url,
#                 "file_name": post.file_name,
#                 "created_on": post.created_on.isoformat(),
#                 "is_owner": post.user_id == user.id,
#                 "email": user_dict.get(post.user_id,"Unknown"),
#             }
#         )
#
#     return {"posts": posts_data}
#
#
# # -----------------------
# # Delete endpoint
# # -----------------------
# @app.delete("/posts/{post_id}")
# async def delete_post(
#     post_id: UUID,
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(current_active_user),
# ):
#
#     result = await session.execute(
#         select(Post).where(Post.id == post_id)
#     )
#     post = result.scalars().first()
#
#     if not post:
#         raise HTTPException(status_code=404, detail="Post not found")
#
#     if post.user_id != user.id:
#         raise HTTPException(
#             status_code=403,
#             detail="You are not allowed to delete this post",
#         )
#
#     await session.delete(post)
#     await session.commit()
#
#     return {"success": True, "message": "Deleted successfully"}


#---------------------------------
from sqlalchemy import Column, Integer, String
from .db import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    caption = Column(String)