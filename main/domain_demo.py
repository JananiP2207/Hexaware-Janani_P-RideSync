from datetime import datetime

from entity.rider import Rider
from entity.driver import Driver
from entity.vehicle import Vehicle
from entity.location_ping import LocationPing
from entity.trip import Trip
from entity.rating import Rating

from entity.fare_strategy import (
    StandardFareStrategy,
    SurgeFareStrategy
)


def display_section(title):
    print("\n" + "=" * 55)
    print(f"  {title}")
    print("=" * 55)


def demonstrate_entities():

    display_section("RIDESYNC - ENTITY DEMONSTRATION")

    rider = Rider(1, "Janani", "P", "9876543210")
    driver = Driver(1, "Arun", "Kumar", 101, "Online")
    vehicle = Vehicle(101, "TN38AB1234", "Hyundai i20")

    location = LocationPing(
        1, 1, 11.0168, 76.9558, datetime.now()
    )

    trip = Trip(
        1, 1, 1, datetime.now(), None, "Requested", 250
    )

    rating = Rating(1, 1, 5, "Excellent ride")

    print("\nRIDER")
    print(f"Name       : {rider.first_name} {rider.last_name}")
    print(f"Phone      : {rider.phone}")

    print("\nDRIVER")
    print(f"Name       : {driver.first_name} {driver.last_name}")
    print(f"Status     : {driver.status}")

    print("\nVEHICLE")
    print(f"Plate      : {vehicle.plate_number}")
    print(f"Model      : {vehicle.model}")

    print("\nLOCATION PING")
    print(f"Latitude   : {location.latitude}")
    print(f"Longitude  : {location.longitude}")

    print("\nTRIP")
    print(f"Trip ID    : {trip.trip_id}")
    print(f"Status     : {trip.status}")
    print(f"Fare       : Rs. {trip.fare}")

    print("\nRATING")
    print(f"Stars      : {rating.stars}/5")
    print(f"Comment    : {rating.comment}")


def demonstrate_polymorphism():

    display_section("FARE STRATEGY - POLYMORPHISM")

    strategies = [
        StandardFareStrategy(),
        SurgeFareStrategy(1.5),
        StandardFareStrategy(),
        SurgeFareStrategy(2.0)
    ]

    distances = [10, 10, 5, 5]

    base_fare = 50
    per_km_rate = 15

    for index, (strategy, distance) in enumerate(
        zip(strategies, distances), start=1
    ):

        fare = strategy.calculate_fare(
            distance, base_fare, per_km_rate
        )

        print(
            f"Trip {index} | "
            f"Distance: {distance} km | "
            f"Fare: Rs. {fare}"
        )


def demonstrate_validation():

    display_section("VALIDATION - RULE VIOLATIONS")

    test_cases = [
        ("Rider", lambda: Rider(1, "", "Kumar", "9876543210")),
        ("Driver", lambda: Driver(1, "Arun", "Kumar", 101, "Busy")),
        ("Vehicle", lambda: Vehicle(101, "TN38AB1234", "")),
        ("LocationPing", lambda: LocationPing(1, 1, 100, 76.95, datetime.now())),
        ("Trip", lambda: Trip(1, 1, 1, datetime.now(), None, "Requested", -100)),
        ("Rating", lambda: Rating(1, 1, 6, "Good ride"))
    ]

    for entity_name, create_object in test_cases:

        try:
            create_object()
            print(f"{entity_name}: Unexpectedly accepted invalid data.")

        except ValueError as error:
            print(f"{entity_name}: Correctly rejected - {error}")


def main():

    print("\n")
    print("*" * 55)
    print("             RIDESYNC DOMAIN MODEL")
    print("               SPRINT 2 DEMO")
    print("*" * 55)

    demonstrate_entities()
    demonstrate_polymorphism()
    demonstrate_validation()

    display_section("DEMONSTRATION COMPLETED")
    print("All Sprint 2 domain demonstrations executed.")


if __name__ == "__main__":
    main()