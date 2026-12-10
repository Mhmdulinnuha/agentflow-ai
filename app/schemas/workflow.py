from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class WorkflowBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=150, description="Nama workflow")
    description: str | None = Field(default=None, description="Deskripsi workflow")
    
class WorkflowCreate(WorkflowBase):
    workspace_id: int = Field(..., gt=0, description="ID workspace tempat workflow dibuat")
    
class WorkflowUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = None
    status: str | None = Field(default=None, pattern="^(draft|active|inactive)$")
    
class WorkflowResponse(WorkflowBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int 
    workspace_id: int
    created_by: int
    status: str
    created_at: datetime
    updated_at: datetime
    