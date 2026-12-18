import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
