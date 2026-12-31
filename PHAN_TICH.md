# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem mã đã nhập | Không có (stock: list) | In danh sách mã theo thứ tự và tổng số mã | Không có mã mới thì vẫn hiển thị danh sách hiện tại |
| 2. Kiểm tra lô | Chuỗi mã đơn (str), cách nhau bằng dấu phẩy | Lô không có mã lặp hoặc thông báo vị trí mã lặp đầu tiên | Lô rỗng: Lô không có mã nào. Mã sai: Mã đơn không hợp lệ |
| 3. Nhập lô | Chuỗi mã đơn (str) | Thêm mã mới, thông báo số mã đã nhập và số mã bị bỏ | Mã trùng trong lô hoặc trong hệ thống thì bỏ qua. Lô sai thì không nhập mã nào |
| 4. Tra một mã | Một mã đơn (str) | In mã và vị trí nếu tìm thấy | Mã sai: Mã đơn không hợp lệ. Mã chưa có: Chưa có mã |
| 5. Thoát | Lựa chọn (str) | In tổng số mã và thông báo tạm biệt | Lựa chọn khác 1-5: Lỗi: Lựa chọn không hợp lệ |

## 2. Luồng chương trình

**Bước 1:** Khởi tạo dữ liệu ban đầu bằng `make_stock()`.

**Bước 2:** Tạo ba cấu trúc dữ liệu:
- `stock`: Danh sách lưu các mã đơn theo thứ tự nhập.
- `known`: Tập hợp lưu các mã đã tồn tại để kiểm tra trùng.
- `positions`: Từ điển lưu mã đơn và vị trí tương ứng.

**Bước 3:** Hiển thị menu và nhận lựa chọn của người dùng.

**Bước 4:** Xử lý theo chức năng:

- Chức năng 1: Duyệt `stock` và in danh sách mã.
- Chức năng 2: Gọi `parse_batch()` để tách và chuẩn hóa mã, sau đó gọi `first_duplicate()` để kiểm tra mã lặp.
- Chức năng 3: Gọi `parse_batch()` để chuẩn hóa toàn bộ lô, sau đó gọi `import_batch()` để thêm mã mới và bỏ mã trùng. Cập nhật `positions` cho các mã vừa thêm.
- Chức năng 4: Gọi `position_of()` để tra vị trí mã bằng từ điển.
- Chức năng 5: In tổng số mã và kết thúc chương trình.

**Bước 5:** Nếu dữ liệu không hợp lệ, bắt lỗi `ValueError`, in thông báo và quay lại menu.

**Bước 6:** Tiếp tục vòng lặp cho đến khi người dùng chọn chức năng 5.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

**Các bước thực hiện:**

- B1: Tạo từ điển `first_positions` rỗng để lưu mã và vị trí xuất hiện đầu tiên.
- B2: Duyệt danh sách `codes` từ trái sang phải bằng `enumerate()`, vị trí bắt đầu từ 1.
- B3: Kiểm tra mã hiện tại có trong từ điển hay chưa.
- B4: Nếu đã có, trả về vị trí lần đầu và vị trí lặp hiện tại.
- B5: Nếu chưa có, thêm mã và vị trí vào từ điển.
- B6: Nếu duyệt hết danh sách mà không gặp mã lặp, trả về `None`.

**Lưu đồ:**

```text
       BẮT ĐẦU
           |
           v
  Tạo từ điển rỗng
           |
           v
    Duyệt từng mã
           |
           v
  Mã đã có trong từ điển?
       /          \
     Có            Không
     |               |
     v               v
 Trả vị trí      Thêm mã và
 lần đầu và      vị trí vào
 vị trí lặp      từ điển
     |               |
     v               v
   KẾT THÚC     Còn mã tiếp?
                  /     \
                Có       Không
                |          |
                v          v
           Duyệt tiếp   Trả None
                           |
                           v
                       KẾT THÚC
```

**Chạy tay với lô: AH000201, AH000202, AH000203, AH000202, AH000201**

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | Chưa | {AH000201: 1} |
| 2 | AH000202 | Chưa | {AH000201: 1, AH000202: 2} |
| 3 | AH000203 | Chưa | {AH000201: 1, AH000202: 2, AH000203: 3} |
| 4 | AH000202 | Rồi | Dừng, trả về (2, 4) |

**Kết quả:** Mã thứ 4 lặp lại mã thứ 2 (AH000202).

Không xét đến mã thứ 5 vì chương trình đã tìm thấy lần lặp đầu tiên.

## 4. Ba cấu trúc dữ liệu song song

| Cấu trúc | Kiểu dữ liệu | Chức năng | Khi nào cập nhật? |
|---|---|---|---|
| `stock` | List | Lưu mã đơn theo thứ tự nhập, dùng để hiển thị danh sách | Khi có mã mới được thêm |
| `known` | Set | Kiểm tra mã đã tồn tại hay chưa bằng bảng băm | Thêm mã mới cùng lúc với `stock` |
| `positions` | Dict | Lưu mã đơn và vị trí để tra cứu trực tiếp | Thêm vị trí cho mã mới cùng lúc với `stock` |

**Vì sao cần cả ba cấu trúc?**

- List giữ nguyên thứ tự nhập và dễ dàng hiển thị danh sách.
- Set kiểm tra mã trùng nhanh, không cần duyệt toàn bộ list.
- Dict tra cứu vị trí mã trực tiếp, không cần tìm kiếm tuần tự.

Ba cấu trúc phải được cập nhật đồng bộ khi thêm mã mới để tránh dữ liệu không nhất quán.

## 5. Số phép so và Big-O

**Bản cũ:**

Nếu kiểm tra 200.000 mã không lặp bằng cách so sánh từng mã với tất cả mã đứng trước:

\[
\frac{n(n-1)}{2}
\]

\[
=\frac{200000 \times 199999}{2}
\]

\[
=19.999.900.000 \text{ phép so sánh}
\]

Độ phức tạp là \(O(n^2)\).

**Bản mới sử dụng bảng băm:**

- Mỗi mã được duyệt một lần.
- Mỗi lần kiểm tra mã có tồn tại trong từ điển hoặc tập hợp hay không.
- Nếu chưa tồn tại thì lưu mã vào bảng băm.
- Nếu đã tồn tại thì xác định vị trí lặp và dừng.

Số lượt duyệt tối đa là 200.000 lượt, mỗi lượt tra cứu bảng băm trung bình \(O(1)\).

**So sánh độ phức tạp:**

| Chức năng | Cách cũ | Cách mới |
|---|---|---|
| Kiểm tra lô | \(O(n^2)\) | \(O(n)\) |
| Nhập lô | \(O(n^2)\) nếu kiểm tra trùng bằng list | \(O(n)\) trung bình |
| Tra một mã | \(O(n)\) bằng list | \(O(1)\) trung bình bằng dict |

**Kết luận:**

Sử dụng bảng băm giúp giảm đáng kể số phép so sánh khi xử lý lô mã lớn. Chương trình duyệt lô một lượt, phát hiện mã lặp, bỏ mã đã tồn tại và tra cứu vị trí nhanh hơn so với cách sử dụng list để tìm kiếm tuần tự.