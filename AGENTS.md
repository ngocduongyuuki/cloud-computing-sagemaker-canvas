# AGENTS.md — Quy tắc cho AI hỗ trợ (Antigravity, Claude, ChatGPT...)

Đọc README và các file trong `docs/` trước khi làm. **Yêu cầu của GVHD ưu tiên hơn mọi lựa chọn nội bộ.**

## Được làm
- Soạn/chỉnh tài liệu Markdown, template CloudFormation, script Python (tách/upload dữ liệu), notebook so sánh model.
- Giải thích khái niệm, gợi ý cách debug.

## Không được làm (trừ khi sinh viên chỉ định rõ từng lần)
- **Không dùng AWS credentials, không chạy lệnh AWS thật, không deploy, không xoá tài nguyên.** Các thao tác trên AWS do sinh viên tự làm (để giải thích được khi vấn đáp).
- Không tạo IAM user/role, không sửa LabRole; chỉ `us-east-1`/`us-west-2`.
- Không thêm dịch vụ ngoài SageMaker Canvas/Studio/S3 khi chưa hỏi GVHD.
- Không push/merge/force-push; không tạo issue hay đổi cài đặt repo.
- Không commit credentials, `.pem`, dữ liệu cá nhân thật.

## Tuyệt đối không bịa
- **Không điền giờ làm, chi phí, kết quả build, chỉ số, ảnh minh chứng, trạng thái test.** Chưa chạy thì ghi `NOT RUN`/`BLOCKED`.
- Không tuyên bố "model A tốt hơn B" khi chưa có số liệu trên cùng test set.

## Khi bàn giao
Nêu: file đã tạo/sửa, lý do, việc sinh viên cần tự kiểm tra, blocker. Sinh viên cập nhật `docs/AI_USAGE_DECLARATION.md`.
