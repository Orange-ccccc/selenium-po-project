# Selenium PO 项目

一个基于 **Page Object** 设计模式的 Web 自动化测试项目。

## 项目结构

```
selenium_po_project/
├── pages/              # 页面对象层
│   ├── __init__.py
│   ├── base_page.py    # 公共页面方法
│   └── bing_page.py    # Bing 搜索页面对象
├── tests/              # 测试用例层
│   ├── __init__.py
│   ├── conftest.py     # pytest fixtures
│   └── test_bing.py    # Bing 搜索测试
├── pytest.ini          # pytest 配置
└── README.md           # 项目说明
```

## 设计思想

- **Page Object 模式**：元素定位与测试逻辑分离，页面变化时只需要改 `pages/`，测试代码不用改。
- **Fixture 复用**：`driver` 使用 `session` 作用域，整个测试会话只启动一次浏览器。
- **参数化**：一段测试代码跑多组数据，减少重复代码。

## 运行测试

```powershell
cd selenium_po_project
python -m pytest
```

## 面试怎么说

> 我独立搭建了一个基于 PO 模式的 Selenium 自动化测试框架：
> - 用 `BasePage` 封装了公共操作（查找、输入、点击、等待等）；
> - 每个页面对应一个类（如 `BingPage`），集中管理元素定位和业务方法；
> - 测试用例只负责调用页面方法和断言，代码清晰易维护；
> - 使用 `conftest.py` + `session` scope fixture 复用浏览器；
> - 使用 `@pytest.mark.parametrize` 实现参数化测试。
