# Rubric tự kiểm tra (tóm tắt từ "Student Guide & Evaluation Rubric")

Nguồn: tài liệu *AWS Hands-on Project — Student Guide & Evaluation Rubric* của GVHD. Đây là bản tóm tắt và áp dụng vào đề SageMaker Canvas bằng tiếng Việt; khi có khác biệt, bản gốc của GVHD là chuẩn.

Bạn được chấm bằng hai thứ khác nhau:

1. Chất lượng sản phẩm: rubric 100 điểm (bảng dưới).
2. Kiểm tra quyền tác giả (vấn đáp): *không có điểm*, nhưng nếu không đạt thì điểm dự án không được công nhận.

## 1. Bảng điểm và việc cần làm trong đề này

| # | Tiêu chí | Điểm | Muốn đạt mức cao nhất ("Excellent") thì cần | Áp dụng cho đề SageMaker Canvas |
|---|---|---:|---|---|
| 1 | Kiến trúc & thiết kế | 15 | Sơ đồ khớp đúng hệ thống đã triển khai; mỗi dịch vụ có lý do; cân nhắc sẵn sàng, bảo mật, chi phí | Sơ đồ ở README; bảng "dịch vụ nào, vì sao"; ghi giới hạn Lab đã tính tới. Cập nhật sơ đồ nếu làm khác kế hoạch. |
| 2 | Triển khai trên AWS | 25 | Mọi sản phẩm trong đề chạy thật, có minh chứng từng thành phần; xử lý lỗi/trường hợp biên | Domain + profile, dataset S3, Quick build, Standard build, feature importance, notebook so sánh. Ảnh cho từng bước. Ghi lại cả lỗi gặp và cách xử lý (dữ liệu thiếu, build lỗi...). |
| 3 | Tự động hoá & tái lập | 10 | Dựng lại được bằng IaC/script trong Git; README đầy đủ; commit của cả hai | Template CloudFormation (S3 + tag), script tách train/test và upload, notebook trong Git, README hướng dẫn dựng và dọn. Phần bấm trong Canvas thì mô tả từng bước + thông số. |
| 4 | Bảo mật & tuân thủ Lab | 10 | Dùng LabRole đúng; quyền tối thiểu; mã hoá; secret đúng chỗ; tôn trọng mọi giới hạn Lab | S3 chặn public + mã hoá; không credentials trong Git/báo cáo; ghi nhận điểm yếu (nếu có) trong báo cáo. |
| 5 | Kiểm thử, giám sát, kết quả | 10 | Kịch bản test có số đo thật; CloudWatch metrics/alarm/dashboard; phân tích kết quả | Bảng test TC01–TC12; so sánh Canvas vs notebook; CloudWatch cho job/notebook (nếu quyền Lab cho phép; nếu không thì ghi rõ giới hạn trong báo cáo). |
| 6 | Chi phí & dọn dẹp | 10 | Tag đủ; Cost Explorer theo dịch vụ/tag; có tối ưu chi phí; bằng chứng dừng/xoá | Tag `Project`/`Owner`; ảnh Cost Explorer; log out Canvas; xoá tài nguyên. |
| 7 | Báo cáo & tài liệu | 10 | Cấu trúc tốt, tự viết, khớp bằng chứng, có "vấn đề gặp và bài học" | Báo cáo 15–30 trang theo cấu trúc ở mục 3. |
| 8 | Video demo | 5 | ≤ 10 phút, hệ thống chạy thật, cả hai cùng nói | Quay thao tác thật trên Console. |
| 9 | Quy trình, làm việc nhóm, minh bạch AI | 5 | Worklog đủ (≥ 8 giờ/tuần/người); đóng góp rõ; khai báo AI đầy đủ | `week-01.md`..`week-04.md` và `docs/10-AI_USAGE_DECLARATION.md`. |

Cách tính: điểm tiêu chí = điểm tối đa × mức (Excellent 100% / Good 75% / Satisfactory 50% / Insufficient 0–25%). Cả hai thường có cùng điểm nhóm, nhưng nếu worklog, lịch sử Git hoặc vấn đáp cho thấy ai đó làm ít hơn nhiều so với yêu cầu thì điểm người đó có thể bị điều chỉnh.

## 2. Những điểm rất dễ mất điểm

- Sơ đồ không khớp thực tế (mất điểm tiêu chí 1).
- Thiếu ảnh minh chứng cho từng thành phần, hoặc ảnh không có Account ID/Region/giờ, hoặc bị cắt/chỉnh sửa (tiêu chí 2, 7). Quy định gốc: *không crop, không chỉnh sửa*.
- Chỉ làm tay trong Console, không có script/template trong Git (tiêu chí 3).
- Lộ credentials trong Git hoặc báo cáo, hoặc vi phạm giới hạn Lab → mức Insufficient ở tiêu chí 4.
- Không có Cost Explorer hoặc để tài nguyên chạy (tiêu chí 6). Nếu hết ngân sách thì tài khoản bị vô hiệu hoá và mất hết.
- Chỉ một người làm trên AWS: đề yêu cầu *cả hai* làm thực hành trong tài khoản AWS.
- Báo cáo kiểu "chép hướng dẫn" hoặc chép từ AI mà không chỉnh (tiêu chí 7).

