/*
    BMI Calculator (C - Console Version)
    -------------------------------------
    Takes height (in meters) and weight (in kg) as input,
    calculates BMI, and classifies the result.
*/

#include <stdio.h>

int main() {
    float height, weight, bmi;

    printf("===== BMI CALCULATOR =====\n");
    printf("Enter your weight (kg): ");
    scanf("%f", &weight);

    printf("Enter your height (m): ");
    scanf("%f", &height);

    if (height <= 0 || weight <= 0) {
        printf("Height and weight must be positive numbers.\n");
        return 1;
    }

    bmi = weight / (height * height);

    printf("\nYour BMI is: %.2f\n", bmi);

    if (bmi < 18.5)
        printf("Category: Underweight\n");
    else if (bmi >= 18.5 && bmi < 25.0)
        printf("Category: Normal weight\n");
    else if (bmi >= 25.0 && bmi < 30.0)
        printf("Category: Overweight\n");
    else
        printf("Category: Obese\n");

    return 0;
}
