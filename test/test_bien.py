import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
from adventure_cost import tinh_chiphi

# Bảng kiểm thử biên
test_data = [
    (21, 5, 450000),           # R1
    (21, 1, 100000),           # R2
    (21, 0, "Không hợp lệ"),   # R3
    (21, 2, 200000),           # R4
    (21, 8, 600000),           # R5
    (21, 7, 550000),           # R6
    (21, 9, "Không hợp lệ"),   # R7
    (13, 5, 225000),           # R8
    (12, 5, "Không hợp lệ"),   # R9
    (14, 5, 225000),           # R10
    (30, 5, 450000),           # R11
    (29, 5, 450000),           # R12
    (31, 5, "Không hợp lệ"),   # R13
]

@pytest.mark.parametrize("age,h,expected", test_data)
def test_bien(age, h, expected):
    assert tinh_chiphi(age, h) == expected
