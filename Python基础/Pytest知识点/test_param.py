"""
测试离不开数据,为了数据灵活,一般数据都是通过参数化的方式传入测试函数,pytest提供了多种参数化的方式,下面我们来看看pytest的参数化功能。
步骤
在fixture方法上面加上@pytest.fixture(params=[数据列表])在方法参数写request
"""
import pytest
@pytest.mark.parametrize("test_input,expected", [("3+5", 8), ("2+4", 6), ("6*9", 42)])
def test_eval(test_input, expected):
    #eval将字符串当成有效的表达式来求值并返回计算结果
    assert eval(test_input) == expected
#方法名作参数
test_user_data = ['zhangsan', 'lisi', 'wangwu']
@pytest.fixture(scope="module")
def login_r(request):
    user = request.param
    print(f"登录用户{user}")
    return user
@pytest.mark.parametrize("login_r", test_user_data, indirect=True)
def test_login(login_r):
    print(f"测试登录用户{login_r}")
    assert login_r in test_user_data

