from pydantic import BaseModel


class BaseRequest(BaseModel):
    """Keep it basic"""


class BaseResponse(BaseModel):
    """Do I even need this?"""
