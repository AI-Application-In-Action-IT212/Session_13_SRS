# Nhật ký AI Prompts (Đồ án TechNova)

Dưới đây là tập hợp các chuỗi Prompt đã được sử dụng để hướng dẫn AI (đóng vai trò như Pair-Programmer & Senior BA) trong suốt quá trình hoàn thành đồ án TechNova.

## GIAI ĐOẠN 1: Phân tích Nghiệp vụ (Business Analysis)

### 1. Chuẩn hóa Yêu cầu (Requirements Elicitation)
**Prompt 1:**
> Đóng vai là một Senior Business Analyst. Khách hàng của tôi là Công ty Bán lẻ thiết bị điện tử "TechNova". Dưới đây là ghi chép thô từ buổi họp với Giám đốc: 
> *"Tôi muốn một cái hệ thống web để bán hàng. Khách hàng có thể lên đó xem điện thoại, laptop, bỏ vào giỏ hàng rồi thanh toán. Cơ mà trước khi mua họ phải đăng ký tài khoản và đăng nhập nhé. Hệ thống phải bảo mật, không được để lộ thông tin khách. Về phần nhân viên của tôi, họ cần một trang quản trị (Admin). Trong đó, nhân viên kho thì chỉ được thêm, sửa, xóa sản phẩm. Còn quản lý (Manager) thì được xem thống kê doanh thu và cấp quyền cho nhân viên khác. Khách hàng tuyệt đối không được mò vào trang của Admin. Hệ thống sau này dự kiến có hàng chục ngàn người truy cập cùng lúc nên API phải chạy nhanh, cơ sở dữ liệu không được sập."*
> Hãy bóc tách đoạn mô tả trên và liệt kê chi tiết:
> 1. Các tác nhân (Actors) tham gia vào hệ thống.
> 2. Các yêu cầu chức năng (Functional Requirements - FR).
> 3. Các yêu cầu phi chức năng (Non-functional Requirements - NFR).

### 2. Thiết kế Sơ đồ (UML Design)
**Prompt 2:**
> Dựa vào các phân tích ở trên, hãy sinh mã code `Mermaid` để vẽ một **Sơ đồ Use Case tổng quan** cho toàn hệ thống TechNova, thể hiện rõ các hành động của từng Actor (Customer, Staff, Manager).

**Prompt 3:**
> Tiếp tục sinh mã code `Mermaid` để vẽ **Sơ đồ thực thể kết nối (ERD)**. Yêu cầu có các bảng cốt lõi sau: `Users`, `Roles`, `Products`, `Orders`, `Order_Items`. Thể hiện rõ các trường dữ liệu quan trọng, khóa chính, khóa ngoại, và loại quan hệ (1-N, N-N).

### 3. Lập tài liệu Đặc tả (SRS Creation)
**Prompt 4:**
> Hãy tổng hợp các phân tích và biểu đồ vừa tạo để viết thành một tài liệu **Software Requirements Specification (SRS)** chuyên nghiệp theo chuẩn IEEE. Tài liệu cần bao gồm ít nhất các mục sau: 1. Introduction (Purpose, Scope), 2. Overall Description (Product Perspective, User Classes/Actors), 3. Specific Requirements (Functional & Non-Functional). Cung cấp ở định dạng Markdown.

---

## GIAI ĐOẠN 2: Phát triển Backend API bằng Spring Boot

### 4. Khởi tạo và Thiết kế Database (JPA/Hibernate)
**Prompt 5:**
> Đóng vai là một Java/Spring Boot Expert. Dựa trên ERD đã vẽ, hãy viết mã nguồn cho các **Class Entity** (JPA/Hibernate) bao gồm `User`, `Role`, `Product`, `Order`, và `OrderItem`.
> **Yêu cầu kỹ thuật BẮT BUỘC:** Thiết kế phải ngăn chặn triệt để bài toán N+1 Query. Tất cả quan hệ (OneToMany, ManyToOne, ManyToMany) phải dùng `FetchType.LAZY`. Đồng thời, viết mã nguồn cho `UserRepository` và `OrderRepository` có sử dụng `@EntityGraph` để fetch dữ liệu khi cần thiết thay vì truy vấn lặp.

### 5. Xây dựng luồng Bảo mật (Security & RBAC)
**Prompt 6:**
> Hãy viết code cấu hình **Spring Security 6** và **JWT (JSON Web Token)** cho dự án này. Yêu cầu: 
> 1. Sinh code cho `JwtTokenProvider`, `JwtAuthenticationFilter`, và `SecurityConfig`. 
> 2. Cấu hình phân quyền API cụ thể như sau:
>    - `/api/v1/public/**`: Ai cũng truy cập được.
>    - `/api/v1/admin/products/**`: Chỉ cho phép User có quyền `STAFF` hoặc `MANAGER`.
>    - `/api/v1/admin/users/**`: Chỉ cho phép User có quyền `MANAGER`.

**Prompt 7:**
> Hệ thống cần trả về lỗi định dạng JSON (thay vì trang HTML mặc định của Spring) khi người dùng không có quyền. Hãy viết một `CustomAccessDeniedHandler` để xử lý lỗi HTTP 403 (Forbidden) và một `CustomAuthenticationEntryPoint` để xử lý lỗi HTTP 401 (Unauthorized). Gắn chúng vào cấu hình `SecurityConfig` vừa tạo.

### 6. Phát triển Core Business Logic
**Prompt 8:**
> Cuối cùng, hãy sinh code cho các tầng **Controller, Service, và DTO** đối với Entity `Product`. 
> Yêu cầu:
> 1. Có CRUD cho Product ở Admin Controller.
> 2. Có API xem danh sách sản phẩm ở Public Controller.
> 3. Trong DTO (ví dụ `ProductRequestDTO`), bắt buộc phải sử dụng **Jakarta Validation** (Hibernate Validator) để đảm bảo: Tên sản phẩm không được để trống (NotBlank), Giá tiền phải lớn hơn 0 (Min). Bổ sung hàm xử lý @ExceptionHandler trong `@RestControllerAdvice` để bắt lỗi Validation và trả về response JSON thân thiện.
