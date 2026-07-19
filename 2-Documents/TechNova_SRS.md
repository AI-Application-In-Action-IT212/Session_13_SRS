# Software Requirements Specification (SRS) 
**Project:** TechNova Smart E-Shop  
**Version:** 1.0  

---

## 1. Introduction

### 1.1 Purpose
Tài liệu này đặc tả các yêu cầu phần mềm cho dự án "TechNova Smart E-Shop". Mục đích của tài liệu là cung cấp cái nhìn toàn diện về hệ thống cho cả đội ngũ phát triển và các bên liên quan, đảm bảo rằng tất cả các yêu cầu về nghiệp vụ, chức năng và phi chức năng đều được định nghĩa rõ ràng.

### 1.2 Scope
"TechNova Smart E-Shop" là một hệ thống web bán lẻ thiết bị điện tử. Hệ thống cho phép khách hàng xem sản phẩm (điện thoại, laptop), đăng ký/đăng nhập tài khoản, quản lý giỏ hàng và thanh toán trực tuyến một cách bảo mật. Đối với nội bộ, hệ thống cung cấp một trang quản trị (Admin/Manager) giúp nhân viên kho (Staff) quản lý hàng hóa và quản lý cấp cao (Manager) theo dõi thống kê doanh thu cũng như phân quyền nhân sự.

---

## 2. Overall Description

### 2.1 Product Perspective
Hệ thống được phát triển mới hoàn toàn, chuyển đổi mô hình kinh doanh truyền thống bằng sổ sách và Excel của TechNova sang nền tảng số. Ứng dụng Backend API sẽ được xây dựng trên nền tảng Spring Boot, cung cấp dữ liệu qua RESTful API cho ứng dụng Frontend.

### 2.2 User Classes / Actors
1. **Customer (Khách hàng):** Người dùng cuối truy cập web để xem và mua hàng.
2. **Staff (Nhân viên kho):** Nhân viên nội bộ có quyền quản lý kho hàng (Thêm/Sửa/Xóa sản phẩm).
3. **Manager (Quản lý):** Cấp quản lý, có quyền xem báo cáo doanh thu và phân quyền cho nhân viên khác. Không quản lý sản phẩm. (Lưu ý: Quản lý có thể có các quyền bao trùm Staff tùy yêu cầu, nhưng theo yêu cầu thô thì Manager quản lý doanh thu và User).

---

## 3. System Models

### 3.1 Use Case Diagram

```mermaid
usecaseDiagram
    actor Customer as "Customer"
    actor Staff as "Staff"
    actor Manager as "Manager"
    
    package "Public Zone" {
        usecase "Xem sản phẩm" as UC1
        usecase "Đăng ký tài khoản" as UC2
        usecase "Đăng nhập" as UC3
    }
    
    package "Customer Zone" {
        usecase "Thêm vào giỏ hàng" as UC4
        usecase "Thanh toán" as UC5
    }
    
    package "Admin Zone" {
        usecase "Quản lý sản phẩm (Thêm, Sửa, Xóa)" as UC6
        usecase "Xem thống kê doanh thu" as UC7
        usecase "Cấp quyền nhân viên" as UC8
    }

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
    Customer --> UC5
    
    Staff --> UC6
    
    Manager --> UC7
    Manager --> UC8
```

### 3.2 Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS {
        Long id PK
        String username
        String password
        String email
    }
    
    ROLES {
        Long id PK
        String name
    }
    
    USER_ROLES {
        Long user_id FK
        Long role_id FK
    }
    
    PRODUCTS {
        Long id PK
        String name
        Double price
        Integer stock
    }
    
    ORDERS {
        Long id PK
        Long user_id FK
        Double total_amount
        String status
    }
    
    ORDER_ITEMS {
        Long id PK
        Long order_id FK
        Long product_id FK
        Integer quantity
        Double price
    }

    USERS ||--o{ USER_ROLES : has
    ROLES ||--o{ USER_ROLES : belongs_to
    USERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : included_in
```

---

## 4. Specific Requirements

### 4.1 Functional Requirements (FR)

| ID | Module | Yêu cầu chức năng | Quyền truy cập |
|----|--------|----------------------------------------------------------|----------------|
| FR1 | Auth | Khách hàng có thể đăng ký tài khoản mới. | Public |
| FR2 | Auth | Người dùng có thể đăng nhập để nhận JWT Token xác thực. | Public |
| FR3 | Product | Hệ thống hiển thị danh sách điện thoại, laptop. | Public |
| FR4 | Cart | Khách hàng (sau khi đăng nhập) có thể thêm sản phẩm vào giỏ hàng. | Customer |
| FR5 | Order | Khách hàng có thể tiến hành thanh toán giỏ hàng. | Customer |
| FR6 | Admin-Prod | Thêm, sửa, xóa thông tin sản phẩm. | Staff, Manager |
| FR7 | Admin-Rev | Xem báo cáo và thống kê doanh thu hệ thống. | Manager |
| FR8 | Admin-User | Quản lý người dùng, cấp quyền hoặc thu hồi quyền. | Manager |

*(Lưu ý: Mặc dù yêu cầu ghi "nhân viên kho quản lý sản phẩm", thiết kế thường cho phép Manager có quyền này. Cấu hình bảo mật sẽ theo `STAFF` hoặc `MANAGER`).*

### 4.2 Non-Functional Requirements (NFR)

1. **Security (Bảo mật):**
   - Không được để lộ thông tin khách hàng (Sử dụng Spring Security, mã hóa mật khẩu bằng BCrypt).
   - Xác thực và phân quyền API sử dụng JSON Web Token (JWT).
   - Ngăn chặn tuyệt đối việc Khách hàng (Customer) truy cập vào trang Admin (Lỗi 403 Forbidden).

2. **Performance & Scalability (Hiệu năng):**
   - Hệ thống dự kiến phục vụ hàng chục ngàn người truy cập cùng lúc: API phải tối ưu, thời gian phản hồi nhanh.
   - Tránh sập cơ sở dữ liệu: Tối ưu hóa truy vấn JPA/Hibernate, giải quyết triệt để vấn đề `N+1 Query` bằng `FetchType.LAZY` và `@EntityGraph`.

3. **Data Integrity (Tính toàn vẹn dữ liệu):**
   - Đảm bảo tính nhất quán của dữ liệu (Transaction) đặc biệt là trong quá trình đặt hàng và thanh toán.
   - Validation dữ liệu đầu vào: Tên sản phẩm không trống, giá > 0, email đúng định dạng.
