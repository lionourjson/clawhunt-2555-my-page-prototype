"""Automated verification tests for S1-PROTO-031 mine page prototype."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "index.html"
SPEC_PATH = ROOT / "docs" / "interaction_spec.md"


def test_prototype_contains_required_views_and_acceptance_elements():
    html = HTML_PATH.read_text(encoding="utf-8")

    # Profile header & fictional company/member
    assert "pages/mine/index" in html
    assert "示例智能科技有限公司" in html
    assert "孙七（虚构）" in html
    assert "去认证" in html

    # Electronic member card & 30s refresh note
    assert "电子会员卡" in html
    assert "30 秒" in html

    # 3 quota items showing remaining / total and linking to quota detail
    assert "会议室小时" in html and "18 / 30" in html
    assert "活动名额" in html and "6 / 10" in html
    assert "访客次数" in html and "12 / 20" in html
    assert "go('quota')" in html

    # Role-based member management visibility
    assert "state.role === 'admin'" in html
    assert "企业成员管理" in html
    assert "生成邀请卡片" in html

    # 3 registration tabs + empty state
    assert "即将开始" in html
    assert "已结束" in html
    assert "已取消" in html
    assert "暂无已取消的报名记录" in html

    # All secondary menus + privacy + loading/error states
    for item in ["我的对接", "我的发布", "我的收藏", "隐私设置", "意见反馈", "关于"]:
        assert item in html
    assert "是否在资源地图展示" in html
    assert "是否允许被推荐给其他会员" in html
    assert "正在加载数据" in html
    assert "网络异常" in html

    # Interaction spec exists
    spec = SPEC_PATH.read_text(encoding="utf-8")
    assert "pages/mine/index" in spec
