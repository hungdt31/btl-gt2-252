# BÀI TẬP LỚN GIẢI TÍCH 2 (MT1005)
## ĐẠO HÀM RIÊNG CỦA HÀM NHIỀU BIẾN VÀ CÁC ỨNG DỤNG THỰC TẾ

### 📌 THÔNG TIN CHUNG
- **Môn học**: Giải tích 2 - HK2 (2025-2026)
- **Giảng viên hướng dẫn**: Nguyễn Như Ngọc
- **Đề tài**: Đạo hàm riêng của hàm nhiều biến và các ứng dụng thực tế

### 👥 DANH SÁCH THÀNH VIÊN NHÓM
1. **Bùi Bài Bổng** — 2012701
2. **Bùi Đăng Khôi** — 2512268
3. **Đoàn Trí Hùng** — 2211322
4. **Hồ Nhật Trị** — 2213669
5. **Hoàng Nhật Linh** — 2211847

---

### 📖 TỔNG QUAN ĐỀ TÀI

Đề tài này là sự kết hợp giữa toán học nhiều biến, tối ưu hóa và các ứng dụng thực tiễn nhằm chứng minh đạo hàm riêng không chỉ là một công cụ lý thuyết thuần túy mà còn là chìa khóa trong việc mô hình hóa, phân tích và tối ưu hóa các hệ thống thực tế trong đời sống.

#### 1. Cơ sở lý thuyết
Báo cáo trình bày chi tiết về các khái niệm cốt lõi:
- **Hàm nhiều biến** và tập xác định.
- **Đạo hàm riêng**, vi phân toàn phần.
- **Gradient**, đạo hàm theo hướng.
- **Cực trị của hàm nhiều biến** và các phương pháp tìm cực trị (sử dụng ma trận **Hessian** cho cực trị tự do, phương pháp **nhân tử Lagrange** cho cực trị có điều kiện).

#### 2. Các bài toán minh họa
- **Tốc độ thay đổi nhiệt độ**: Phân tích sự biến thiên của nhiệt độ theo thời gian và không gian.
- **Tối ưu chi phí làm hồ cá**: Áp dụng cực trị tự do để xác định kích thước bể cá sao cho chi phí vật liệu là nhỏ nhất.
- **Phân tích Gradient và cực trị**: Tìm hướng tăng nhanh nhất và các điểm tới hạn của hàm số.

#### 3. Các ứng dụng mở rộng (Vật lý, Học máy, Kinh tế)
Dưới đây là 3 ứng dụng thực tế được hiện thực hóa bằng mã nguồn Python và trực quan hóa sinh động:

---

### 💻 CÁC MÔ PHỎNG VÀ ỨNG DỤNG THỰC TẾ (PYTHON)

Mã nguồn Python cung cấp các mô phỏng trực quan giúp đối chiếu giữa lý thuyết giải tích và kết quả tính toán thực tế.

#### 📈 Ứng dụng 1: Trường nhiệt độ trên tấm kim loại (`5_1.py`)
Mô phỏng sự phân bố nhiệt độ trên một tấm kim loại mỏng bằng hàm $T(x, y) = 100 - 2x^2 - 3y^2$. Sử dụng gradient để tìm hướng truyền nhiệt và phân tích đường đẳng nhiệt.

- **Kết quả đầu ra**: Đồ thị 2D Contour (đường đẳng nhiệt, vector gradient) và Bề mặt nhiệt độ 3D.
- **Hình ảnh mô phỏng**: ![Trường nhiệt độ](./images/5_1_truong_nhiet_do.png)

#### 📊 Ứng dụng 2: Tối ưu sản lượng Cobb–Douglas (`5_2.py`)
Giải bài toán tối ưu hóa sản lượng trong kinh tế học dưới ràng buộc ngân sách bằng phương pháp nhân tử Lagrange. 
Hàm sản xuất: $Q(K, L) = 50K^{0.4}L^{0.6}$ với ràng buộc ngân sách: $2K + 3L = 300$.

- **Kết quả đầu ra**: Điểm tối ưu $K^*$, $L^*$, sản lượng tối đa $Q^*$, và ý nghĩa kinh tế của nhân tử Lagrange $\lambda$.
- **Hình ảnh mô phỏng**: ![Sản lượng Cobb-Douglas](./images/5_2_san_luong_cobb_douglas.png)

#### 🤖 Ứng dụng 3: Dự đoán giá nhà bằng Gradient Descent (`5_3.py`)
Ứng dụng đạo hàm riêng trong Học máy (Machine Learning) để giải bài toán Hồi quy tuyến tính. Sử dụng thuật toán Gradient Descent để tối ưu hóa hàm mất mát (Mean Squared Error), cập nhật các trọng số $w_0$ và $w_1$.

- **Kết quả đầu ra**: Đường hồi quy tuyến tính, sự hội tụ của hàm mất mát, và quỹ đạo tham số qua từng epoch.
- **Hình ảnh mô phỏng**: ![Dự đoán giá nhà](./images/5_3_gd_house_price.png)

---

### 🛠️ HƯỚNG DẪN CÀI ĐẶT & CHẠY MÔ PHỎNG

1. **Tạo môi trường ảo**:
   ```bash
   python -m venv venv
   ```
2. **Kích hoạt môi trường ảo**:
   ```bash
   venv\Scripts\activate
   ```
3. **Cài đặt các thư viện cần thiết (có thể không cần cài môi trường ảo ở bước 1 & 2)**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Chạy tất cả các mô phỏng**:
   ```bash
   python main.py
   ```
   *Hoặc chạy từng file cụ thể*:
   ```bash
   python 5_1.py
   python 5_2.py
   python 5_3.py
   ```

3. Các hình ảnh đồ thị kết quả sẽ được lưu tự động trong thư mục `images/`.