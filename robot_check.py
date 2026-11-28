from robot_logic import get_robot_status, can_start_mission
from time import sleep as wait

def check_status(battery, expected_status):
    actual_status = get_robot_status(battery)
    assert actual_status == expected_status
    print(f"Проверка пройдена: заряд {battery}% = {actual_status}")
try:
    get_robot_status(101)
    assert False
except ValueError:
    print("Проверка пройдена. Заряд батареи болье 100 вызыал ошибку.")
for i in range(100, 30, -1):
    check_status(i, "Готов к миссии.")


"""for i in range(30, -1, -1):
    try:
        check_status(i, "Нужна зарядка.")
    except AssertionError:
        print(f"Всё верно! С 30 по 21 не нужна зарядка. Сейчас {i}%!")"""
#замена
for i in range(100, 20, -1):
    check_status(i, "Готов к миссии.")

for i in range(20, -1, -1):
    check_status(i, "Нужна зарядка.")


try:
    get_robot_status(-1) #если сломается на ValueError то она устойчива.
    assert False #типо если до сюда дойдёт то прога не ломается на отриц.
except ValueError:
    print("Проверка пройдена: отрицательный заряд батареи вызвал ошибку!")

print("Готовим проверку для def can_start_mission...")
wait(4)

def check_can_start_mission(battery: int, task_energy: int, expected_status: str):
    actual_status = can_start_mission(battery, task_energy)
    assert actual_status == expected_status
    print(f"Проверка пройдена: при заряде {battery}% и заряде миссии {task_energy}% исход = {actual_status}, ожидание = {expected_status}.")

check_can_start_mission(80, 30, True)
check_can_start_mission(21, 20, True)
check_can_start_mission(20, 10, False)
check_can_start_mission(50, 70, False)
check_can_start_mission(0, 1, False)

try:
    check_can_start_mission(101, 30, False)
    assert False
except ValueError:
    print("Тест пройден: ошибка - battery > 100!")

try:
    check_can_start_mission(-1, 30, False)
    assert False
except ValueError:
    print("Тест пройден: ошибка - battery < 0!")

try:
    check_can_start_mission(51, 0, False)
    assert False
except ValueError:
    print("Тест пройден: ошибка - task_energy = 0!")
try:
    check_can_start_mission(51, -3, False)
    assert False
except ValueError:
    print("Тест пройден: ошибка - task_energy < 0!")