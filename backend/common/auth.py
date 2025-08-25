from fastapi import Header, HTTPException, status

async def require_internal_api_key(x_api_key: str = Header(None)):
    from os import getenv
    expected = getenv("INTERNAL_API_KEY")
    if not expected or x_api_key != expected:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or missing API key")
