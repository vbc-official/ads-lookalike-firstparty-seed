# Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-lookalike-firstparty-seed` | **Giấy phép:** MIT

Hướng dẫn lọc dữ liệu khách hàng First-Party chất lượng cao (RFM/LTV cao) làm tệp gốc (Seed Audience) để tạo Lookalike chuẩn xác trên Meta/TikTok/Google và phối hợp hiệu quả với Advantage+ Audience.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn mở rộng quy mô khách hàng mới giống với nhóm khách hàng chi tiêu nhiều nhất thay vì giống tệp khách săn sale giá rẻ.
- Tệp Lookalike (LAL) cũ tạo từ 'All Website Visitors' hoặc 'Page Engagers' chạy không còn hiệu quả bằng Broad Targeting.
- Cần tận dụng dữ liệu CRM/POS offline để huấn luyện AI của Meta Advantage+ Audience hoặc Google Customer Match.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-lookalike-firstparty-seed` để thực hiện: Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nguyên lý chất lượng Seed Audience: 'Garbage In, Garbage Out' - tệp gốc tối thiểu 1.000-5.000 người có cùng đặc điểm mua hàng giá trị cao cho kết quả Lookalike vượt trội.
- Cơ chế Meta Advantage+ Audience (sử dụng Custom Audience làm Audience Suggestion để AI ưu tiên tìm người tương đồng rồi mở rộng linh hoạt).
- Tuân thủ Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP: băm SHA-256 dữ liệu khách hàng trước khi tải lên nền tảng quảng cáo.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu đơn hàng CRM / POS** | Lịch sử giao dịch 6-12 tháng (Customer ID, Email, SĐT, Tổng chi tiêu LTV, Số lần mua, Ngày mua gần nhất). |
| **Tiêu chí phân hạng khách hàng** | Ngưỡng giá trị đơn hàng cao (High AOV) hoặc Top 20% khách hàng tạo ra 80% doanh thu. |
| **Nền tảng quảng cáo đích** | Meta Ads Manager, TikTok Ads Manager, Google Ads (Customer Match). |
| **Tài khoản quảng cáo lịch sử** | Hiệu suất hiện tại của Broad Targeting vs các tệp Lookalike đang chạy. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Dữ liệu đơn hàng CRM / POS": "<Lịch sử giao dịch 6-12 tháng (Customer ID, Email>",
  "Tiêu chí phân hạng khách hàng": "<Ngưỡng giá trị đơn hàng cao (High AOV) hoặc Top >",
  "Nền tảng quảng cáo đích": "<Meta Ads Manager, TikTok Ads Manager, Google Ads>",
  "Tài khoản quảng cáo lịch sử": "<Hiệu suất hiện tại của Broad Targeting vs các tệ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Lọc tệp Seed Audience theo mô hình RFM / Top LTV
  - Xuất dữ liệu khách hàng từ CRM/POS, loại bỏ các đơn hủy, đơn bom hàng, đơn chỉ mua hàng khuyến mãi 1k/giá sốc.
  - Lọc ra Top 20%-30% khách hàng có Giá trị vòng đời (LTV) cao nhất hoặc đã mua lặp lại >= 2 lần (đảm bảo tối thiểu 1.000 bản ghi hợp lệ, lý tưởng 3.000-10.000 bản ghi).

### Bước 2: Chuẩn hóa dữ liệu nâng cao tỷ lệ khớp (Match Rate)
  - Chuẩn hóa định dạng SĐT (84xxxxxxxxx), Email (chữ thường, bỏ khoảng trắng), Họ tên, Thành phố, Quốc gia (VN) và cột Value (LTV) nếu tạo Value-Based Lookalike.
  - Tải lên Customer List trên Meta/Google/TikTok; kiểm tra Match Rate đạt tối thiểu 50%-70%.

### Bước 3: Tạo Lookalike 1%-3% và Value-Based Lookalike
  - Trên Meta: tạo Value-Based Lookalike (1%, 1%-3%, 3%-5%) từ tệp khách hàng có cột Lifetime Value.
  - Trên Google Ads: tải Customer Match List để làm Audience Signal cho PMax/Demand Gen và bật Optimized Targeting.

### Bước 4: Thử nghiệm A/B giữa Advantage+ Audience (có Seed) vs Broad thuần
  - Thiết lập 2 Ad Set giống hệt nhau về Creative và Ngân sách: Ad Set A chạy Broad hoàn toàn, Ad Set B chạy Advantage+ Audience gắn tệp Top LTV làm Audience Suggestion.
  - Chạy song song tối thiểu 7 ngày hoặc đủ 50 chuyển đổi/nhóm để so sánh CPA, AOV thực tế của đơn hàng thu về.

### Bước 5: Làm mới tệp Seed tự động định kỳ
  - Thiết lập đồng bộ tự động từ CRM/CDP (hoặc cập nhật thủ công mỗi 30-60 ngày) để tệp gốc luôn phản ánh hành vi khách hàng mới nhất.
  - Loại trừ tệp khách hàng đã mua (hoặc tệp nợ xấu/bom hàng) ra khỏi chiến dịch tìm kiếm khách mới.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy mô tệp Seed tối thiểu: >= 1.000 người (khuyến nghị 2.000 - 10.000 người) cùng quốc gia mục tiêu để thuật toán Lookalike nhận diện mẫu hình chính xác.
- Độ rộng Lookalike: 1% (giống nhất, dùng test hoặc ngân sách nhỏ); 2%-5% (mở rộng quy mô khi ngân sách lớn).
- Match Rate mục tiêu khi tải Customer List: >= 50% (tăng lên 70%+ nếu có đủ cả SĐT và Email).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lấy toàn bộ danh sách khách hàng kể cả người mua 1 lần hàng giảm giá sâu hoặc đơn hoàn để làm tệp gốc.
- [!] Tải danh sách SĐT Việt Nam giữ nguyên số 0 đầu (09xx) mà không chuyển sang mã quốc gia 84, khiến Match Rate tụt xuống dưới 15%.
- [!] Chồng chéo nhiều tệp Lookalike 1%, 2%, 3% vào các Ad Set khác nhau mà không loại trừ nhau (1%-2%, 2%-3%).

### Checklist đầu ra bắt buộc
- [ ] Quy chuẩn lọc và làm sạch file CSV First-Party Seed Audience (Top LTV / Repeat Buyers).
- [ ] Hướng dẫn chuẩn hóa các trường dữ liệu (84-phone, email, LTV) để đạt Match Rate >= 60%.
- [ ] Kế hoạch test đối chứng Advantage+ Audience (có Seed) vs Broad Targeting.
- [ ] Lịch trình cập nhật và đồng bộ tệp First-Party định kỳ.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-lookalike-firstparty-seed.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-lookalike-firstparty-seed` (Windows) hoặc `~/.gemini/config/plugins/ads-lookalike-firstparty-seed` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-lookalike-firstparty-seed/` vào `.agents/skills/ads-lookalike-firstparty-seed` hoặc `.claude/skills/ads-lookalike-firstparty-seed`.

### Cấu trúc tệp trong Repository
```text
ads-lookalike-firstparty-seed/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-lookalike-firstparty-seed/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
