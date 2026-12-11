import json
from typing import Any

from fastapi.encoders import jsonable_encoder
from starlette.responses import Response


class JSONResponse(Response):
    """Compact UTF-8 JSON; jsonable_encoder covers datetime/UUID/dataclass/pydantic like orjson did."""

    media_type = "application/json"

    def render(self, content: Any) -> bytes:
        return json.dumps(
            jsonable_encoder(content), ensure_ascii=False, separators=(",", ":")
        ).encode()


OrjsonResponse = (
    JSONResponse  # ponytail: alias avoids touching 3 importers; rename later if wanted
)