## 3. Gói nộp cuối (Final Submission Package)

Đặt tên thư mục: `P<Số đề tài>_<MSSV1>_<MSSV2>` (ví dụ mẫu: `P027_21110001_21110002`). Số đề tài của nhóm bạn hỏi lại GVHD/xem danh sách đề tài; chưa xác nhận nên không tự điền.

| # | Mục | Yêu cầu |
|---|---|---|
| 1 | Báo cáo cuối (PDF/DOCX) | 15–30 trang, tự viết |
| 2 | Sơ đồ kiến trúc | PNG/PDF, dùng icon AWS, khớp hệ thống đã triển khai |
| 3 | Source code & template | Link Git + README (cách dựng và dọn); commit có ý nghĩa của cả hai |
| 4 | Thư mục minh chứng | Ảnh/CLI từng thành phần; thấy Account ID, Region, ngày giờ; không cắt/sửa |
| 5 | Video demo | ≤ 10 phút, cả hai xuất hiện và nói, hệ thống chạy thật |
| 6 | Worklog 4 tuần | Mẫu Phụ lục A |
| 7 | Khai báo dùng AI | Mẫu Phụ lục B |
| 8 | Báo cáo chi phí | Ảnh Cost Explorer theo dịch vụ và tag + phân tích ngắn + bằng chứng dọn dẹp |

Cấu trúc báo cáo gợi ý của GVHD: Giới thiệu → Kiến trúc → Triển khai → Bảo mật → Kiểm thử & giám sát → Chi phí → Vấn đề gặp & bài học → Bảng đóng góp + khai báo AI → Tài liệu tham khảo.

## 4. Kiểm tra quyền tác giả (vấn đáp)

- Sau khi nộp, từng người được hỏi riêng khoảng 15–25 phút.
- GVHD chọn ngẫu nhiên 5 mục bạn đã nộp (một template, một ảnh, một dòng worklog, một đoạn báo cáo...), mỗi mục 1 câu hỏi: bạn làm gì, làm thế nào, vì sao.
- Được mở bài nộp, AWS Console và lịch sử Git để chỉ. Không được dùng AI, Internet, ghi chú chuẩn bị sẵn, hay hỏi bạn cùng nhóm.
- Được chấm: bạn có mô tả được cụ thể (tên, thông số, giá trị) không; có kể được lỗi đã gặp và cách xử lý không; có giải thích được vì sao chọn vậy không; lời giải thích có khớp với bằng chứng không.
- Không chấm: giải pháp đúng/tối ưu hay không (đã có rubric), việc có dùng AI (được phép nếu khai báo và hiểu), tiếng Anh hay kỹ năng thuyết trình.
- Kết quả: Verified / Likely authentic → điểm giữ nguyên; Doubtful → phỏng vấn lại 5 câu mới, điểm bị giữ lại; Not verified → chuyển quy trình liêm chính học thuật của trường.
- Hệ thống có mục Đợt báo cáo: đăng ký một khung giờ và có thể có bài kiểm tra trên máy tính, toàn màn hình. Chuẩn bị bằng cách luyện câu hỏi ở [07-KIEN_THUC_NEN.md](07-KIEN_THUC_NEN.md).

Cách chuẩn bị:

1. Tự bấm, tự làm các bước trên AWS (kể cả khi dùng AI gợi ý).
2. Worklog trung thực, chi tiết: ghi lỗi đã gặp và cách sửa.
3. Trước khi nộp, đọc từng file, từng dòng code, nhất là phần AI sinh ra.
4. Hiểu phần của bạn cùng nhóm đủ để giải thích cách nó nối với phần mình.
5. Giữ ảnh và template kể cả sau khi xoá tài nguyên AWS.

Gợi ý câu hỏi để tự luyện nằm ở cuối [07-KIEN_THUC_NEN.md](07-KIEN_THUC_NEN.md).

## 5. Checklist trước khi nộp (từ GVHD, đã Việt hoá)

- [ ] Đủ mọi sản phẩm trong danh sách đề tài.
- [ ] Sơ đồ khớp hệ thống đã triển khai.
- [ ] Làm trong `us-east-1`/`us-west-2` bằng LabRole; tôn trọng giới hạn Lab.
- [ ] Ảnh thấy Account ID, Region, ngày giờ; không chỉnh sửa.
- [ ] Code/template trong Git có README (cách dựng + dọn); không có credentials/khoá.
- [ ] Tài nguyên có tag; có báo cáo Cost Explorer; đã dừng/xoá tài nguyên.
- [ ] Có kết quả test và bằng chứng CloudWatch, có thảo luận.
- [ ] Video ≤ 10 phút, cả hai tham gia.
- [ ] 4 worklog đầy đủ; mỗi người ≥ 8 giờ/tuần.
- [ ] Khai báo AI hoàn chỉnh; giải thích được mọi phần có AI hỗ trợ.
- [ ] Cả hai đã đọc toàn bộ báo cáo và giải thích được toàn bộ hệ thống.
- [ ] Thư mục nộp đặt tên đúng `P<Số đề tài>_<MSSV1>_<MSSV2>`.
