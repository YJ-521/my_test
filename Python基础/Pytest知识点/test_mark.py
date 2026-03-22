"""
SKIP使用场景
@pytest.mark,skip("不想执行这个测试用例了")可以跳过这个测试用例
也可以添加条件跳过
#@pytest.mark.skipif(1 > 0, reason="条件满足，跳过这个测试）
XFAIL使用场景
测试尚未完成,或者功能尚未实现,或者有bug,暂时无法修复,这些都可以使用xfail标记
@pytest.mark.xfail(reason="功能尚未实现")
也可以添加条件
@pytest.mark.xfail(1 > 0, reason="条件满足，预期失败")

"""
"""
App自动化测试时,如果想Android和iOS共用测试用例,就可以使用条件跳过来区分平台,比如在Android上跳过iOS的测试用例,
在iOS上跳过Android的测试用例
解决：
在测试用例方法上加入@pytest.mark.webtest,在命令行执行pytest -m webtest,就只会执行标记了webtest的测试用例
"""
import pytest
@pytest.mark.search
def test_search1():
    print("test_search1")
    raise NameError
    pass
@pytest.mark.search
def test_search2():
    print("test_search2")
    pass
@pytest.mark.login
def test_login1():
    print("test_login1")
    pass
@pytest.mark.login
def test_login2():
    print("test_login2")
    pass
if __name__ == "__main__":  pytest.main()
#对于标记了search的测试用例,执行pytest -m search
#对于标记了login的测试用例,执行pytest -m login