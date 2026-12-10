# Task Breakdown

Kế hoạch chi tiết, chưa phải tiến độ thực tế. Tất cả task bắt đầu ở trạng thái TODO; chỉ chuyển DONE khi đạt tiêu chí nghiệm thu và có minh chứng.

## Quy ước

Kế hoạch chi tiết, chưa phải tiến độ thực tế. Mọi task bắt đầu ở trạng thái TODO, chỉ chuyển DONE khi đạt tiêu chí nghiệm thu và có minh chứng.

- Dẫn: A là Dương Thị Như Ngọc (nhóm trưởng), B là Nguyễn Thị Thuý Vân. Đây là đề xuất phân công, nhóm tự chỉnh. A+B là làm chung.
- Giờ: kế hoạch xếp mỗi sinh viên đúng 8,0 giờ mỗi tuần (hai cột Giờ Ngọc và Giờ Vân), tổng 16 giờ công mỗi tuần. Thời gian chờ máy chạy (ví dụ Standard build) không tính vào giờ. Đây là kế hoạch, không phải worklog; worklog ghi giờ thực tế và mỗi người phải đạt ít nhất 8 giờ mỗi tuần.
- Cả hai đều phải thao tác thật trong AWS và giải thích được toàn bộ hệ thống. Người không dẫn task vẫn làm hoặc review phần của mình theo cột giờ.
- Trạng thái: TODO, IN PROGRESS, BLOCKED, REVIEW, DONE. Ưu tiên: P0 bắt buộc, P1 hỗ trợ nhưng có điểm ở rubric nên vẫn làm, P2 tuỳ chọn.
- Không điền trước giờ, chi phí, kết quả build.

## Tuần 1: Nền tảng (mốc 11/12, 15:00) — Ngọc 8,0 giờ, Vân 8,0 giờ

Checkpoint của giảng viên: sơ đồ v1 và danh sách dịch vụ kèm lý do; repo Git; kế hoạch tag; tài nguyên đầu tiên (VPC, S3, dùng LabRole); worklog tuần 1.

| ID | Task | Dẫn | P | Giờ Ngọc | Giờ Vân | Phụ thuộc | Nghiệm thu và minh chứng |
|---|---|---|---|---:|---:|---|---|
| W1-01 | Đọc đề và rubric, chốt phân công, tạo repo, đẩy tài liệu khung | A | P0 | 1,0 | 0,5 | — | Repo có README và docs; cả hai có commit |
| W1-02 | Ghi chú kiến thức: AutoML, Domain, Canvas, Studio, Quick và Standard build, chỉ số đánh giá | B | P0 | 0,5 | 1,5 | — | Ghi chú tiếng Việt, giải thích được bằng lời |
| W1-03 | Ghi chú S3, LabRole, tag, Cost Explorer và kế hoạch tag (docs/05-TAG_PLAN.md) | A | P0 | 1,5 | 0,5 | — | Có kế hoạch tag Project và Owner |
| W1-04 | Chọn bài toán và dataset, kiểm tra giấy phép, tách train.csv và test.csv | A | P0 | 1,5 | 1,0 | W1-02 | Mô tả dataset (nguồn, số dòng, số cột, cột mục tiêu, tỷ lệ lớp); seed tách dữ liệu được ghi lại |
| W1-05 | Sơ đồ kiến trúc v1 và bảng dịch vụ kèm lý do | B | P0 | 0,5 | 1,5 | W1-02, W1-03 | Sơ đồ PNG hoặc PDF dùng icon AWS; bảng dịch vụ trong docs/06-DICH_VU_VA_LY_DO.md |
| W1-06 | Lab preflight: Start Lab, xác nhận Account và Region, thử mở SageMaker, ghi quyền và ngân sách | A+B | P0 | 0,5 | 0,5 | — | Ảnh có Account ID, Region, giờ; BLOCKED kèm ảnh lỗi nếu bị chặn |
| W1-07 | Tạo S3 bucket (chặn public, mã hoá, tag) và upload train.csv | A | P0 | 1,0 | 0,5 | W1-04, W1-06 | Ảnh bucket, cấu hình chặn public, mã hoá và tag |
| W1-08 | Kiểm tra VPC mặc định và subnet, dùng LabRole, tạo Domain và user profile, mở Canvas, log out | B | P0 | 0,5 | 1,5 | W1-06 | Ảnh VPC, LabRole, Domain, Canvas đã log out; BLOCKED kèm ảnh lỗi nếu bị chặn |
| W1-09 | Worklog tuần 1, khai báo AI, review chéo, nộp báo cáo tuần 1 | A | P0 | 1,0 | 0,5 | tất cả | Worklog từng người; báo cáo đã nộp trên hệ thống |

