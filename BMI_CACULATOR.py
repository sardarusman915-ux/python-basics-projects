#BMI_CALCULATOR

def calculate_BMI(h, w):
    bmi = w / (h**2)
    return bmi

def get_category(bmii):
    if bmii >= 30:
        return "Obese "
    elif bmii >= 25:
        return "Overweight "
    elif bmii >= 18.5:
        return "Normal "
    else:
        return "Underweight "

def show_result(n, he, we, b):
    category = get_category(b)
    print(f"\n======= BMI Report for {n} =======")
    print(f"Weight : {we} kg")
    print(f"Height : {he} m")
    print(f"BMI    : {b:.2f}")
    print(f"Status : {category}")


    if b >= 30:
        print("\n Tip: Consider regular exercise and a balanced diet!")
    elif b >= 25:
        print("\n Tip: Light exercise and healthy eating can help!")
    elif b >= 18.5:
        print("\n Tip: Great! Keep maintaining your healthy lifestyle!")
    else:
        print("\n Tip: Try eating more nutritious and protein rich meals!")

print("======= BMI Calculator =======\n")

name   = input("Enter your name: ")
height = float(input("Enter your height (m): "))
weight = float(input("Enter your weight (kg): "))

BMI = calculate_BMI(height, weight)
show_result(name, height, weight, BMI)
