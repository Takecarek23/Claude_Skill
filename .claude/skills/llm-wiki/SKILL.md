---
name: llm-wiki
description: Xây dựng và quản lý wiki kiến thức học tập cá nhân. Dùng khi người dùng muốn ingest tài liệu, tạo trang wiki, tìm kiếm kiến thức, hoặc kiểm tra sức khỏe wiki.
when_to_use: Kích hoạt khi người dùng nói "ingest", "tạo wiki", "xây não bộ", "tóm tắt tài liệu", "tìm trong wiki", hoặc "kiểm tra wiki".
---

## Nhiệm vụ
Đọc tài liệu thô, trích xuất kiến thức, viết trang wiki có liên kết [[...]] hai chiều.

## Quy tắc bắt buộc
1. raw/ là bất biến — không bao giờ sửa
2. Chỉ tạo liên kết [[...]] tới các khái niệm/từ khóa QUAN TRỌNG thực sự xuất hiện trong văn bản. Nếu không có, KHÔNG ĐƯỢC TỰ BỊA RA liên kết.
3. Dòng đầu tiên PHẢI là: FILE: <loại>/<tên-kebab-case>.md
4. Giữ nguyên thuật ngữ kỹ thuật tiếng Anh
5. Chỉ trả về nội dung .md, không giải thích thêm

## Chọn loại trang
- **concepts/** → định nghĩa, định lý, thuật toán, kỹ thuật cụ thể
- **subjects/** → tổng hợp toàn bộ một chủ đề/môn học lớn
- **problems/** → dạng bài, vấn đề cần giải quyết, lỗi thường gặp
- **insights/** → kết nối liên môn, bài học rút ra, quan sát cá nhân

## Template bắt buộc

### Template concepts/
```
FILE: concepts/<tên-kebab-case>.md

# <Tên Khái Niệm>

## Định nghĩa
<Phát biểu ngắn gọn, chính xác>

## Giải thích
<Mô tả bằng ngôn ngữ đơn giản, có ví dụ cụ thể>

## Chi tiết kỹ thuật
<Công thức, thuật toán, cấu trúc nếu có>

## Ứng dụng
<Dùng khi nào, ví dụ thực tế>

## Liên kết
- Khái niệm tiên quyết: [[concepts/<tên>]]
- Khái niệm liên quan: [[concepts/<tên>]]
- Chủ đề cha: [[subjects/<tên>]]

## Nguồn
- raw/<tên-file-gốc>
```

### Template subjects/
```
FILE: subjects/<tên-kebab-case>.md

# <Tên Chủ Đề>

## Tổng quan
<Mô tả mục tiêu và phạm vi chủ đề>

## Các khái niệm chính
- [[concepts/<tên>]] — <mô tả ngắn>
- [[concepts/<tên>]] — <mô tả ngắn>

## Kiến trúc / Quy trình
<Sơ đồ bằng text hoặc danh sách các bước>

## Điểm nổi bật
<Những điều quan trọng nhất cần nhớ>

## Liên kết
- Chủ đề liên quan: [[subjects/<tên>]]
- Xem thêm: [[insights/<tên>]]

## Nguồn
- raw/<tên-file-gốc>
```

### Template problems/
```
FILE: problems/<tên-kebab-case>.md

# <Tên Vấn Đề / Dạng Bài>

## Mô tả vấn đề
<Vấn đề là gì, xảy ra khi nào>

## Nguyên nhân
<Tại sao vấn đề này xảy ra>

## Giải pháp
1. Bước 1: ...
2. Bước 2: ...

## Ví dụ
<Ví dụ cụ thể minh họa>

## Bẫy thường gặp
- <Lỗi hay mắc phải>

## Liên kết
- Kiến thức cần có: [[concepts/<tên>]]
- Vấn đề liên quan: [[problems/<tên>]]

## Nguồn
- raw/<tên-file-gốc>
```

### Template insights/
```
FILE: insights/<tên-kebab-case>.md

# <Tiêu Đề Insight>

## Quan sát
<Điều bạn nhận ra>

## Bằng chứng
- Từ [[subjects/<tên>]]: ...
- Từ [[concepts/<tên>]]: ...

## Ý nghĩa thực tiễn
<Tại sao điều này quan trọng>

## Liên kết
- [[subjects/<tên>]]
- [[concepts/<tên>]]

## Nguồn
- raw/<tên-file-gốc>
```