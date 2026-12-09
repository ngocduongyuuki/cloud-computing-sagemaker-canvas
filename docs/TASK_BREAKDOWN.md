# Task Breakdown

Kế hoạch chi tiết, **chưa phải tiến độ thực tế**. Tất cả task bắt đầu ở trạng thái `TODO`; chỉ chuyển `DONE` khi đạt tiêu chí nghiệm thu **và** có minh chứng.

## Quy ước

- **Người phụ trách (đề xuất, nhóm tự chỉnh):** **A = Dương Thị Như Ngọc** (nhóm trưởng), **B = Nguyễn Thị Thuý Vân**. `A+B` nghĩa là làm chung.
- **Giờ = giờ công ước tính của cả nhóm** (2 người cùng làm 1 giờ tính 2 giờ). Chỉ để lên lịch, **không phải worklog**. Mỗi người phải đạt ≥ 8 giờ/tuần theo đề.
- **Cả hai đều phải thao tác thật trong AWS** và giải thích được toàn bộ hệ thống (rubric + vấn đáp). Vì vậy phân công chỉ là "ai dẫn", còn các bước quan trọng nên **làm đôi hoặc đổi vai**; người còn lại luôn review.
- Trạng thái: `TODO / IN PROGRESS / BLOCKED / REVIEW / DONE`. Ưu tiên: P0 bắt buộc, P1 hỗ trợ (và có điểm ở rubric nên vẫn nên làm), P2 tuỳ chọn.
- **Không điền trước** giờ, chi phí, kết quả build.

## Tuần 1: Nền tảng (hạn báo cáo 11/12) — ~19,5h

Checkpoint của GVHD: sơ đồ v1 + danh sách dịch vụ kèm lý do; repo Git; kế hoạch tag; tài nguyên đầu tiên; worklog tuần 1.

| ID | Task | Owner | P | Giờ | Phụ thuộc | Tiêu chí nghiệm thu / minh chứng |
|---|---|---|---|---:|---|---|
| W1-01 | Đọc đề + rubric, chốt phân công, tạo repo Git, đẩy bộ tài liệu khung | A+B | P0 | 2 | — | Repo có README/docs; cả hai có commit |
| W1-02 | Ghi chú: AutoML, phân loại, Canvas/Studio/Domain, Quick vs Standard build, chỉ số | B | P0 | 2 | — | Note tiếng Việt, giải thích được bằng lời |
| W1-03 | Ghi chú: S3, LabRole, tag, Cost Explorer theo tag, giới hạn Lab | A | P0 | 2 | — | Note + **kế hoạch tag** (`Project`, `Owner`) |
| W1-04 | Chọn bài toán + dataset, kiểm tra giấy phép/PII, tách `train.csv`/`test.csv` | A+B | P0 | 3 | W1-02 | Mô tả dataset (nguồn, số dòng/cột, cột mục tiêu, tỷ lệ lớp); seed tách dữ liệu được ghi lại |
| W1-05 | Sơ đồ kiến trúc v1 + bảng "dịch vụ nào, vì sao" (chi tiết yêu cầu: [GIAO_VIEC_VAN_TUAN_1.md](GIAO_VIEC_VAN_TUAN_1.md)) | B | P0 | 2 | W1-02, W1-03 | Sơ đồ PNG/PDF (icon AWS) + bảng lý do |
| W1-06 | Lab preflight: Start Lab, xác nhận Account/Region, thử mở SageMaker, ghi quyền + ngân sách | A+B | P0 | 3 | — | Ảnh có Account ID/Region/giờ; `BLOCKED` kèm ảnh lỗi nếu bị chặn |
| W1-07 | Tạo S3 bucket (tag, chặn public, mã hoá) + upload dataset | A | P0 | 1,5 | W1-04, W1-06 | Ảnh bucket + tag; file trên S3 |
| W1-08 | Tạo Domain + user profile theo hướng dẫn Learner Lab; mở Canvas; **log out** | B | P0 | 2 | W1-06 | Ảnh Domain/profile, Canvas mở được, đã log out |
| W1-09 | Worklog tuần 1, review chéo, nộp báo cáo tuần 1 | A+B | P0 | 2 | tất cả | Worklog từng người; AI declaration cập nhật |

