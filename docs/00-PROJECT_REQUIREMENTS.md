# Project Requirements

Nguồn: mô tả đề tài trên hệ thống quản lý đề tài (projects-fit.hcmute.edu.vn), Cloud Computing đợt 2, HK1 2026–2027. File này tóm tắt lại đề bài; khi có khác biệt, yêu cầu của GVHD luôn được ưu tiên.

## 1. Đề tài và sản phẩm

Building a No-Code ML Model with SageMaker Canvas (Group: AI/ML). GVHD: Huỳnh Xuân Phụng.

Mục tiêu theo đề: thực hành AutoML với SageMaker Canvas trên một bài toán phân loại (ví dụ: dự đoán sinh viên bỏ học hoặc khách hàng rời dịch vụ).

Sản phẩm dự kiến theo đề:

- SageMaker Domain + user profile (LabRole).
- Dataset trên S3.
- Mô hình Quick build và Standard build.
- Phân tích feature importance.
- So sánh với một mô hình tự viết trong notebook.

## 2. Yêu cầu dịch vụ

- Dịch vụ: SageMaker Canvas, SageMaker Studio, S3.
- Làm theo hướng dẫn Learner Lab để tạo Domain.
- Đăng xuất (log out) khỏi Canvas sau khi dùng để tránh bị tính phí.

## 3. Kế hoạch 4 tuần (mỗi sinh viên ≥ 8 giờ/tuần)

| Tuần | Nội dung theo đề |
|---|---|
| 1 | Tìm hiểu dịch vụ, thiết kế kiến trúc, vẽ sơ đồ, dựng nền tảng (VPC/IAM LabRole/S3…), gắn tag |
| 2 | Triển khai chức năng chính trên AWS, kiểm thử từng thành phần |
| 3 | Tích hợp, bảo mật, giám sát (CloudWatch), tự động hoá/IaC nếu phù hợp |
| 4 | Kiểm thử tổng thể, tối ưu chi phí, dọn dẹp tài nguyên, viết báo cáo và demo |

Checkpoint tuần 1 theo Student Guide:

- Sơ đồ kiến trúc v1 và danh sách dịch vụ AWS kèm lý do.
- Repository Git.
- Kế hoạch tag (Project, Owner).
- Các tài nguyên đầu tiên (ví dụ VPC, S3, dùng LabRole).
- Worklog tuần 1.

## 4. Yêu cầu chung

- Nhóm tối đa 2 sinh viên, hoàn thành trong 4 tuần.
- Nộp worklog hằng tuần: ghi vai trò và số giờ thực tế của từng sinh viên.
- Được dùng AI (ChatGPT, Claude, Amazon Q Developer…) để tham khảo, sinh code, debug, nhưng:
  - mọi tài nguyên phải thực sự được triển khai và chạy trên AWS Learner Lab;
  - ghi rõ phần nào có AI hỗ trợ;
  - sinh viên phải giải thích được mọi cấu hình/đoạn code khi vấn đáp.
- Chỉ dùng region `us-east-1` hoặc `us-west-2`.
- Dùng `LabRole` / `LabInstanceProfile`, không tạo IAM user/role.
- EC2 từ nano đến large; tối đa 9 instance và 32 vCPU chạy đồng thời mỗi region; EBS tối đa 100 GB (gp2/gp3).
- Gắn tag Project/Owner; dừng/xoá tài nguyên sau mỗi phiên; báo cáo chi phí cuối đợt.
- Minh chứng: ảnh Console/CLI có Account ID, Region và thời gian; source/template trên Git; báo cáo + sơ đồ kiến trúc; video demo tối đa 10 phút.

## 4b. Giới hạn Lab bổ sung (từ Student Guide của GVHD)

- SageMaker chỉ dùng các loại instance trong danh sách cho phép, tối đa 2 notebook/app chạy cùng lúc. Canvas và Studio đều là "app", nên theo dõi số app đang chạy.
- Hết ngân sách → tài khoản bị vô hiệu hoá và mất toàn bộ. Giữ code, template, ảnh và kết quả trong Git/ổ đĩa riêng.
- Không commit credentials, file `.pem/.ppk`, mật khẩu, API key vào Git hoặc báo cáo.
- Điểm số chi tiết, gói nộp và vấn đáp: xem [01-RUBRIC_SELF_CHECK.md](01-RUBRIC_SELF_CHECK.md).

## 5. Mốc thời gian (theo hệ thống)

