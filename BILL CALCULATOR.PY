def calculate_bill(prev_units, curr_units, rate_0_100, rate_101_200, rate_above_200, gst_percent):
    # Calculate total units
    units_used = curr_units - prev_units

    if units_used < 0:
        print("\n❌ Error: Current month units cannot be less than previous month units.")
        return

    # Calculate base price according to slabs
    base_price = 0

    if units_used <= 100:
        base_price = units_used * rate_0_100
    elif units_used <= 200:
        base_price = (100 * rate_0_100) + (units_used - 100) * rate_101_200
    else:
        base_price = (
            (100 * rate_0_100) +
            (100 * rate_101_200) +
            (units_used - 200) * rate_above_200
        )

    # GST calculation
    gst_amount = (base_price * gst_percent) / 100
    total_bill = base_price + gst_amount

    # Print summary
    print("\n----- ELECTRICITY BILL SUMMARY -----")
    print(f"Previous month units : {prev_units}")
    print(f"Current month units  : {curr_units}")
    print(f"Units consumed       : {units_used}")
    print(f"Base price           : ₹{base_price:.2f}")
    print(f"GST @ {gst_percent}%    : ₹{gst_amount:.2f}")
    print(f"Total bill amount    : ₹{total_bill:.2f}")


def main():
    print("=== ELECTRICITY BILL CALCULATOR ===")

    try:
        prev_units = int(input("Enter previous month units: "))
        curr_units = int(input("Enter current month units: "))
        rate_0_100 = float(input("Enter rate per unit for 0–100 units: "))
        rate_101_200 = float(input("Enter rate per unit for 101–200 units: "))
        rate_above_200 = float(input("Enter rate per unit above 200 units: "))
        gst_percent = float(input("Enter GST percentage (e.g. 17 for 17%): "))

        calculate_bill(prev_units, curr_units, rate_0_100, rate_101_200, rate_above_200, gst_percent)

    except ValueError:
        print("\n❌ Invalid input! Please enter numbers only.")

# Run the program
main()
