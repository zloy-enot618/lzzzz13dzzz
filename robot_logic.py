def get_robot_status(battery: int):
    if battery < 0 or battery > 100:
        raise ValueError("Заряд батареи кончился.")
    if battery <=20:
        return "Нужна зарядка."
    if battery >= 21 and battery <=100:
        return "Готов к миссии."

def can_start_mission(battery: int, task_energy: int):
    if battery < 0 or battery > 100:
        raise ValueError("Заряд не должен быть < 0 либо > 100.")
    if task_energy <= 0:
        raise ValueError("Энэргия задания не долна быть меньше или равно 0.")
    if battery > 20:
        if battery - task_energy >= 0:
            return True
    if battery > 20:
        if battery - task_energy < 0:
            return False
    return False
    