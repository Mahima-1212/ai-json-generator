import json
from pydantic import BaseModel, ConfigDict, ValidationError


# Define the required structure and data types
class Student(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    name: str
    age: int
    department: str
    skills: list[str]


# Mock model responses: first invalid, then valid
mock_responses = [
    '{"name":"Mahi","age":"nineteen","department":"CSE","skills":["Python"]}',
    '{"name":"Mahi","age":19,"department":"CSE","skills":["Python","AI"]}'
]


def generate_data():
    last_error = None

    for attempt in range(3):
        print(f"Attempt {attempt + 1}")

        # In this demo, this function simulates a model response.
        output = mock_responses[min(attempt, len(mock_responses) - 1)]

        try:
            data = json.loads(output)
            student = Student.model_validate(data)
            print("Valid output received.")
            return student
        except (json.JSONDecodeError, ValidationError) as error:
            last_error = error
            print(f"Invalid output. Retrying... ({error})")

    raise ValueError(f"Could not get valid data after 3 attempts: {last_error}")


if __name__ == "__main__":
    try:
        result = generate_data()
        print("\nFinal validated JSON:")
        print(result.model_dump_json(indent=4))
    except ValueError as error:
        print(error)