| Ngày giờ | Mốc | Ghi chú |
|---|---|---|
| 04/12/2026, 15:00 | Bắt đầu thực hiện | Mốc thời gian |
| 11/12/2026, 15:00 (thứ Sáu) | Báo cáo tuần 1 | Mốc nộp trên hệ thống |
| 18/12/2026, 15:00 (thứ Sáu) | Báo cáo tuần 2 | Mốc nộp trên hệ thống |
| 25/12/2026, 15:00 (thứ Sáu) | Báo cáo tuần 3 | Mốc nộp trên hệ thống |
| 01/01/2027, 15:00 (thứ Sáu) | Báo cáo tuần 4 | Mốc nộp trên hệ thống |
| 04/01/2027, 23:10 | Báo cáo phản biện | Mốc thời gian, chưa có lịch cụ thể |
| 12/01/2027, 23:10 | Báo cáo hội đồng | Mốc thời gian, chưa có lịch cụ thể |

Hệ thống không chặn nộp trễ từng tuần nhưng nhóm coi các mốc trên là hạn nộp.

## 5b. Cách nộp báo cáo tuần trên hệ thống

Báo cáo tuần nộp trên hệ thống quản lý đề tài, mỗi tuần một lần. Form gồm:

- Chọn tuần (1–4).
- Nội dung (nhập Markdown).
- Tệp đính kèm (tuỳ chọn): tối đa 5MB, chỉ nhận `pdf`, `doc`, `docx`, `zip`, `ppt`, `pptx`, `xlsx` (không nhận ảnh trực tiếp; muốn đính kèm ảnh phải gói vào `zip` hoặc `pdf`).
- Câu hỏi bắt buộc: *"Bạn có dùng LLM/AI code/AI agent hỗ trợ công việc tuần này không?"* (Có/Không). Nếu chọn Có, mỗi công cụ phải điền 5 ô: Công cụ AI, Phiên bản/model, Prompt đã dùng, Nội dung AI tạo ra, Phần bạn đã sửa/hoàn thiện (dùng nhiều công cụ thì thêm từng công cụ).

Mẫu nội dung: [09-BAO_CAO_TUAN_TEMPLATE.md](09-BAO_CAO_TUAN_TEMPLATE.md).

## 5c. Điều kiện đủ chấm và hồ sơ cuối (theo hướng dẫn của hệ thống)

- Đề tài chỉ đủ điều kiện chấm khi có báo cáo đủ mọi tuần và GVHD duyệt ít nhất 80% số tuần bắt buộc (tuần cuối luôn bắt buộc).
- Báo cáo ở trạng thái Chờ duyệt hoặc Từ chối thì sửa được; trạng thái Đã duyệt thì không sửa được.
- Báo cáo cuối do trưởng nhóm nộp ở mục Hồ sơ lưu trữ.
- Mục "Nội dung cần nộp" trên hệ thống hiện đang trống, nhóm theo dõi để cập nhật.
- Có mục Đợt báo cáo: mỗi sinh viên đăng ký một khung giờ; GVHD có thể soạn bài kiểm tra làm trên máy tính ở chế độ toàn màn hình (cần chuẩn bị máy tính, không dùng điện thoại).

## 6. Checklist nghiệm thu nội bộ (đề xuất, không phải rubric chính thức)

- [ ] Domain + user profile tạo thành công trên Learner Lab; Canvas mở được.
- [ ] Dataset trên S3, có mô tả nguồn, số dòng/cột, cột mục tiêu; không chứa dữ liệu cá nhân thật.
- [ ] Có mô hình Quick build và Standard build với chỉ số đánh giá được ghi lại.
- [ ] Có phân tích feature importance và nhận xét bằng lời của nhóm.
- [ ] Có mô hình notebook tự viết, đánh giá trên cùng test set với Canvas.
- [ ] Bảng so sánh Canvas vs notebook (chỉ số, thời gian, công sức, chi phí) dựa trên số liệu thật.
- [ ] Tag Project/Owner trên tài nguyên hỗ trợ tag; đúng region; chỉ dùng LabRole.
- [ ] Đã log out Canvas và dọn tài nguyên sau mỗi phiên; có bằng chứng cleanup.
- [ ] Báo cáo chi phí cuối đợt (hoặc ghi "pending" kèm lý do nếu số liệu chưa cập nhật).
- [ ] Đủ: worklog 4 tuần, AI disclosure, source/template, sơ đồ, báo cáo, ảnh bằng chứng, video ≤ 10 phút.

## 7. Điều không được làm

- Không bịa giờ làm, kết quả build, chỉ số, chi phí hay ảnh bằng chứng.
- Không tuyên bố "mô hình tốt hơn" nếu chưa so sánh trên cùng dữ liệu kiểm tra.
- Không thêm dịch vụ ngoài đề (ví dụ endpoint triển khai lớn, EC2/EKS) khi chưa hỏi GVHD.
