from pydantic import BaseModel, Field, ConfigDict


class SceneOutput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    
    id: int = Field(
        description="Scene ID Number"
    )
    narration: str = Field(
        description="Narration for the image generation"
    )
    visual_description: str = Field(
        description="Detailed description for image generation"
    )
    embedded_text: str = Field(
        description="Text overlay for the image (can be case/style)"
    )
    embedded_text_location: str = Field(
        description="Where to position the text on the image (e.g., 'top center', 'bottom left', 'middle right', 'center')"
    )


class ContentPlanOutput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    
    topic: str = Field(description="The topic of the YouTube Short")
    total_duration: int = Field(description="Total video duration in seconds(max 20)")
    scenes: list[SceneOutput] = Field(description="List of scenes(agent decides how many)")
