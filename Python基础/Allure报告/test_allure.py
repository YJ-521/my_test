import pytest
import allure
@allure.feature("登录模块")
class TestLogin():
    @allure.story("登录成功")
    def test_login_success(self):
        print("登录成功")
        pass
    @allure.story("用户名缺失")
    def test_login_fail(self):
        print("用户名缺失")
        pass
    @allure.story("密码缺失")
    def test_login_fail2(self):
        with allure.step("输入用户名"):
            print("输入用户名")
        with allure.step("输入密码"):
            print("输入密码")
        print("点击登录")
        with allure.step("点击登录之后登录失败"):
            assert '1'==1
            print("登录失败")
        pass
    @allure.story("登录异常")
    def test_login_exception(self):
        print("登录异常")
        pass
    @allure.link("https://www.baidu.com", name="百度")
    def test_login_link(self):
        print("登录链接")
        pass
    def test_attach_text(self):
        allure.attach("这是一个文本附件",  attachment_type=allure.attachment_type.TEXT)
        pass
    def test_attach_html(self):
        allure.attach("<body>这是一段HTML代码</body>", name="HTML附件", attachment_type=allure.attachment_type.HTML)
        pass
    def test_attach_photo(self):
        allure.attach.file(
            r"\Users\acer\Pictures\Cyberpunk 2077\微信图片_20241022190428.png",
            name="图片附件",
            attachment_type=allure.attachment_type.PNG
        )
        pass