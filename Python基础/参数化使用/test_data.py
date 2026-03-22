import pytest
class TestData:
    @pytest.mark.parametrize("a,b",[(1,2),(3,4),(5,6)])
    def test_data(self, a, b):
        print(f"a={a},b={b}")
#string tuple list 都可以进行参数化