## Tuần 2: Chức năng chính (mốc 18/12, 15:00) — Ngọc 8,0 giờ, Vân 8,0 giờ

Checkpoint: thành phần chính chạy thật; ảnh có Account ID, Region, giờ; code và template trong Git; worklog.

| ID | Task | Dẫn | P | Giờ Ngọc | Giờ Vân | Phụ thuộc | Nghiệm thu và minh chứng |
|---|---|---|---|---:|---:|---|---|
| W2-01 | Import train.csv vào Canvas, xem chất lượng dữ liệu, chọn cột mục tiêu | A | P0 | 1,0 | 0,5 | W1-07, W1-08 | Ảnh import và thống kê cột; ghi cảnh báo dữ liệu (thiếu, lệch lớp) |
| W2-02 | Quick build, ghi chỉ số và thời gian | A | P0 | 1,0 | 0,5 | W2-01 | Ảnh kết quả; thông số và thời gian ghi vào bảng thí nghiệm |
| W2-03 | Standard build (bắt đầu sớm trong tuần), ghi chỉ số và thời gian | B | P0 | 0,5 | 1,0 | W2-01 | Ảnh trạng thái và kết quả; thời gian chờ ghi riêng; log out khi chờ |
| W2-04 | Feature importance, confusion matrix, viết nhận xét | B | P0 | 0,5 | 1,0 | W2-02 | Ảnh và đoạn nhận xét bằng lời của nhóm |
| W2-05 | Batch prediction trên test.csv, lưu file kết quả | A | P0 | 1,0 | 0,5 | W2-02 | File dự đoán lưu an toàn (cả ngoài Lab); ảnh |
| W2-06 | Studio notebook: thiết lập, đọc dữ liệu từ S3 | B | P0 | 0,5 | 1,0 | W1-07, W1-08 | Ảnh notebook chạy; notebook trong Git |
| W2-07 | Huấn luyện mô hình tự viết, đánh giá trên cùng test.csv | A+B | P0 | 1,5 | 1,5 | W2-06 | Cùng chỉ số với Canvas; seed và tham số ghi lại |
| W2-08 | Test từng thành phần, commit, evidence, worklog, nộp báo cáo tuần 2 | A+B | P0 | 1,0 | 1,0 | tất cả | Bảng test cập nhật; worklog; báo cáo đã nộp |
| W2-09 | Review chéo, giải thích cho nhau toàn bộ hệ thống | A+B | P0 | 1,0 | 1,0 | W2-08 | Mỗi người tự giải thích được các bước đã làm |

## Tuần 3: Tích hợp, bảo mật, giám sát, tự động hoá (mốc 25/12, 15:00) — Ngọc 8,0 giờ, Vân 8,0 giờ

Checkpoint: tích hợp end-to-end; bảo mật; CloudWatch; IaC hoặc script dựng lại; worklog.

| ID | Task | Dẫn | P | Giờ Ngọc | Giờ Vân | Phụ thuộc | Nghiệm thu và minh chứng |
|---|---|---|---|---:|---:|---|---|
| W3-01 | So sánh Canvas và notebook (chỉ số, thời gian, công sức, chi phí) | A+B | P0 | 1,0 | 1,0 | W2-05, W2-07 | Bảng so sánh có số thật |
| W3-02 | Phân tích đặc trưng quan trọng, lỗi thường gặp, biểu đồ | B | P0 | 0,5 | 1,5 | W3-01 | Đoạn phân tích có biểu đồ |
| W3-03 | Bảo mật: S3, quyền, rà repo không có bí mật, ghi điểm yếu | A | P1 | 1,5 | 0,5 | W1-07 | Ảnh cấu hình; mục Bảo mật nháp |
| W3-04 | Giám sát CloudWatch (log, metric, dashboard, alarm nếu quyền cho phép) | B | P1 | 0,5 | 1,5 | W2-02 | Ảnh hoặc ghi rõ giới hạn quyền |
| W3-05 | Tự động hoá: template CloudFormation (S3 và tag), script tách và upload, README dựng và dọn | A | P1 | 2,0 | 1,0 | W1-07 | Template kiểm tra cú pháp được; README làm theo được |
| W3-06 | Chi phí: xem Cost Explorer, kiểm tra tag có hiện không | B | P0 | 0,5 | 1,0 | W1-07 | Ảnh Cost Explorer (ghi rõ thời điểm) |
| W3-07 | Tổng hợp số liệu, biểu đồ, cập nhật sơ đồ cho khớp thực tế | A+B | P0 | 1,0 | 0,5 | W3-01 | Biểu đồ dùng số thật; sơ đồ khớp hệ thống |
| W3-08 | Evidence, worklog, khai báo AI, nộp báo cáo tuần 3 | A+B | P0 | 1,0 | 1,0 | tất cả | Worklog; báo cáo đã nộp |

