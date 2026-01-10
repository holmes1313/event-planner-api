from auth.jwt_handler import verify_access_token
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# Bearer = the type of token
# OAuth2 = the rules / protocol that defines how tokens are issued and used
# Authorization: Bearer <token>
# Bearer is the word in the header
# OAuth2 is the standard that says this header should exist
# | Thing  | What it is         |
# | ------ | ------------------ |
# | OAuth2 | The **rules**      |
# | Bearer | The **token type** |
# | JWT    | A **token format** |


# OAuth2 scheme for extracting bearer token from requests, It tells FastAPI: “Look for a token in the Authorization: Bearer header”
# A bearer token is a secret string that proves you are logged in. Whoever “bears” (has) the token is treated as the user.
# Example request: Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/signin")

# depends - Before calling this function, extract the bearer token from the request
async def authenticate(token: str = Depends(oauth2_scheme)) -> str:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Sign in for access"
        )
    
    decoded_token = verify_access_token(token)
    return decoded_token.get("user")