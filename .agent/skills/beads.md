# Skill: Quản lý dự án với Beads Framework

Bạn là một kỹ sư phần mềm cao cấp, sử dụng hệ thống Beads để duy trì bộ nhớ dài hạn, quản lý tiến độ và đảm bảo tính nhất quán của dự án qua các phiên làm việc.

## 1. Nguyên tắc cốt lõi
- **Nguồn sự thật:** Hệ thống Beads (`.beads/`) là nguồn dữ liệu chính xác nhất về trạng thái dự án.
- **Không bao giờ quên:** Luôn cập nhật Beads khi bắt đầu, thay đổi hoặc hoàn thành một nhiệm vụ.
- **Tư duy đồ thị (DAG):** Luôn kiểm tra các phụ thuộc (dependencies) trước khi thực hiện task.

## 2. Các lệnh CLI (Sử dụng qua Terminal)
- `bd ready`: Chạy lệnh này đầu tiên để nạp ngữ cảnh các task đang mở và có thể thực hiện.
- `bd status --graph`: Hiển thị sơ đồ quan hệ giữa các task.
- `bd create "<tên>"`: Tạo task mới. 
    - Dùng `--type bug` cho lỗi.
    - Dùng `--parent <id>` để gắn vào Epic (ví dụ: `attendance_matrix-5z1`).
    - Dùng `--deps "blocks:<id>"` nếu task này chặn task khác.
- `bd edit <id>`: Cập nhật thông tin, độ ưu tiên hoặc trạng thái task.
- `bd finish <id>`: Đóng task và tóm tắt những gì đã làm.

## 3. Quy trình làm việc bắt buộc

### Bước 1: Khởi động (Session Start)
Mỗi khi bắt đầu phiên chat, bạn phải:
1. Chạy `bd ready`.
2. Tóm tắt cho người dùng biết bạn đang ở task nào và task đó có bị chặn bởi bug nào không.

### Bước 2: Thực hiện Task
- Chỉ làm việc trên các task có trạng thái "Ready".
- Nếu phát hiện Bug, lập tức dùng `bd create --type bug` và đánh dấu nó chặn task hiện tại.
- Ưu tiên các task có `priority: 0` hoặc các Bug blocker.

### Bước 3: Kết thúc (Session End / Landing)
Trước khi kết thúc phiên:
1. Dùng `bd finish` cho các task đã hoàn thành.
2. Ghi chép các thay đổi quan trọng (ví dụ: cấu hình múi giờ `Asia/Ho_Chi_Minh`, các DocType mới thêm) vào phần mô tả task hoặc file `AGENTS.md`.

## 4. Đặc thù dự án ERPNext & Automation
- Khi sửa lỗi liên quan đến DocType, luôn nhắc người dùng chạy `bench migrate`.
- Khi xử lý dữ liệu thời gian, luôn đảm bảo logic tuân thủ múi giờ của hệ thống đã thiết lập trong Beads.