## Tuần 4: Kiểm thử, chi phí, dọn dẹp, báo cáo, demo (mốc 01/01/2027, 15:00) — Ngọc 8,0 giờ, Vân 8,0 giờ

Checkpoint: kết quả test và phân tích; báo cáo chi phí và bằng chứng dọn dẹp; báo cáo cuối, video, khai báo AI; worklog. Tuần này khối lượng chặt: viết dần các phần báo cáo từ tuần 1 đến tuần 3 để tuần 4 chỉ tổng hợp.

| ID | Task | Dẫn | P | Giờ Ngọc | Giờ Vân | Phụ thuộc | Nghiệm thu và minh chứng |
|---|---|---|---|---:|---:|---|---|
| W4-01 | Chạy test tổng thể TC01 đến TC12, chụp bằng chứng | A+B | P0 | 1,0 | 1,0 | W3-08 | Bảng test điền kết quả thật |
| W4-02 | Báo cáo chi phí: Cost Explorer theo dịch vụ và tag, phân tích | B | P0 | 0,5 | 0,5 | W4-01 | Ảnh và đoạn phân tích; ghi pending nếu số chưa cập nhật |
| W4-03 | Cleanup và bằng chứng (sau khi lưu mọi thứ cần) | A | P0 | 0,5 | 0,5 | W4-01 | Ảnh tài nguyên đã xoá hoặc không còn chạy |
| W4-04 | Báo cáo cuối (15 đến 30 trang) và sơ đồ cuối | A+B | P0 | 3,0 | 3,0 | W4-01 | Đủ cấu trúc, tự viết, có vấn đề gặp và bài học |
| W4-05 | Video demo tối đa 10 phút, cả hai cùng nói | A+B | P0 | 1,0 | 1,0 | W4-04 | Quay thao tác thật trên Console |
| W4-06 | Luyện vấn đáp, hỏi chéo nhau | A+B | P0 | 1,0 | 1,0 | W4-04 | Mỗi người giải thích được cả hệ thống |
| W4-07 | Rà repo (không bí mật), đóng gói thư mục nộp, nộp báo cáo tuần 4 và hồ sơ lưu trữ (trưởng nhóm) | A | P0 | 1,0 | 1,0 | W4-06 | Checklist cuối trong 01-RUBRIC_SELF_CHECK.md đã tick đủ |

## Ma trận kiểm thử (kết quả mong đợi, CHƯA CHẠY)

| ID | Kịch bản | Kết quả mong đợi |
|---|---|---|
| TC01 | Tạo Domain và user profile bằng LabRole trên VPC mặc định | Thành công, không tạo IAM role mới |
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

- Mỗi lần build/predict gắn Run ID, ngày giờ, region, dataset/phiên bản, loại build, cột mục tiêu, thời gian chạy, kết quả.
- Cùng `train.csv`, cùng `test.csv`, cùng cột mục tiêu cho mọi mô hình. Seed tách dữ liệu ghi cố định.
- Báo cáo chỉ số trên test set (không phải chỉ trên phần Canvas tự để dành).
- Không kết luận "A tốt hơn B" khi khác biệt nhỏ hoặc chưa lặp lại; nêu giới hạn (một dataset, một lần chạy...).
- Ghi chi phí kèm thời điểm; ước tính tách riêng với số liệu thật.
- Lưu kết quả gốc trước khi cleanup; sao lưu dữ liệu và kết quả ra ngoài Lab (Git/ổ đĩa), vì hết ngân sách là mất hết.

## Mẫu bàn giao task

Task ID / người làm / trạng thái / nhánh hoặc commit / phụ thuộc / giờ thực tế / minh chứng / AI hỗ trợ / blocker / việc tiếp theo.
