from typing import TypeAlias

import jwt

BEARER_TOKEN: TypeAlias = str
SECRET = 'secret'
ALGORITHM = 'HS256'


def has_obj_access(token: BEARER_TOKEN, obj_id: str) -> bool:
    payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])

    return obj_id == payload.get('id')
