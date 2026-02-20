from pydantic import BaseModel
from typing import Optional, Union, Any


class SuccessResponse(BaseModel):
    success: bool = True
    data: Optional[Any] = None
    message: str = ""


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    message: str = ""