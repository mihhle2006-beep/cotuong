# Khóa cờ tướng: Quá cung pháo và Uyên ương pháo

Trang học cờ tướng một file (`index.html`), mở thẳng bằng trình duyệt, không cần cài gì.

- Bài 1–2: quân cờ, thói quen trước mỗi nước.
- Bài 3: Quá cung pháo (cầm Đỏ). Bài 4: Uyên ương pháo (cầm Đen).
- Bài 5: bàn tập, máy đi nước đối thủ, bạn tự đi nước của mình.
- Bài 6: tàn cuộc, đánh với máy ngay trên trình duyệt.
- Bài 7: xem lại 8 ván của bạn, chấm bằng máy Pikafish: tự tìm nước tốt hơn rồi so với máy.

Mọi nước trong các biến khai cuộc (bài 3–5) đã được Pikafish kiểm tra ở độ sâu 20. Ba nước của Đen trong Uyên ương pháo bị máy chấm kém hơn rõ (u3_C nước 22, u3_D2 nước 16, u3_D3 nước 26) đã được thay bằng nước máy chọn, phần sau của biến do máy đi tiếp; lời giảng cũng được sửa theo.

## Thư mục `pikafish/`

| File | Dùng để |
| --- | --- |
| `fens.json` | 47 thế cờ từ ván của bạn, kèm nước bạn đã đi |
| `run_pikafish.py` | Chạy Pikafish trên `fens.json`, ghi ra `results.json` |
| `results.json` | Kết quả: nước máy chọn (MultiPV 3), điểm nước bạn đi, số điểm mất |
| `audit_lines.py` | Kiểm tra từng nước trong các biến khai cuộc của `index.html` |
| `lines_audit_before.json` | Kiểm tra các biến khai cuộc trước khi sửa (lý do phải sửa) |
| `lines_audit.json` | Kiểm tra lại các biến sau khi sửa |
| `optimize_lines.py`, `optimize_changes.json` | Thay nước kém của người học bằng nước máy chọn; danh sách nước đã thay |
| `build_review.py`, `inject_review.py` | Đưa `results.json` vào bài 7 của `index.html` |
| `xq.py` | Hàm dùng chung: bàn cờ, FEN, UCI, tên nước tiếng Việt, gọi engine |

Điểm luôn tính theo bên đến lượt đi, đơn vị centipawn (100 = 1 tốt); chiếu bí sau N nước ghi thành ±(30000 − N).

### Chạy lại

Lấy Pikafish (bản Linux ở trang release, hoặc build từ mã nguồn) và để `pikafish.nnue` cùng thư mục với file chạy:

```bash
git clone https://github.com/official-pikafish/Pikafish && cd Pikafish/src && make -j build
```

Trong thư mục `pikafish/`:

```bash
python3 run_pikafish.py /đường/dẫn/tới/pikafish 20
```

```bash
python3 audit_lines.py ../index.html /đường/dẫn/tới/pikafish 20 lines_audit.json
```

```bash
python3 build_review.py > review.json && python3 inject_review.py ../index.html review.json
```
