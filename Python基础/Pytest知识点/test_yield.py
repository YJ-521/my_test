"""
测试方法前要执行的或依赖的代码,可以放在yield之前,yield之后的代码会在测试方法执行后执行
步骤:在@pytest.fiture(scope=module)
在登陆方法中加入yield,之后加入销毁清除步骤
"""
import pytest
@pytest.fixture(scope="module")
def open():
    print("打开浏览器")
    yield
    print("关闭浏览器")
def test_case1(open):
    print("test_case1,需要打开浏览器")
    raise NameError
    pass
def test_case2():
    print("test_case2,不需要打开浏览器")
    pass
def test_case3(open):
    print("test_case3,需要打开浏览器")
    pass
if __name__ == "__main__":    pytest.main()