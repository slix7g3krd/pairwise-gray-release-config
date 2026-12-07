# pairwise-gray-release-config

## 领域

应用开发

## 主题

灰度发布与配置下发

## 说明

分流按标识、变更按版本、回滚按热更。

## 目录

- `fullstack/__init__.py`
- `fullstack/grayrelease.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_grayrelease.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
