allure是一个轻量级，灵活的，支持多语言的测试报告工具
安装方法：
1.手动下载
https://github.com/allure-framework/allure2/releases 解压后去环境变量将bin目录配置
2.Scoop包管理器
scoop install allurex
运行方式:
终端输入 pytest  （文件名）--alluredir=./allure-results生成allure-results文件夹和json文件
再输入allure serve ./allure-results
常用特性：
 -如果希望在报告中看到测试功能，子功能或场景，测试步骤，包括测试附加信息
 -功能上加 @allure.feature('功能名称')
 -子功能上加 @allure.story('子功能名称')
 -步骤上加 @allure.step('步骤细节')
 -附加信息 @allure.attach('具体文本信息') 信息可以是数据，文本，图片，视频，网页
 -只想运行测试某个功能 pytest 文件名 --allure-features'功能名' --allure-stories'子功能名'
feature和story
 -feature相当于一个功能，一个大的模块
 -story相当于对应功能或模块下的不同场景，分支功能，属于feature之下结构
 -feature和story相当于父子关系
step
 -在app web自动测试中，一般每切换到一个新的页面当作一个step
 -@allure.step()只能以装饰器的形式放在类或者方法上
 -with allure.step(): 可以防止测试方法里面， 但测试步骤的代码需要被该语句包含
前端自动化测试需要在关键节点附加图片或 HTML 内容，用于补充测试步骤、还原失败现场，方便问题定位
使用 allure.attach 系列 API，在 Allure 报告中添加不同类型附件，补充测试过程与结果。
附加网页（HTML 内容）
 -语法：allure.attach(body, name, attachment_type, extension)
 -allure.attach('<head></head><body>首页</body>', '这是错误页的结果信息', allure.attachment_type.HTML)
附加图片（本地文件）
 -语法：allure.attach.file(source, name, attachment_type, extension)
 -allure.attach.file("./result/b.png", attachment_type=allure.attachment_type.PNG)

