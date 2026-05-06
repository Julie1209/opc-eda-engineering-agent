from typing import List, Optional

from pydantic import BaseModel, Field





class EngineeringReport(BaseModel):

    task_type: str = Field(description="Detected task type")

    summary: str = Field(description="Short summary of the analysis")

    evidence: List[str] = Field(default_factory=list)

    analysis: str = Field(description="Detailed engineering analysis")

    recommendations: List[str] = Field(default_factory=list)

    confidence: str = Field(default="medium")

    limitations: Optional[str] = None