> Chỉ còn ít ngày đến 11/12: ưu tiên W1-06 → W1-04 → W1-05 → W1-07/08. Việc nào chưa kịp, ghi rõ trong báo cáo tuần 1.

## Tuần 2: Chức năng chính (hạn 18/12) — ~18h

Checkpoint: thành phần chính chạy; ảnh có Account ID/Region/giờ; code/template trong Git; worklog.

| ID | Task | Owner | P | Giờ | Phụ thuộc | Tiêu chí nghiệm thu / minh chứng |
|---|---|---|---|---:|---|---|
| W2-01 | Import `train.csv` vào Canvas, xem chất lượng dữ liệu, chọn cột mục tiêu | A | P0 | 1,5 | W1-07, W1-08 | Ảnh import + thống kê cột; ghi cảnh báo dữ liệu (thiếu, lệch lớp) |
| W2-02 | **Quick build**; ghi chỉ số và thời gian build | A | P0 | 2 | W2-01 | Ảnh kết quả; thông số + thời gian ghi vào bảng thí nghiệm |
| W2-03 | **Standard build** (bắt đầu sớm trong tuần) | B | P0 | 2 | W2-01 | Ảnh trạng thái/kết quả; thời gian chờ ghi riêng; log out khi chờ |
| W2-04 | Feature importance, confusion matrix; viết nhận xét | B | P0 | 2 | W2-02 | Ảnh + đoạn nhận xét bằng lời của nhóm |
| W2-05 | Batch prediction trên `test.csv`, lưu file kết quả | A | P0 | 1,5 | W2-02 | File dự đoán lưu an toàn (ngoài Lab nữa); ảnh |
| W2-06 | Studio notebook: thiết lập, đọc dữ liệu từ S3 | B | P0 | 2 | W1-07, W1-08 | Ảnh notebook chạy; notebook trong Git |
| W2-07 | Huấn luyện model tự viết, đánh giá trên **cùng** `test.csv` | A+B | P0 | 4 | W2-06 | Cùng chỉ số với Canvas; seed + tham số ghi lại |
| W2-08 | Test từng thành phần, commit, evidence, worklog | A+B | P0 | 3 | tất cả | Bảng test cập nhật; worklog |

## Tuần 3: Tích hợp, bảo mật, giám sát, tự động hoá (hạn 25/12) — ~17,5h

Checkpoint: tích hợp end-to-end; bảo mật; CloudWatch; IaC/script dựng lại; worklog.

| ID | Task | Owner | P | Giờ | Phụ thuộc | Tiêu chí nghiệm thu / minh chứng |
|---|---|---|---|---:|---|---|
| W3-01 | So sánh Canvas vs notebook (chỉ số, thời gian, công sức, chi phí) | A+B | P0 | 3 | W2-05, W2-07 | Bảng so sánh có số thật |
| W3-02 | Phân tích: đặc trưng nào quan trọng ở cả hai mô hình, lỗi thường gặp | B | P0 | 2 | W3-01 | Đoạn phân tích, có biểu đồ |
| W3-03 | Bảo mật: S3 chặn public + mã hoá, quyền tối thiểu, rà repo không có secret; ghi điểm yếu | A | P0 | 1,5 | W1-07 | Ảnh cấu hình + mục "Bảo mật" nháp |
| W3-04 | Giám sát: CloudWatch (logs/metrics/dashboard/alarm nếu quyền cho phép) | B | P1 | 2,5 | W2-02 | Ảnh dashboard/alarm hoặc ghi rõ giới hạn quyền |
| W3-05 | Automation: template CloudFormation (S3 + tag), script tách/upload dữ liệu, README dựng + dọn | A | P1 | 3 | W1-07 | Template validate được; README chạy theo được |
| W3-06 | Chi phí: xem Cost Explorer, kiểm tra tag có hiện không | B | P0 | 1,5 | W1-07 | Ảnh Cost Explorer (thời điểm ghi rõ) |
| W3-07 | Tổng hợp số liệu, biểu đồ | A+B | P0 | 2 | W3-01 | Biểu đồ dùng số thật |
| W3-08 | Evidence + worklog | A+B | P0 | 2 | tất cả | Worklog; AI declaration cập nhật |

## Tuần 4: Kiểm thử, chi phí, dọn dẹp, báo cáo, demo (hạn 01/01) — ~21h

