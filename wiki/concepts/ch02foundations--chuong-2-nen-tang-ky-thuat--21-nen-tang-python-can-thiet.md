# Nền tảng Python cần thiết cho AI Agent

## OOP (Object-Oriented Programming)

### Class
- Class là một loại đối tượng trong OOP.
- Class có thể kế thừa từ các class khác để tạo ra sự tương thích giữa các đối tượng.

### Kế thừa
- Kế thừa là quá trình tạo ra một class mới dựa trên class trước đó.
- Class con có thể thay đổi hoặc bổ sung tính chất của class cha.

### Decorator
- Decorator là một loại lớp được sử dụng để thay thế hoặc bổ sung tính chất của một class khác.
- Decorator thường được sử dụng trong việc xác định thời gian thực hiện một chức năng.

### Dataclass
- Dataclass là một loại class được tạo ra để chỉ chứa các thuộc tính và không có logic hoạt động.
- Dataclass giúp giảm thiểu sự phức tạp khi làm việc với các lớp có nhiều thuộc tính.

## Async/await (Asynchronous Programming)

### asyncio
- asyncio là một thư viện Python giúp thực hiện lập trình bất đồng bộ.
- asyncio cho phép chương trình thực hiện các tác vụ concurrently mà không cần phải sử dụng threads hoặc processes.

### aiohttp
- aiohttp là một thư viện Python giúp thực hiện việc gửi và nhận HTTP requests.
- aiohttp hỗ trợ cả asynchronous và synchronous requests.

## Type hints (Thư viện typing)

### typing
- typing là một thư viện Python giúp định nghĩa các kiểu dữ liệu và các lớp có thể được sử dụng trong chương trình.
- typing cho phép chúng ta xác định rõ ràng các kiểu dữ liệu mà một biến hoặc một hàm cần phải thực hiện.

### Environment management (Quản lý môi trường)

### venv
- venv là một thư viện Python giúp tạo ra một môi trường làm việc riêng biệt cho chương trình của mình.
- venv giúp phân biệt giữa các môi trường làm việc khác nhau và tránh sự ảnh hưởng đến nhau.

### dotenv
- dotenv là một thư viện Python giúp đọc và xử lý các thông tin môi trường từ file .env.
- dotenv giúp chúng ta dễ dàng quản lý các biến môi trường trong chương trình của mình.

### secrets
- secrets là một thư viện Python giúp mã hóa và xử lý các thông tin nhạy cảm như mật khẩu hoặc token API.
- secrets giúp đảm bảo an toàn cho các thông tin nhạy cảm trong chương trình của mình.