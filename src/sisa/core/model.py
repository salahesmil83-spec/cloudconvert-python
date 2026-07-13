from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class FileModel(BaseModel):
    path: str
    size: int
    sha256: Optional[str]

class ProjectModel(BaseModel):
    root: str
    files: List[FileModel]

class TenantModel(BaseModel):
    tenant_id: str
    name: Optional[str]
    namespace: Optional[str]
    quota_mb: Optional[int] = 1024
