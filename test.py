nano bot_backup_final.py
from pydantic import BaseModel, Field
from typing import List, Optional

class Recipe(BaseModel):
    recipe_name: str = Field(description="Name of the recipe.")
    ingredients: List[str] = Field(description="List of ingredients.")
    prep_time_minutes: Optional[int] = Field(description="Prep time in minutes.")

# ⚠️ کلید_API_گوگل_رو_اینجا_بذار
client = genai.Client(api_key="YOUR_API_KEY_HERE")

interaction = client.interactions.create(
    model="gemini-2.5-flash", # مدل 4 وجود نداره، از 2.5 استفاده کن
    input="Give me a recipe for banana bread",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Recipe.model_json_schema()
    },
)

recipe = Recipe.model_validate_json(interaction.output_text)
print(recipe)
