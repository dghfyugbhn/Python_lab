def validate_coordinates(point_tuple, limits_dict):
    x, y, z = point_tuple
    
    x_ok = limits_dict['x'][0] <= x <= limits_dict['x'][1]
    y_ok = limits_dict['y'][0] <= y <= limits_dict['y'][1]
    z_ok = limits_dict['z'][0] <= z <= limits_dict['z'][1]
    
    return x_ok and y_ok and z_ok

def smooth_trajectory(points_list):
    if len(points_list) < 3:
        return points_list[:]
    
    smoothed = [points_list[0]]
    
    for i in range(1, len(points_list) - 1):
        prev_pt = points_list[i - 1]
        curr_pt = points_list[i]
        next_pt = points_list[i + 1]
        
        avg_x = round((prev_pt[0] + curr_pt[0] + next_pt[0]) / 3, 2)
        avg_y = round((prev_pt[1] + curr_pt[1] + next_pt[1]) / 3, 2)
        avg_z = round((prev_pt[2] + curr_pt[2] + next_pt[2]) / 3, 2)
        
        smoothed.append((avg_x, avg_y, avg_z))
        
    smoothed.append(points_list[-1])
    return smoothed

def get_reversed_path(points_list):
    return points_list[::-1]

if __name__ == '__main__':
    test_limits = {'x': (0, 200), 'y': (0, 200), 'z': (0, 100)}
    test_path = [(10, 20, 0), (50, 60, 30), (100, 120, 50)]
    
    print("Проверка точки (50, 60, 30):", validate_coordinates(test_path[1], test_limits))
    print("Сглаженная траектория:", smooth_trajectory(test_path))
    print("Обратный путь:", get_reversed_path(test_path))
