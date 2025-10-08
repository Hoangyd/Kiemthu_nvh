import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
from adventure_cost import tinh_chiphi

# Bảng kiểm thử quyết định
test_data = [
    (-1, 0, "Không hợp lệ"),   # R1
    (2, 2, "Không hợp lệ"),    # R2
    (6, 6, "Không hợp lệ"),    # R3
    (10, 10, "Không hợp lệ"),  # R4
    (13, 0, "Không hợp lệ"),   # R5
    (14, 2, 100000),           # R6
    (16, 6, 250000),           # R7
    (17, 10, "Không hợp lệ"),  # R8
    (18, 0, "Không hợp lệ"),   # R9
    (21, 2, 200000),           # R10
    (28, 6, 500000),           # R11
    (30, 10, "Không hợp lệ"),  # R12
    (31, 0, "Không hợp lệ"),   # R13
    (32, 2, "Không hợp lệ"),   # R14
    (33, 6, "Không hợp lệ"),   # R15
    (50, 10, "Không hợp lệ"),  # R16
]

@pytest.mark.parametrize("age,h,expected", test_data)
def test_quyetdinh(age, h, expected):
    assert tinh_chiphi(age, h) == expected
