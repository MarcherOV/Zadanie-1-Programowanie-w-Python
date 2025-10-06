import os

def say_message(message, alert=False):
    if alert:
        print("\a")  # systemowy dzwonek
    os.system(f'say "{message}"')

def calculate_bmi(masa, wzrost):
    return round(masa/((wzrost/100)**2), 2)

def define_bmi(bmi):
    if bmi < 18.5:
        print('Niedowaga')
        say_message('Niedowaga')
    elif bmi>18 and bmi< 14.9:
        print('Waga prawidlowa')
        say_message('Waga prawidlowa')
    elif bmi>15 and bmi< 19.9:
        print('Nadwaga')
        say_message('Nadwaga')
    else:
        print('Otylosc')
        say_message('Otylosc')

def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Wartość musi być większa od zera. Spróbuj ponownie.")
                continue
            return value
        except ValueError:
            print("Nieprawidłowe dane! Wprowadź liczbę.")

def main():
    while True:
        masa = get_float_input('Masa:')
        wzrost = get_float_input('Wzrost:')

        define_bmi(calculate_bmi(masa, wzrost))
        kontynuuj = input("\nCzy chcesz obliczyć BMI dla kolejnej osoby? (t/n): ").strip().lower()
        if kontynuuj != 't':
            print("Koniec programu. Dziękujemy!")
            break

main()