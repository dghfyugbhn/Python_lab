def simulate_robot_braking(v, a, dt, emergency_stop=False):
    put = 0.0
    vremya = 0.0
    while v > 0:
        if emergency_stop == True:
            print("Нажата аварийная кнопка, цикл прерван.")
            break
        v = v - a * dt
        put = put + v * dt
        vremya = vremya + dt
    return put, vremya

skorost = float(input("Введите начальную скорость: "))
zamedlenie = float(input("Введите замедление: "))
shag = 0.1

knopка = input("Нажать экстренный стоп? (Введите 'да' или 'нет'): ")

if knopка.lower() == "да":
    avariya = True   
else:
    avariya = False 

itog_put, itog_vremya = simulate_robot_braking(skorost, zamedlenie, shag, emergency_stop=avariya)

print(f"\nРезультат расчетов:")
print(f"Путь: {itog_put:.2f} м")
print(f"Время: {itog_vremya:.2f} с")