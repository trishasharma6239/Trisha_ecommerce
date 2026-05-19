from pydantic import BaseModel, Field


class TokenResponse(BaseModel):

    access_token: str = Field(
        min_length=50
    )

    token_type: str = Field(
        default="bearer"
    )