#测试用例中，有的用例需要登录，有的用例不需要登录，如果每个用例都要登录一次，效率就太低了，所以我们可以把登录的操作放在一个fixture中，这样就可以在需要登录的用例中直接调用这个fixture，而不需要每个用例都写一遍登录的代码。
import pytest
#团队协作中可以把登录的操作放入conftest.py文件中，这样其他人也可以直接调用这个fixture，而不需要每个人都写一遍登录的代码。
"""
conftest.py文件中的代码如下:
@pytest.fixture
def login():
    print("登录操作")
conftest.py与运行的用例要在同一个目录下
"""
@pytest.fixture
def login():
    print("登录操作")
def test_case1(login):
    print("test_case1,需要登录")
    pass
def test_case2():
    print("test_case2,不需要登录")
    pass
def test_case3(login):
    print("test_case3,需要登录")
    pass
if __name__ == "__main__":    pytest.main()