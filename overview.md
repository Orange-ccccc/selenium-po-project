# PO 模式项目完成概览

## 完成了什么

搭建了一个完整的 **Selenium + pytest Page Object** 自动化测试项目 `selenium_po_project`，并成功运行测试（4 passed）。

## 项目结构

```
selenium_po_project/
├── pages/
│   ├── base_page.py    # 公共页面方法封装（等待、查找、输入、点击等）
│   └── bing_page.py    # Bing 搜索页面对象（URL、定位、搜索方法）
├── tests/
│   ├── conftest.py     # session 级 driver fixture
│   └── test_bing.py    # PO 参数化测试用例
├── pytest.ini          # pytest 配置
├── README.md           # 项目说明与面试话术
└── overview.md         # 本概览
```

## 关键设计决策

- **Page Object 模式**：元素定位集中在 `pages/`，测试用例只写业务与断言，便于维护。
- **BasePage 复用**：把公共的 `find_element` / `send_keys` / `click` / `wait_for_title` 抽到基类，减少重复。
- **Fixture + session scope**：`driver` 整个会话只启动一次，加快执行速度。
- **参数化**：`@pytest.mark.parametrize` 让一段测试代码跑多组关键词（长沙学院、Python、Selenium）。

## 运行结果

```
4 passed in 43.90s
```

## 后续可扩展方向

- 接入 Git 版本控制，上传 GitHub/GitLab。
- 增加日志、失败自动截图、Allure/HTML 报告。
- 用 PO 模式覆盖更多页面（登录、注册、列表等）。
- 接入 CI/CD（GitHub Actions / Jenkins）定时自动跑测试。
