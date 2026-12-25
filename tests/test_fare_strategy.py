from entity.fare_strategy import StandardFareStrategy, SurgeFareStrategy


def main():

    standard = StandardFareStrategy()
    surge = SurgeFareStrategy(1.5)

    trips = [
        (standard, 10, 50, 15),
        (surge, 10, 50, 15),
        (standard, 5, 50, 15),
        (surge, 5, 50, 15)
    ]

    print("\n========== RIDESYNC FARE CALCULATION ==========")

    for index, (strategy, distance, base, rate) in enumerate(trips, start=1):
        fare = strategy.calculate_fare(distance, base, rate)

        print(f"Trip {index}")
        print(f"Distance     : {distance} km")
        print(f"Calculated Fare: Rs. {fare}")
        print("----------------------------------------------")


if __name__ == "__main__":
    main()