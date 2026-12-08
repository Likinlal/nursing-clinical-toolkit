"""Educational BMI calculator for Python beginners.

For learning only; BMI is a screening measure and not a diagnosis.
"""

def calculate_bmi(weight_kg, height_cm):
    """Return BMI using weight in kg and height in cm."""
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)


def main():
    print("Nursing Clinical Toolkit — BMI Calculator")
    try:
        weight = float(input("Enter weight in kilograms: "))
        height = float(input("Enter height in centimetres: "))
        bmi = calculate_bmi(weight, height)
        print(f"Your BMI is: {bmi:.1f}")
        print("BMI is a screening measure, not a diagnosis.")
    except ValueError as error:
        print(f"Please enter valid positive numbers. Details: {error}")


if __name__ == "__main__":
    main()
