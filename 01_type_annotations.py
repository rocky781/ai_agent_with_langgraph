"""
Type Annotations for LangGraph

This module demonstrates type annotations used extensively in LangGraph.
Type annotations provide type safety and enhanced readability.
"""

from typing import TypedDict, Union, Optional, Any, List


class Movie(TypedDict):
    """Example of a TypedDict for type-safe dictionaries."""
    name: str
    year: int


def create_movie(movie_name: str, year: int) -> Movie:
    """Create a typed dictionary for movie data."""
    movie: Movie = {
        "name": movie_name,
        "year": year
    }
    return movie


def square_value(x: Union[int, float]) -> Union[int, float]:
    """Function using Union type annotation."""
    return x * x


def greet_person(name: Optional[str] = None) -> str:
    """Function using Optional type annotation."""
    if name is None:
        return "Hey random person"
    return f"Hi there {name}"


def print_any_value(value: Any) -> None:
    """Function accepting any type."""
    print(f"Value: {value}")


def square_numbers(nums: List[int]) -> List[int]:
    """Example using lambda with map."""
    return list(map(lambda x: x * x, nums))


if __name__ == "__main__":
    movie = create_movie("Avengers Endgame", 2019)
    print(f"Movie: {movie}")
    
    result = square_value(5)
    print(f"Square of 5: {result}")
    
    greeting = greet_person("Bob")
    print(greeting)
    
    greeting_random = greet_person()
    print(greeting_random)
    
    print_any_value("Hello")
    print_any_value(42)
    
    numbers = [1, 2, 3, 4]
    squared = square_numbers(numbers)
    print(f"Squared numbers: {squared}")
