"""
yaml实现list、dict参数化,进行嵌套
加载yaml文件,进行参数化
yaml.safe_load(open("./data.yaml"))方法加载yaml文件
@pytest.mark.parametrize("参数名", yaml.safe_load(open("./data.yaml")))
"""
import pytest
import yaml
@pytest.mark.parametrize(("a,b"), yaml.safe_load(open("./data.yaml")))
def test_data(self, a, b):
    print(a+b)