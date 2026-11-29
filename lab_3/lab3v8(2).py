import sys
mod = __import__('lab3v8(1)')
validate_coordinates, smooth_trajectory, get_reversed_path = mod.validate_coordinates, mod.smooth_trajectory, mod.get_reversed_path

def main():
    check_x = int(sys.argv[1]) if len(sys.argv) > 1 else 150

    work_limits = {
        'x': (0, 200),
        'y': (0, 200),
        'z': (0, 100)
    }

    path = [(10, 20, 0), (50, 60, 30), (100, 120, 50)]

    all_valid = True
    for pt in path:
        if not validate_coordinates(pt, work_limits):
            all_valid = False

    test_point = (check_x, 50, 20)
    is_arg_valid = validate_coordinates(test_point, work_limits)

    smoothed = smooth_trajectory(path)
    reversed_path = get_reversed_path(path)

    print("ТРАЕКТОРИЯ РОБОТА-МАНИПУЛЯТОРА")
    print(f"Исходная траектория: {len(path)} точки")
    print(f"Все точки траектории в рабочей зоне: {'Да' if all_valid else 'Нет'}")
    print(f"Проверка точки с X={check_x} (sys.argv): {'В пределах нормы' if is_arg_valid else 'Выход за границы!'}")
    print(f"Сглаженная траектория: {smoothed}")
    print(f"Обратный путь (срез [::-1]): {reversed_path}")

if __name__ == '__main__':
    main()
