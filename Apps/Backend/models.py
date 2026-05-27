from pydantic import BaseModel, Field

class ExampleAIResponse(BaseModel):
    summary: str = Field(..., description="A concise summary of the generated output.")
    insights: list[str] = Field(..., description="Key insights or bullets extracted by the AI.")
    confidence_score: float = Field(..., description="The model's confidence rating between 0.0 and 1.0.")

class Recipe(BaseModel):
    title: str = Field(..., description="Name of the recipe.")
    ingredients: list[str] = Field(..., description="Ingredients required.")
    instructions: list[str] = Field(..., description="Step by step preparation instructions.")
    matchScore: float = Field(..., description="How well this recipe matches input ingredients.")
    foodWastePriorityReason: str = Field(..., description="Why this recipe is highly rated for saving food waste.")

class RecipeResponse(BaseModel):
    recipes: list[Recipe] = Field(..., description="List of generated recipe recommendations.")
