import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
from adventure_cost import tinh_chiphi


# Bảng kiểm thử độ đo C2 (Decision Coverage)
test_data_C2 = [
    (10, 3, "Không hợp lệ"),   # TC1
    (15, 2, 100000),           # TC2
    (16, 6, 250000),           # TC3
    (17, 9, "Không hợp lệ"),   # TC4
    (20, 2, 200000),           # TC5
    (25, 5, 450000),           # TC6
    (28, 9, "Không hợp lệ"),   # TC7
    (31, 3, "Không hợp lệ"),   # TC8
]

@pytest.mark.parametrize("age,h,expected", test_data_C2)
def test_C2(age, h, expected):
    assert tinh_chiphi(age, h) == expected
