"""PARKSMART - Smart Parking Fee Calculator."""


def calculate_fee(vehicle_type, hours, minutes):
    """Calculate the parking fee for one car or bike visit."""
    total_minutes = hours * 60 + minutes
    billed_hours = (total_minutes + 59) // 60  # Round up a partial hour

    # Apply the two-wheeler rates and maximum fee
    if vehicle_type == "bike":
        if billed_hours <= 2:
            fee = billed_hours * 10
        else:
            fee = 20 + (billed_hours - 2) * 5
        fee = min(fee, 80)

    # Apply the car rates and maximum fee
    else:
        if billed_hours <= 2:
            fee = billed_hours * 30
        else:
            fee = 60 + (billed_hours - 2) * 20
        fee = min(fee, 200)

    return fee


def main():
    """Keep billing vehicles until the attendant enters q."""
    total_collection = 0
    vehicle_count = 0

    while True:
        vehicle_type = input("\nEnter vehicle type (car/bike) or q to end shift: ").strip().lower()

        # q is the sentinel value that ends the shift
        if vehicle_type == "q":
            break

        if vehicle_type not in ["car", "bike"]:
            print("Invalid vehicle type. Please enter car or bike.")
            continue

        # Get the parking duration and handle non-number input
        try:
            hours = int(input("Enter parking hours: "))
            minutes = int(input("Enter extra minutes (0-59): "))
        except ValueError:
            print("Invalid input. Please enter whole numbers.")
            continue

        # Reject negative values and minutes above 59
        if hours < 0 or minutes < 0 or minutes >= 60:
            print("Invalid duration. Please try again.")
            continue

        fee = calculate_fee(vehicle_type, hours, minutes)
        print("Parking fee: Rs.", fee)

        # Add this valid vehicle to the shift totals
        total_collection += fee
        vehicle_count += 1

    # Show the shift summary after q is entered
    print("\n--- SHIFT SUMMARY ---")
    print("Vehicles processed:", vehicle_count)
    print("Total collection: Rs.", total_collection)


if __name__ == "__main__":
    main()
