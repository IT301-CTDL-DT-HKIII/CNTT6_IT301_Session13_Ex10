# Phân tích và thiết kế: đối soát chuyến và thanh toán

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize` | Mã chuyến (chuỗi) | Chuỗi đã bỏ khoảng trắng hai đầu và viết hoa | Mã viết chữ thường hoặc có khoảng trắng vẫn được chuẩn hóa về cùng một mã |
| `reconcile` | trips là list chuỗi; payments là list bộ (mã chuyến, số tiền) | Dict có đúng ba khóa, mỗi khóa chứa list mã đã chuẩn hóa theo thứ tự lần đầu xuất hiện | Chuyến gửi lại chỉ được tính một lần; thanh toán lặp từ hai lần được liệt kê một lần; mã vừa trùng vừa không có chuyến xuất hiện ở cả hai danh sách tương ứng; list rỗng trả list kết quả rỗng |
| `report` | Dict kết quả do reconcile trả về | List ba dòng theo thứ tự chưa thanh toán, thanh toán không có chuyến, thanh toán trùng | Danh sách rỗng được ghi “không có” và số lượng vẫn là 0 |

## 2. Chạy tay reconcile của kịch bản

Sau khi duyệt trips, các mã được chuẩn hóa và chỉ giữ lần xuất hiện đầu tiên. Sau khi duyệt payments, dict đếm lưu số thanh toán của từng mã; list thanh toán giữ thứ tự lần đầu xuất hiện.

| Bước | Cấu trúc phụ 1 | Cấu trúc phụ 2 | Cấu trúc phụ 3 |
|---|---|---|---|
| Duyệt xong trips | set mã chuyến: CX0001, CX0002, CX0003, CX0004, CX0005 | list theo thứ tự: CX0001, CX0002, CX0003, CX0004, CX0005 | Chưa tạo dict thanh toán |
| Duyệt xong payments | Giữ nguyên set mã chuyến phía trên | list theo thứ tự: CX0001, CX0003, CX0009, CX0005 | dict đếm: CX0001 là 3, CX0003 là 1, CX0009 là 2, CX0005 là 1 |
| Tạo kết quả | Chưa thanh toán: CX0002, CX0004 | Không có chuyến: CX0009 | Thanh toán trùng: CX0001, CX0009 |

## 3. Thiết kế cấu trúc phụ

Set lưu các mã chuyến đã chuẩn hóa để tra xem một khoản thanh toán có chuyến hay không. List lưu thứ tự lần xuất hiện đầu tiên trong trips. Dict lưu số lần thanh toán theo từng mã, còn một list riêng giữ thứ tự lần đầu xuất hiện trong payments. Các list kết quả được tạo khi duyệt hai list thứ tự này.

## 4. Vì sao không dùng list(set(...))

Set không giữ thứ tự nghiệp vụ theo thời gian xuất hiện. Ví dụ danh sách mã CX0002 rồi CX0001 có thể thành CX0001 rồi CX0002 khi chuyển qua set rồi trở lại list. Báo cáo yêu cầu mỗi mã xuất hiện một lần nhưng vẫn theo thứ tự đầu tiên, nên cần set hoặc dict để kiểm tra trùng và list riêng để giữ thứ tự.

## 5. Chi phí nếu tra trên list

Nếu mỗi chuyến phải dò cả list 200.000 mã thanh toán, trường hợp xấu nhất cần 200.000 nhân 200.000, tức khoảng 40 tỷ phép so sánh. Với dữ liệu ngày lớn trong đề, khoảng 1.000 chuyến không có thanh toán phải quét hết list, tốn khoảng 200 triệu phép so sánh; gần 199.000 chuyến khớp có thể tốn xấp xỉ 20 tỷ phép so sánh nếu vị trí khớp trung bình nằm giữa list. Dùng set và dict giảm phần tra cứu xuống trung bình O(1) cho mỗi mã.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| trips có CX0001, CX0002, cx0003, CX0004, CX0002, CX0005; payments theo kịch bản đề | Chưa thanh toán CX0002, CX0004; không có chuyến CX0009; thanh toán trùng CX0001, CX0009 | Chưa thanh toán CX0002, CX0004; không có chuyến CX0009; thanh toán trùng CX0001, CX0009 |
| trips có CX1 lặp ba lần; payments rỗng | Chỉ có một chuyến chưa thanh toán là CX1 | Chỉ có một chuyến chưa thanh toán là CX1 |
| trips rỗng; CX7 được thanh toán ba lần với cách viết hoa thường khác nhau | CX7 xuất hiện một lần trong không có chuyến và một lần trong thanh toán trùng | CX7 xuất hiện một lần trong không có chuyến và một lần trong thanh toán trùng |
| trips có cx0003 kèm khoảng trắng; payments có CX0003 | Cả ba danh sách kết quả đều rỗng | Cả ba danh sách kết quả đều rỗng |
| trips và payments đều rỗng | Cả ba danh sách rỗng; report ghi “không có” ở cả ba dòng | Cả ba danh sách rỗng; report ghi “không có” ở cả ba dòng |
| trips có CX8, CX9; payments rỗng | Chưa thanh toán CX8, CX9; hai danh sách còn lại rỗng | Chưa thanh toán CX8, CX9; hai danh sách còn lại rỗng |

## 7. Độ phức tạp

Gọi t là số chuyến, p là số thanh toán, u là số mã khác nhau trong hai nguồn, và L là tổng số ký tự của các mã. Việc chuẩn hóa cần O(L) thời gian. Set và dict có tra cứu trung bình O(1), nên reconcile chạy trung bình O(t + p + L); bộ nhớ phụ là O(u), ngoài ba list kết quả cũng tối đa O(u). Trong trường hợp va chạm băm bất thường, thời gian tra cứu hash có thể xấu hơn.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `normalize` | O(L) với L là độ dài mã | O(L) cho chuỗi chuẩn hóa mới |
| `reconcile` | Trung bình O(t + p + L) | O(u) cho set, dict, các list thứ tự và kết quả |
| `report` | O(r + C), với r là tổng số mã kết quả và C là tổng độ dài chuỗi báo cáo | O(C) cho ba dòng kết quả |
