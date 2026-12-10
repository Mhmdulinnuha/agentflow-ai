from pydantic import BaseModel, ConfigDict, Field

class WorkflowNodeBase(BaseModel):
    node_key: str = Field(..., min_length=1, max_length=100)
    node_type: str = Field(..., min_length=1, max_length=50)
    label: str = Field(..., min_length=1, max_length=150)
    position_x: float = Field(default=0)
    position_y: float = Field(default=0)
    config: dict | None = Field(default_factory=dict)
    
class WorkflowNodeCreate(WorkflowNodeBase):
    workflow_id: int = Field(..., gt=0)
    
class WorkflowNodeUpdate(BaseModel):
    label: str | None = Field(default=None, min_length=1, max_length=150)
    min_position_x: float | None = None
    max_position_y: float | None = None
    config: dict | None = Field(default=None)
    
class WorkflowNodeResponse(WorkflowNodeBase):
    model_config = ConfigDict(from_attributes=True)
    
    id:int
    workflow_id: int
    