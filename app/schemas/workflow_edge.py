from pydantic import BaseModel, ConfigDict, Field

class WorkflowEdgeBase(BaseModel):
    source_node : int = Field(..., gt=0)
    target_node : int = Field(..., gt=0)
    source_handle: str | None = Field(default=None, max_length=100)
    target_handle: str | None = Field(default=None, max_length=100)
    
class WorkflowEdgeCreate(WorkflowEdgeBase):
    workflow_id : int = Field(..., gt=0)

class WorkflowEdgeResponse(WorkflowEdgeBase):
    model_config = ConfigDict(from_attributes=True)
    
    id:int
    workflow_id=int