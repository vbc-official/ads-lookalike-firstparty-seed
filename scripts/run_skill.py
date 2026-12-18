#!/usr/bin/env python3
"""Python runner and input validator for ads-lookalike-firstparty-seed."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "141",
  "slug": "ads-lookalike-firstparty-seed",
  "title": "Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience",
  "description": "Hướng dẫn lọc dữ liệu khách hàng First-Party chất lượng cao (RFM/LTV cao) làm tệp gốc (Seed Audience) để tạo Lookalike chuẩn xác trên Meta/TikTok/Google và phối hợp hiệu quả với Advantage+ Audience.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu đơn hàng CRM / POS",
      "detail": "Lịch sử giao dịch 6-12 tháng (Customer ID, Email, SĐT, Tổng chi tiêu LTV, Số lần mua, Ngày mua gần nhất)."
    },
    {
      "field": "Tiêu chí phân hạng khách hàng",
      "detail": "Ngưỡng giá trị đơn hàng cao (High AOV) hoặc Top 20% khách hàng tạo ra 80% doanh thu."
    },
    {
      "field": "Nền tảng quảng cáo đích",
      "detail": "Meta Ads Manager, TikTok Ads Manager, Google Ads (Customer Match)."
    },
    {
      "field": "Tài khoản quảng cáo lịch sử",
      "detail": "Hiệu suất hiện tại của Broad Targeting vs các tệp Lookalike đang chạy."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lọc tệp Seed Audience theo mô hình RFM / Top LTV",
      "actions": [
        "Xuất dữ liệu khách hàng từ CRM/POS, loại bỏ các đơn hủy, đơn bom hàng, đơn chỉ mua hàng khuyến mãi 1k/giá sốc.",
        "Lọc ra Top 20%-30% khách hàng có Giá trị vòng đời (LTV) cao nhất hoặc đã mua lặp lại >= 2 lần (đảm bảo tối thiểu 1.000 bản ghi hợp lệ, lý tưởng 3.000-10.000 bản ghi)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa dữ liệu nâng cao tỷ lệ khớp (Match Rate)",
      "actions": [
        "Chuẩn hóa định dạng SĐT (84xxxxxxxxx), Email (chữ thường, bỏ khoảng trắng), Họ tên, Thành phố, Quốc gia (VN) và cột Value (LTV) nếu tạo Value-Based Lookalike.",
        "Tải lên Customer List trên Meta/Google/TikTok; kiểm tra Match Rate đạt tối thiểu 50%-70%."
      ]
    },
    {
      "stepTitle": "Tạo Lookalike 1%-3% và Value-Based Lookalike",
      "actions": [
        "Trên Meta: tạo Value-Based Lookalike (1%, 1%-3%, 3%-5%) từ tệp khách hàng có cột Lifetime Value.",
        "Trên Google Ads: tải Customer Match List để làm Audience Signal cho PMax/Demand Gen và bật Optimized Targeting."
      ]
    },
    {
      "stepTitle": "Thử nghiệm A/B giữa Advantage+ Audience (có Seed) vs Broad thuần",
      "actions": [
        "Thiết lập 2 Ad Set giống hệt nhau về Creative và Ngân sách: Ad Set A chạy Broad hoàn toàn, Ad Set B chạy Advantage+ Audience gắn tệp Top LTV làm Audience Suggestion.",
        "Chạy song song tối thiểu 7 ngày hoặc đủ 50 chuyển đổi/nhóm để so sánh CPA, AOV thực tế của đơn hàng thu về."
      ]
    },
    {
      "stepTitle": "Làm mới tệp Seed tự động định kỳ",
      "actions": [
        "Thiết lập đồng bộ tự động từ CRM/CDP (hoặc cập nhật thủ công mỗi 30-60 ngày) để tệp gốc luôn phản ánh hành vi khách hàng mới nhất.",
        "Loại trừ tệp khách hàng đã mua (hoặc tệp nợ xấu/bom hàng) ra khỏi chiến dịch tìm kiếm khách mới."
      ]
    }
  ],
  "rules": [
    "Quy mô tệp Seed tối thiểu: >= 1.000 người (khuyến nghị 2.000 - 10.000 người) cùng quốc gia mục tiêu để thuật toán Lookalike nhận diện mẫu hình chính xác.",
    "Độ rộng Lookalike: 1% (giống nhất, dùng test hoặc ngân sách nhỏ); 2%-5% (mở rộng quy mô khi ngân sách lớn).",
    "Match Rate mục tiêu khi tải Customer List: >= 50% (tăng lên 70%+ nếu có đủ cả SĐT và Email)."
  ],
  "pitfalls": [
    "Lấy toàn bộ danh sách khách hàng kể cả người mua 1 lần hàng giảm giá sâu hoặc đơn hoàn để làm tệp gốc.",
    "Tải danh sách SĐT Việt Nam giữ nguyên số 0 đầu (09xx) mà không chuyển sang mã quốc gia 84, khiến Match Rate tụt xuống dưới 15%.",
    "Chồng chéo nhiều tệp Lookalike 1%, 2%, 3% vào các Ad Set khác nhau mà không loại trừ nhau (1%-2%, 2%-3%)."
  ],
  "checklist": [
    "Quy chuẩn lọc và làm sạch file CSV First-Party Seed Audience (Top LTV / Repeat Buyers).",
    "Hướng dẫn chuẩn hóa các trường dữ liệu (84-phone, email, LTV) để đạt Match Rate >= 60%.",
    "Kế hoạch test đối chứng Advantage+ Audience (có Seed) vs Broad Targeting.",
    "Lịch trình cập nhật và đồng bộ tệp First-Party định kỳ."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
