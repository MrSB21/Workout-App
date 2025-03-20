from pydantic import BaseModel
"""
This module defines the Example model using Pydantic's BaseModel.

Classes:
    Example: A Pydantic model representing an example entity with attributes id, name, and description.

Example:
    Example(id=1, name="Sample", description="This is a sample description")

Attributes:
    id (int): The unique identifier for the example.
    name (str): The name of the example.
    description (str): A brief description of the example.

Config:
    orm_mode (bool): Enables compatibility with ORMs by allowing attribute access via dot notation.
"""

class Example(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        orm_mode = True