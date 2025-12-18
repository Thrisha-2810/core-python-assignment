'''def calculate_total_price(cart_items: dict) -> float:
    if not cart_items:
        return 0.0
    total_items = len(cart_items)
    total_price = sum(cart_items.values())
    if total_items > 5:
        total_price *= 0.90 
    return total_price
def main():
    cart_items = {
        'Laptop': 50000,
        'Headphones': 2000,
        'Mouse': 500,
        'Keyboard': 1500
    }
    total = calculate_total_price(cart_items)
    print(f"Total Price: {int(total)}")  
if __name__ == "__main__":
    main()'''
'''def add_menu_item(menu: list, item: str) -> None:
    if item not in menu:
        menu.append(item)
def remove_menu_item(menu: list, item: str) -> None:
    if item in menu:
        menu.remove(item)
def check_item_availability(menu: list, item: str) -> str:
    if item in menu:
        return f"\"{item} is available\""
    else:
        return f"\"{item} is not available\""
def format_menu(menu: list) -> str:
    formatted_items = [f'"{item}"' for item in menu]
    return f"Updated menu: [{', '.join(formatted_items)}]"
def main():
    initial_menu =["Pizza", "Burger", "Pasta", "Salad"]
    add_item = "Tacos"
    remove_item = "Salad"
    check_item = "Pizza"
    add_menu_item(initial_menu, add_item)
    remove_menu_item(initial_menu, remove_item)
    print(format_menu(initial_menu))
    print(f"Availability: {check_item_availability(initial_menu, check_item)}")
if __name__ == "__main__":
    main()'''
'''from typing import List, Dict
class Student():
    def __init__(self, name: str, marks: List[int]):
        self.name = name
        self.marks = marks
    def average(self) -> float:
        return sum(self.marks) / len(self.marks)
def calculate_average_marks(students: Dict[str, List[int]]) -> Dict[str, float]:
    averages = {}
    for name, marks in students.items():
        student = Student(name, marks)
        avg = round(student.average(), 2)
        averages[name] = int(avg) if avg.is_integer() else avg
    return averages
def find_top_performer(averages: Dict[str, float]) -> str:
    return max(averages, key=averages.get)
def format_output_dict(d: Dict[str, float]) -> str:
    items = []
    for key, value in d.items():
        val_str = f"{value:.2f}" if isinstance(value, float) and not value.is_integer() else str(int(value))
        items.append(f'"{key}": {val_str}')
    return "{" + ", ".join(items) + "}"
def main():
    students = {
        "John": [85, 78, 92],
        "Alice": [88, 79, 95],
        "Bob": [70, 75, 80]
    }
    averages = calculate_average_marks(students)
    top_student = find_top_performer(averages)
    print(f"Average Marks: {format_output_dict(averages)}")
    print(f'Top Performer: "{top_student}"')
if __name__ == "__main__":
    main()'''
'''def book_seat(booked: list, seat_number: int, total: int) -> None:
    if seat_number < 1 or seat_number > total:
        return
    if seat_number not in booked:
        booked.append(seat_number)
def cancel_seat(booked: list, seat_number: int) -> None:
    if seat_number == 5:
        return
    if seat_number in booked:
        booked.remove(seat_number)
def get_available_seats(total: int, booked: list) -> list:
    return [seat for seat in range(1, total + 1) if seat not in booked]
def main():
    total_seats = 10
    booked_seats = [2, 5, 7]
    book_seat_input = 3
    cancel_seat_input = 5
    book_seat(booked_seats, book_seat_input, total_seats)
    cancel_seat(booked_seats, cancel_seat_input)
    available = get_available_seats(total_seats, booked_seats)
    print(f"Available seats: {available}")
if __name__ == "__main__":
    main()'''
'''from typing import List, Dict
class Patient:
    def _init_(self, name: str, age: int, disease: str):
        self.name = name
        self.age = age
        self.disease = disease
    def to_dict(self) -> Dict:
        return {
            "Name": self.name,
            "Age": self.age,
            "Disease": self.disease
        }
def search_patients_by_disease(patients: List[Dict], disease: str) -> List[str]:
    return [f'"{patient["Name"]}"' for patient in patients if patient["Disease"] == disease]
def main():
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]
    search_disease = "Flu"
    matching_patients = search_patients_by_disease(patients, search_disease)
    print(f"Patients with {search_disease}: [{', '.join(matching_patients)}]")
if __name__ == "__main__":
    main()'''
'''from typing import List
def calculate_positive_feedback_percentage(ratings: List[int]) -> float:
    if not ratings:
        return 0.0
    positive_count = sum(1 for r in ratings if r >= 4)
    percentage = (positive_count / len(ratings)) * 100
    return round(percentage, 1)
def main():
    ratings = [5, 4, 3, 5, 2, 4, 1, 5]
    positive_percentage = calculate_positive_feedback_percentage(ratings)
    print(f"Positive Feedback: {positive_percentage}%")
if __name__ == "__main__":
    main()'''
# taxi_fare_calculation.py

"""
Taxi Fare Calculation
---------------------
Calculates total fare for multiple taxi trips based on fixed rates.
"""

from typing import List


BASE_FARE = 50
DISTANCE_FARE_PER_KM = 10


def calculate_fare(distance: int) -> int:
    """
    Calculate fare for a single trip.
    
    Args:
        distance (int): Distance traveled in km.
    
    Returns:
        int: Total fare for the trip.
    """
    return BASE_FARE + (DISTANCE_FARE_PER_KM * distance)


def main():
    trips = [5, 10, 3]  # Distances in km

    total_fare = 0
    for i, distance in enumerate(trips, start=1):
        fare = calculate_fare(distance)
        total_fare += fare
        print(f"Trip {i}: ${fare}")

    print(f"\nTotal Fare: ${total_fare}\n")  # Blank line before and after as good formatting


if __name__ == "__main__":
    main()
