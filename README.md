# ClawHunt #2555 - 「我的」页可点击原型 (S1-PROTO-031)

会员空间平台微信小程序 `pages/mine/index` 及 10 个二级画板静态 HTML 可点击原型与交互说明。

## 文件结构

- `index.html`：静态 HTML 可点击原型，顶部工具栏支持：
  - 视角切换：企业管理员 / 普通成员（仅管理员显示「企业成员管理」）
  - 认证切换：已认证 / 未认证（未认证头部显示「去认证」且隐藏权益区）
  - 状态切换：**正常 (`normal`) / 空态 (`empty`) / 加载中 (`loading`) / 网络异常 (`error`)**，所有二级列表页及各标签页均支持空态预览与一键恢复示例数据
  - URL 参数直达：`?role=admin|member&verified=1|0&view=<页面>&tab=<标签>&mode=normal|empty|loading|error`
- `docs/interaction_spec.md`：页面结构、角色规则与各二级列表空态交互说明文档
- `screenshots/`：最新 Headless Edge 渲染截图
  - 主页与核心画板：`admin_mine.png`、`member_mine.png`、`unverified_mine.png`、`quota_detail.png`、`member_manage.png`
  - 各二级列表空态：`quota_empty.png`、`registrations_upcoming_empty.png`、`registrations_cancelled_empty.png`、`connections_ongoing_empty.png`、`posts_empty.png`、`favorites_empty.png`、`members_empty.png`
- `tests/test_prototype.py`：原型结构、空态切换与验收要点自动化测试

## 运行与测试

```bash
python -m pytest -v
```

## 测试输出

```text
tests/test_prototype.py::test_prototype_contains_required_views_and_acceptance_elements PASSED [100%]
1 passed in 0.09s
```
