# Roadmap — 4 tuần

Mốc theo hệ thống: bắt đầu 04/12/2026; mốc nộp báo cáo tuần lúc 15:00 các ngày 11/12, 18/12, 25/12 và 01/01/2027 (đều là thứ Sáu); phản biện 04/01/2027 (23:10); hội đồng 12/01/2027 (23:10).

Kế hoạch xếp mỗi sinh viên đúng 8 giờ mỗi tuần (tổng 16 giờ công mỗi tuần); chi tiết ở [04-TASK_BREAKDOWN.md](04-TASK_BREAKDOWN.md). Worklog ghi giờ thực tế, mỗi người tối thiểu 8 giờ.

| Tuần | Mốc báo cáo | Mục tiêu | Gate (điều kiện để qua tuần) |
|---|---|---|---|
| 1 | 11/12, 15:00 | Nền tảng | Hiểu dịch vụ; chốt bài toán + dataset; có sơ đồ; kiểm tra quyền lab; VPC mặc định và LabRole đã kiểm tra; S3 + tag; Domain tạo được (hoặc BLOCKED có lý do); worklog |
| 2 | 18/12, 15:00 | Chức năng chính | Dataset trong Canvas; Quick build và Standard build có kết quả; feature importance; batch prediction; notebook cơ bản chạy được; evidence |
| 3 | 25/12, 15:00 | Tích hợp, bảo mật, giám sát, IaC | So sánh Canvas vs notebook trên cùng test set; rà soát bảo mật S3; theo dõi chi phí/log; IaC/automation nếu phù hợp |
| 4 | 01/01, 15:00 | Đánh giá và nộp | Test tổng thể; Cost Explorer + bằng chứng cleanup; báo cáo 15–30 trang + sơ đồ khớp thực tế; video ≤ 10 phút; khai báo AI; luyện vấn đáp |

> Tuần 1 ngắn (04/12 đến 11/12). Thứ tự ưu tiên: kiểm tra Learner Lab mở được SageMaker, chốt dataset, sơ đồ và bảng dịch vụ, S3 và VPC, Domain. Việc chưa kịp thì ghi rõ trong báo cáo và chuyển sang tuần 2.

## Quy tắc gate

- **Tuần 1:** nếu Learner Lab chưa cấp quyền hoặc Domain lỗi quyền, hoàn thành phần thiết kế/ghi chú, đánh dấu phần AWS là BLOCKED kèm ảnh lỗi, hỏi GVHD. Không báo "đạt".
- **Tuần 2:** Standard build có thể chạy lâu: bắt đầu sớm trong tuần, đừng để cuối tuần mới bấm. Thời gian chờ không tính là giờ làm việc.
- **Tuần 3:** so sánh phải dùng cùng tập test, cùng chỉ số. Không kết luận "Canvas tốt hơn/kém hơn" nếu chưa có số liệu.
- **Tuần 4:** lưu kết quả gốc trước khi cleanup. Chỉ nộp khi đủ bằng chứng; phần chưa đạt phải ghi rõ trong mục giới hạn của báo cáo.

## Mức ưu tiên

- **P0 — bắt buộc (theo đề):** Domain + user profile, dataset S3, Quick build, Standard build, feature importance, so sánh với notebook, tag, cleanup, chi phí, báo cáo, sơ đồ, video, worklog.
- **P1 — hỗ trợ nhưng có điểm ở rubric (nên làm):** tự động hoá/IaC (10 điểm; ví dụ template tạo S3 + tag, script tách/upload dữ liệu), CloudWatch (nằm trong 10 điểm kiểm thử/giám sát), biểu đồ so sánh.
- **P2 — tuỳ chọn nếu dư thời gian:** thử thêm một dataset hoặc một cấu hình build khác.

## Rủi ro chính

1. `LabRole` thiếu quyền với SageMaker → kiểm tra ngay tuần 1.
2. Hết ngân sách do quên log out Canvas → checklist cuối mỗi phiên.
3. Standard build quá lâu hoặc bị gián đoạn khi hết phiên Lab → thử sớm, theo dõi.
4. So sánh không công bằng (khác tập test) → tách `test.csv` ngay từ đầu.
5. Dồn việc cuối kỳ → chia nhỏ theo task, cập nhật worklog mỗi buổi.
