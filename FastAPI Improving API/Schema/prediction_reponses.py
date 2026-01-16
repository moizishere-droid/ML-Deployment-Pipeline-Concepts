from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(..., description="The predicted category label.",example="High")
    
    confidence_scores: float = Field(..., description="A dictionary mapping category labels to their confidence scores.", example=0.6)
    
    class_probabilities: Dict[str, float] = Field(..., description="A dictionary mapping each class label to its predicted probability.", example={"Low": 0.2, "Medium": 0.2, "High": 0.6})