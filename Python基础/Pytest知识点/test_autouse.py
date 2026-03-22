#不想原测试方法有任何改动，或全部都自动实现自动应用@pytest.fixture(autouse=True)
"""
步骤
在方法上面加上@pytest.fixture(autouse=True)
在测试方法上加上@pytest.mark.usefixtures("start")
"""
import pytest
@pytest.fixture(autouse=True)
def open():
    print("打开浏览器")
    yield
    print("关闭浏览器")
def test_case1():
    print("test_case1")
    pass
def test_case2():
    print("test_case2")
    pass    
if __name__ == "__main__":    pytest.main()
#自动将每个用例加上了方法