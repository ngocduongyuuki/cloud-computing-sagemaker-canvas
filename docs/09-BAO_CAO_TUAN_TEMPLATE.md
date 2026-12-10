# Mẫu nội dung báo cáo tuần (nộp trên hệ thống quản lý đề tài)

Hệ thống cho nhập nội dung bằng Markdown và đính kèm tệp tuỳ chọn (tối đa 5MB, chỉ nhận pdf, doc, docx, zip, ppt, pptx, xlsx; không nhận ảnh trực tiếp). Mỗi tuần nộp một lần, mốc 15:00 thứ Sáu trên hệ thống (xem [03-ROADMAP.md](03-ROADMAP.md)). Chỉ ghi việc đã làm thật và số liệu thật; chưa làm thì ghi rõ chưa làm hoặc BLOCKED.

Nội dung dán vào ô "Nội dung":

```markdown
## Báo cáo tuần <số>

**Nhóm:** <Building a No-Code ML Model with SageMaker Canvas>  
**Repo:** <https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas>

### Vai trò và số giờ thực tế
| Sinh viên | Vai trò | Giờ thực tế tuần này |
|---|---|---:|
| Dương Thị Như Ngọc (24110038) | <vai trò> | <giờ> |
| Nguyễn Thị Thuý Vân (24110065) | <vai trò> | <giờ> |

### Đã hoàn thành (đối chiếu checkpoint của GVHD)
- <việc 1: kèm Task ID, minh chứng, commit>
- <việc 2>

### Chưa hoàn thành / BLOCKED
- <việc, lý do đã xác minh, đã hỏi ai>

### Vấn đề gặp và cách xử lý
- <lỗi thật + cách sửa>

### Kế hoạch tuần sau
- <task ID>

### Minh chứng
- Worklog: <link file trong repo>
- Ảnh gốc (không cắt, không sửa): gói vào file zip hoặc pdf không quá 5MB để đính kèm trên hệ thống.
- Ảnh đã che thông tin nhạy cảm: đưa vào thư mục evidence/ trong repo.

### Sử dụng AI tuần này
- Có / Không: <nếu Có, điền 5 ô dưới đây; dùng nhiều công cụ thì lặp lại khối này cho từng công cụ>
- **Công cụ AI:** <tên công cụ>
- **Phiên bản/model:** <phiên bản hoặc model>
- **Prompt đã dùng:** <tóm tắt hoặc nguyên văn prompt>
- **Nội dung AI tạo ra:** <AI đã tạo gì>
- **Phần bạn đã sửa/hoàn thiện:** <bạn đã kiểm tra, sửa gì>
```

## Checkpoint cần có theo từng tuần (từ Student Guide)

| Tuần | Cần thể hiện trong báo cáo |
|---|---|
| 1 | Sơ đồ kiến trúc v1 + danh sách dịch vụ kèm lý do; repo Git; kế hoạch tag (Project, Owner); tài nguyên đầu tiên; worklog tuần 1 |
| 2 | Thành phần chính chạy thật; ảnh có Account ID/Region/giờ; code/template trên Git; worklog |
| 3 | Tích hợp end-to-end; bảo mật; CloudWatch; IaC/script dựng lại; worklog |
| 4 | Kết quả test + phân tích; báo cáo chi phí + bằng chứng dọn dẹp; báo cáo cuối, video, khai báo AI; worklog |

Câu hỏi "Có dùng AI không?" trả lời nhất quán với `10-AI_USAGE_DECLARATION.md` và worklog. Nếu có dùng (kể cả để soạn tài liệu), chọn Có và điền đủ 5 ô cho từng công cụ trên hệ thống.
