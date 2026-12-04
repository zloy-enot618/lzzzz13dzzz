import pytest
from robot_logic import can_start_mission


@pytest.mark.parametrize(
    "battery, task_energy, expected_status",
    [
        (80, 30, True),
        (21, 20, True),
        (20, 10, False),
        (50, 70, False),
    ],
)
def test_check_robot(battery, task_energy, expected_status):
    finish1 = can_start_mission(battery, task_energy)
    assert finish1 == expected_status


@pytest.mark.parametrize(
    "battery, task_energy, expected_exception",
    [
        (-1, 10, ValueError),
        (50, 0, ValueError),
    ],
)
def test_negative_check_robot(battery, task_energy, expected_exception):
    with pytest.raises(expected_exception):
        can_start_mission(battery, task_energy)