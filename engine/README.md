# Máy Pikafish cho trình duyệt

Các file ở đây là [Pikafish](https://github.com/official-pikafish/Pikafish) dịch sang WebAssembly, để trang `phan-tich.html` chạy máy ngay trên máy người xem.

| File | Là gì |
| --- | --- |
| `pikafish.js` | Chạy như một Web Worker: tải file mạng, khởi động máy, nhận lệnh UCI (`postMessage("go depth 20")`) và gửi lại từng dòng máy in ra |
| `pikafish.wasm` | Máy Pikafish (SIMD, nhiều luồng) |
| `pikafish.worker.js` | Luồng phụ của Emscripten, mỗi luồng tìm kiếm là một worker |
| `pikafish.nnue` | File mạng nơ-ron của Pikafish (khoảng 48 MB, đã nén zstd), lấy từ bản phát hành chính thức |
| `COPYING.txt` | Giấy phép GNU GPL v3 của Pikafish |

Pikafish là phần mềm tự do theo giấy phép GNU GPL v3 (xem `COPYING.txt`). Bản này dịch từ mã nguồn chính thức, commit
[`9a3bab4`](https://github.com/official-pikafish/Pikafish/commit/9a3bab4f8a8a26b9ed6975ac9b8a563156059e1c), cộng các thay đổi nhỏ để chạy trong trình duyệt; toàn bộ thay đổi và cách dịch nằm ở `../pikafish/wasm/`:

- `patch_uci.py` tách vòng đọc lệnh `UCIEngine::loop()` thành `UCIEngine::execute()` (chạy một lệnh), bản chạy trên máy tính vẫn như cũ;
- `wasm_main.cpp` thay cho `src/main.cpp`: nhận lệnh qua hàm `uci_command()`, chuyển từng dòng máy in ra về trang mà không chặn luồng tìm kiếm;
- `pre.js` là phần JavaScript của worker: tải file mạng một lần rồi lưu trong trình duyệt (Cache API; nếu trình duyệt không có hoặc không chịu lưu thì IndexedDB), báo cho trang biết đã lưu ở đâu hoặc vì sao không lưu được, xếp hàng lệnh tới khi máy sẵn sàng. Đổi file mạng thì đổi tên `PF_CACHE` và `PF_KEY` để máy tải bản mới;
- `build.sh` dịch lại tất cả.

Dịch lại (cần Emscripten, đã thử với bản 3.1.6 của Ubuntu: `apt-get install emscripten`):

```bash
git clone https://github.com/official-pikafish/Pikafish && sh pikafish/wasm/build.sh Pikafish/src
```

Chạy nhiều luồng cần `SharedArrayBuffer`, mà trình duyệt chỉ cho dùng khi trang được "cách ly" (header COOP/COEP). GitHub Pages không đặt được header, nên `../coi-sw.js` (một service worker) thêm các header đó cho trang phân tích và thư mục này. Lần đầu bật Pikafish, trang tự tải lại một lần để service worker bắt đầu chạy.
