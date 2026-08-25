"""
BMI Calculator (Python - Console Version)
------------------------------------------
Takes height (in meters) and weight (in kg) as input,
calculates BMI, and classifies the result.
"""


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Normal weight"
    elif bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"


def main():
    print("===== BMI CALCULATOR =====")

    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (m): "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if height <= 0 or weight <= 0:
        print("Height and weight must be positive numbers.")
        return

    bmi = weight / (height ** 2)
    category = classify_bmi(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
