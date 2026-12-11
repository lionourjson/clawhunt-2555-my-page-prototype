# ClawHunt #2555 - 「我的」页可点击原型 (S1-PROTO-031)

会员空间平台微信小程序 `pages/mine/index` 及二级画板静态 HTML 可点击原型与交互说明。

## 文件结构

- `index.html`：静态 HTML 可点击原型（含视角/认证/状态切换工具栏）
- `docs/interaction_spec.md`：页面结构与交互说明文档
- `screenshots/`：管理员视角、普通成员视角、未认证状态、权益明细、我的报名空态等真实渲染截图
- `tests/test_prototype.py`：原型结构与验收要点自动化测试

## 运行与测试

```bash
python -m pytest -v
```

## 测试输出

```text
1 passed in 0.02s
```