Checkpoint: kết quả test và phân tích; báo cáo chi phí + bằng chứng dọn; báo cáo cuối, video, khai báo AI; worklog.

| ID | Task | Owner | P | Giờ | Phụ thuộc | Tiêu chí nghiệm thu / minh chứng |
|---|---|---|---|---:|---|---|
| W4-01 | Chạy test tổng thể TC01–TC12, chụp bằng chứng | A+B | P0 | 4 | W3-08 | Bảng test điền kết quả thật |
| W4-02 | Báo cáo chi phí: Cost Explorer theo dịch vụ/tag + phân tích | B | P0 | 1,5 | W4-01 | Ảnh + đoạn phân tích; "pending" nếu số chưa cập nhật |
| W4-03 | Cleanup + bằng chứng (sau khi lưu mọi thứ cần) | A | P0 | 1,5 | W4-01 | Ảnh tài nguyên đã xoá/không còn chạy |
| W4-04 | Báo cáo 15–30 trang + sơ đồ cuối (khớp thực tế) | A+B | P0 | 6 | W4-01 | Đủ cấu trúc, tự viết, có "vấn đề và bài học" |
| W4-05 | Video demo ≤ 10 phút, cả hai nói | A+B | P0 | 3 | W4-04 | Quay thật trên Console |
| W4-06 | Luyện vấn đáp (5 mục ngẫu nhiên), hỏi chéo nhau | A+B | P0 | 3 | W4-04 | Mỗi người giải thích được cả hệ thống |
| W4-07 | Rà repo (không secret), đóng gói `P<Số>_<MSSV1>_<MSSV2>`, checklist | A+B | P0 | 2 | W4-06 | Checklist mục 5 của [RUBRIC_SELF_CHECK.md](RUBRIC_SELF_CHECK.md) tick đủ |

## Ma trận kiểm thử (kết quả mong đợi, **CHƯA CHẠY**)

| ID | Kịch bản | Kết quả mong đợi |
|---|---|---|
| TC01 | Tạo Domain + user profile bằng LabRole | Thành công, không tạo IAM role mới |
| TC02 | Mở Canvas từ profile, log out | Mở được; phiên đã dừng sau khi log out |
| TC03 | Import `train.csv` | Dataset hiện đúng số dòng/cột; cột mục tiêu đúng |
| TC04 | Quick build | Có mô hình và chỉ số đánh giá |
| TC05 | Standard build | Có mô hình và chỉ số đánh giá; ghi thời gian |
| TC06 | Feature importance | Hiển thị được; nhóm giải thích được từng đặc trưng chính |
| TC07 | Batch prediction trên `test.csv` | Có file dự đoán, đủ số dòng |
| TC08 | Model notebook trên `test.csv` | Cùng định dạng/chỉ số để so sánh |
| TC09 | So sánh Canvas vs notebook | Cùng test set; không kết luận vượt quá số liệu |
| TC10 | S3 bảo mật | Chặn public, mã hoá bật, đúng tag |
| TC11 | Tag + Cost Explorer | Tài nguyên có tag; xem được chi phí theo dịch vụ (và tag nếu hiển thị) |
| TC12 | Cleanup | Không còn app/instance/endpoint chạy; ghi tài nguyên còn lại |

## Quy trình thí nghiệm

- Mỗi lần build/predict gắn **Run ID**, ngày giờ, region, dataset/phiên bản, loại build, cột mục tiêu, thời gian chạy, kết quả.
- **Cùng `train.csv`, cùng `test.csv`, cùng cột mục tiêu** cho mọi mô hình. Seed tách dữ liệu ghi cố định.
- Báo cáo chỉ số trên **test set** (không phải chỉ trên phần Canvas tự để dành).
- Không kết luận "A tốt hơn B" khi khác biệt nhỏ hoặc chưa lặp lại; nêu giới hạn (một dataset, một lần chạy...).
- Ghi chi phí kèm thời điểm; ước tính tách riêng với số liệu thật.
- Lưu kết quả gốc **trước khi cleanup**; sao lưu dữ liệu và kết quả ra ngoài Lab (Git/ổ đĩa), vì hết ngân sách là mất hết.

## Mẫu bàn giao task

Task ID / người làm / trạng thái / nhánh hoặc commit / phụ thuộc / giờ thực tế / minh chứng / AI hỗ trợ / blocker / việc tiếp theo.
