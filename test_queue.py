from math import isclose
from queue_analysis import erlang_c
assert erlang_c(0, 2, 1) == (0, 0, 0)
assert erlang_c(1, 2, 1) == (0.5, 0.5, 30)
try:
    erlang_c(10, 5, 2)
except ValueError:
    pass
else:
    raise AssertionError("Unstable queue accepted")
assert isclose(erlang_c(2, 2, 2)[1], 1/3)
assert all(erlang_c(100.70, 10.06, n)[2] > erlang_c(100.70, 10.06, n+1)[2]
           for n in range(11, 16))
