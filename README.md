# Khóa cờ tướng: Pháo đầu và Bình phong mã

Trang học cờ tướng (`index.html`) và trang phân tích ván (`phan-tich.html`), mở thẳng bằng trình duyệt.
Bản trên mạng: https://mihhle2006-beep.github.io/cotuong/

Thanh trên cùng có nút chọn bài bên trái (mở danh sách các bài theo nhóm), ba mục bên phải (**Bài học**, **Luyện tập**, **Phân tích ván**). Trên điện thoại, trang phân tích chỉ giữ ba mục (nút chọn bài nằm ở trang bài học). Ở trang bài học trên điện thoại, đầu trang gọn lại để vào bài ngay màn hình đầu: tên bài đã có ở nút chọn bài nên không nhắc lại, lời dẫn hiện hai dòng kèm **Xem thêm**, nút sang bài sau ghi ngắn (Bài 2 ›, Tập với máy ›) và các con số nằm trên một dòng. Mỗi bài là một trang riêng, có khung tiêu đề xanh với số liệu của bài (số biến, số bài đã tập xong…) và nút sang bài trước, bài sau. Đường link giữ đúng bài đang xem (`#bai-3`).

**Bài học**
- Bài 1–2: quân cờ, thói quen trước mỗi nước.
- Bài 3: Pháo đầu (cầm Đỏ): bộ khung gặp Bình phong mã, cách đáp các kiểu chống hay gặp của Đen (Mã 2 tiến 3, Thuận pháo, Nghịch pháo, tiến tốt 7, phi tượng).
- Bài 4: Bình phong mã (cầm Đen): bộ khung gặp xe quá hà, cách chống xe tuần hà, Ngũ thất pháo, Ngũ lục pháo, tiến tốt 3, hoành xa.
- Bài 5: khi Đỏ không đi pháo đầu (cầm Đen): phi tượng, Tiên nhân chỉ lộ (đáp Tốt để pháo), khởi mã, sĩ giác pháo, quá cung pháo.

Mỗi bài khai cuộc có **Sơ đồ nhánh**: các biến vẽ thành cây, nước chung ghi một lần, chỗ rẽ nhánh tách ra; mỗi chỗ rẽ là một nước đối thủ có thể đi, đi tiếp theo nhánh là nước tối ưu để đáp. Bấm một nước để xem thế cờ ở nước đó, bấm tên nhánh để xem cả nhánh.

### Vì sao chọn Pháo đầu và Bình phong mã

Pikafish chấm ở độ sâu 26 (điểm theo phía Đỏ, đơn vị tốt):

| Đỏ đi nước đầu | Điểm | Đen gặp pháo đầu | Điểm |
| --- | --- | --- | --- |
| Pháo đầu | +0.16 | Bình phong mã (Mã 8 tiến 7) | +0.12 |
| Tiên nhân chỉ lộ | +0.15 | Mã 2 tiến 3 | +0.21 |
| Phi tượng | +0.06 | Nghịch pháo | +0.26 |
| Quá cung pháo | +0.01 | Thuận pháo | +0.32 |
| Sĩ giác pháo | +0.01 | Uyên ương pháo (sau 6 nước) | +0.48 |

Gặp Tiên nhân chỉ lộ, cách đáp tốt nhất cho Đen là Tốt để pháo (+0.10), nên Bài 5 dùng nó. Theo các bài viết về lịch sử khai cuộc trên xiangqi.com, pháo đầu chiếm hơn một nửa số ván ở các giải lớn, và pháo đầu đối bình phong mã là hệ khai cuộc gặp nhiều nhất. Ở giải vô địch thế giới 2025, Lại Lý Huynh cầm Đen thắng cả hai ván gặp pháo đầu bằng bình phong mã, thắng cả hai ván gặp Tiên nhân chỉ lộ bằng Tốt để pháo. Quá cung pháo và Uyên ương pháo (hai bài cũ) đã bỏ.

**Luyện tập**
- Bài 6: bàn tập. Máy cầm quân đối thủ, ở mỗi chỗ rẽ nhánh chọn ngẫu nhiên một nước đối thủ có thể đi (nhánh bạn chưa gặp được chọn trước); bạn đáp nước tối ưu. Chế độ **Học** chỉ sẵn nước tối ưu bằng mũi tên kèm lý do, chế độ **Tự đi** để bạn tự tìm (có nút Gợi ý). Vẫn chọn được từng nhánh riêng. Nút trên đầu mỗi bài khai cuộc mở thẳng bàn tập của khai cuộc đó.
- Bài 7: tàn cuộc, đánh với máy ngay trên trình duyệt.
- Bài 8: xem lại 8 ván của bạn, chấm bằng máy Pikafish: tự tìm nước tốt hơn rồi so với máy.

## Trang phân tích ván (`phan-tich.html`)

Trên điện thoại, đầu trang gọn lại cho bàn cờ lên cao: một hàng thẻ (Bài học, Luyện tập, Phân tích ván), một hàng nút Nhập ván, Ván mới, Lật bàn, còn Xếp thế cờ, Chép ván, Xóa nước cuối và hai nút chọn chữ trên quân, cách ghi nước nằm trong nút ⋯.

Trang có hai chế độ, chuyển bằng hai nút ở đầu cột bên phải (trên điện thoại: ngay dưới bàn cờ). Hai chế độ không lặp nội dung của nhau:

- **Phân tích**: xem từng thế cờ. Máy Pikafish tính thế đang hiện và chỉ nước tốt nhất: điểm thế cờ, mũi tên, thẻ "Đỏ nên đi / Đen đáp tốt nhất", 3 hướng chính, nút "Tính sâu hơn", nút › đi theo ván hay theo máy. Không có nhãn chấm nước hay lời giải thích.
- **Xem lại ván**: chấm cả ván. Mở chế độ này là máy tự chấm từng nước (đổi ván, đi thêm nước hay sang nhánh khác thì tự chấm phần mới; bấm Dừng thì thôi cho tới khi ván đổi). Có nhãn chất lượng trên bàn và trong danh sách nước, lời giải thích cho nước vừa đi, biểu đồ điểm, số nước hỏng của mỗi bên và danh sách các nước đáng xem. Không có khung máy phân tích hay mũi tên của máy. Ván gửi sang bằng dấu trang hoặc dán vào hộp Nhập ván tự mở ở chế độ này.

Trên máy tính và máy tính bảng, cả trang nằm gọn trong một màn hình: hàng nút thu thành một dòng, bàn cờ chiếm hết chiều cao cửa sổ (dòng "vừa đi nước gì" chuyển lên đầu cột bên phải, các nút đi nước nằm dưới bàn cờ), cột nước đi và cột bên phải tự cuộn bên trong.


- bàn cờ có thanh điểm; nước vừa đi được đánh dấu bằng vòng tròn ở chỗ quân rời đi và quầng sáng dưới quân vừa đi, ở chế độ Xem lại ván kèm huy hiệu chất lượng nước (sao: tốt nhất, dấu tích: tốt, ?!, ?, ??); mũi tên mảnh (chế độ Phân tích): xanh dương là nước tốt nhất của bên đến lượt, hồng là nước bên kia đáp lại; xanh lá có số 1, 2, 3… là các nhánh đã đi thử ở thế này, đánh số theo thứ tự đi (1 là nước trong ván); số nằm ngay ô quân đến (ăn quân thì ở góc quân bị ăn) nên các nhánh chung một đường vẫn tách bạch, rê chuột lên một nhánh trong danh sách thì mũi tên của nhánh đó đậm lên, các nhánh khác mờ đi;
- khung máy phân tích (chế độ Phân tích): điểm thế cờ, thẻ "Đỏ nên đi / Đen đáp tốt nhất" (bấm để đi thử), 3 hướng chính kèm diễn biến, nút "Tính sâu hơn";
- nút › và phím → đi theo ván đấu, hoặc theo nước tốt nhất của máy (chọn ngay dưới bàn cờ); bấm quân đi khác nước trong ván thì thành một nhánh mới, không xóa ván; dưới bàn cờ có danh sách "Các nhánh từ thế này" để chuyển nhánh hoặc xóa nhánh (✕), nút "Về ván gốc" đưa về ván; các nhánh được giữ lại khi tải lại trang;
- mỗi nhánh một màu, dùng chung cho bàn cờ, danh sách nhánh và số nhánh trong danh sách nước. Trên bàn, chỗ quân của mỗi nhánh sẽ đến hiện một quân mờ trong vòng tròn màu của nhánh, nối với chỗ quân đang đứng bằng đường chấm (đường của Mã gấp ở chân Mã); rê chuột lên một nhánh thì nhánh đó rõ lên, các nhánh khác mờ đi. Mỗi nhánh ghi điểm sau nước đầu, nước đó tốt nhất hay kém nước tốt nhất bao nhiêu, nhánh dài mấy nước và điểm ở cuối nhánh (Pikafish tính nhanh từng nhánh, độ sâu 14);
- danh sách nước có chấm màu (tốt nhất, tốt, chưa chính xác, sai, sai nặng, và tuyệt diệu: nước tốt nhất mà để quân cho đối phương ăn, ăn vào là mắc bẫy), biểu đồ điểm cả ván, số nước hỏng của từng bên và danh sách các nước đáng xem theo thứ tự ván, mỗi nước một lý do ngắn (để mất Xe, bỏ lỡ chiếu bí, thế cờ kém đi…);
- giải thích bằng lời cho nước vừa đi: nước đó ăn gì, chiếu, dọa ăn hay cứu quân nào; nếu dở thì đối phương đáp thế nào, thiệt bao nhiêu điểm quân so với nước tốt nhất (Xe 9, Pháo 4.5, Mã 4, Tượng và Sĩ 2, Tốt 1) và nên đi nước gì, kèm nút đi thử hướng đó trên bàn. Lời giải thích dựng từ hướng đi máy tính và luật cờ, không phải người viết;
- trong lúc đang chấm cả ván vẫn xem và đi thử được: thế đang hiện trên bàn mà chưa có điểm thì máy tính thế đó trước, rồi mới chấm tiếp. Danh sách thế được chấm là ván lúc bấm nút, nên chuyển sang xem nhánh khác không làm lẫn ván với nhánh;
- nhập ván theo cách ghi tiếng Việt (`Pháo 2 bình 5`, `P2-5`, `M2.3`), cách ghi quốc tế (`C2=5`, `N2+3`), chữ Hán (`炮二平五`, `马8进7`), hoặc tọa độ (`h2e2`, cả kiểu đếm hàng 1–10 của xiangqi.com); dán cả bảng nước đi chép từ trang khác cũng được; có thể bắt đầu từ một thế cờ (FEN ở dòng đầu);
- ván chơi trên xiangqi.com: trang đó không cho trang khác đọc ván qua link, nên trong hộp "Nhập ván" có nút dấu trang **Gửi sang Phân tích**. Dấu trang đọc danh sách ở tab Nước đi (Moves), cả cách ghi tiếng Anh (C2=5, H8+7) lẫn tiếng Việt khi xiangqi.com để giao diện tiếng Việt (P2-5, M8.7, P5/1, Tg5-6). Trên Safari của Mac, dấu trang hiện một khung nhỏ ở góc trên trang xiangqi.com với hai nút: **Chép ván** (chép các nước vào bộ nhớ tạm, dùng khi trang phân tích được cài thành app trên Dock, vì Safari không mở được app từ một tab) và **Mở trong Safari**. Chép xong thì mở app và bấm ⌘V ở đâu cũng được (không cần mở Nhập ván): ván tự vào và được chấm. Nếu Safari không cho chép tự động, khung hiện sẵn các nước đã chọn để bấm ⌘C. Dán vào mà bộ nhớ tạm không có ván (ví dụ chỉ có một nước chép từ trước), trang nói rõ và nhắc lại các bước. Mỗi lần quay lại app, một dòng nhắc nhỏ hiện ở dưới vài giây để nhớ bước này. Ai đã cài dấu trang bản cũ thì xóa đi và kéo lại nút mới. Cài một lần: trên máy tính kéo nút thả vào thanh dấu trang (Safari trên Mac: thanh Mục ưa thích, ⇧⌘B để hiện; thả vào ô địa chỉ thì Safari báo "Failed to run JavaScript"); trên điện thoại chép mã rồi lưu thành dấu trang. Hộp nhập ván tự hiện đúng các bước cho trình duyệt đang dùng. Khi đang mở một ván trên xiangqi.com, bấm dấu trang đó: nó đọc danh sách nước đang hiện trên trang, mở trang phân tích ở chế độ Xem lại ván với các nước đó (`#t=...&run=1`) và tự chấm cả ván;
- nút **Xếp thế cờ**: xếp quân thành một thế bất kỳ rồi cho máy phân tích từ đó, không cần đi lại từng nước. Bấm một quân trong bảng quân rồi bấm ô trên bàn để đặt (bấm lại để bỏ), kéo quân để dời, chọn bên đến lượt; có nút lấy thế đang xem, thế ban đầu, chỉ để hai tướng, và ô FEN để dán. Trang đếm số quân mỗi loại, khoanh đỏ quân đứng sai chỗ (sĩ ra ngoài cung, tượng qua sông, tốt đi lùi…) và báo thế không hợp lệ (thiếu tướng, hai tướng đối mặt, bên vừa đi còn bị chiếu). Dán một chuỗi FEN không kèm nước nào vào hộp "Nhập ván" cũng mở thế đó;
- ván được lưu trong trình duyệt và trong đường link, nên chép link là gửi được cả ván.

Trang tự cập nhật khi để mở lâu (ví dụ cài thành ứng dụng trên Dock): mỗi khi quay lại cửa sổ và cứ 15 phút, trang hỏi lại máy chủ xem có bản mới không (trình duyệt hỏi bằng ETag nên trang không đổi thì gần như không tốn gì). Có bản mới thì trang tự tải lại khi bạn quay lại; nếu đang dở việc (hộp thoại đang mở, đang chấm cả ván) thì hiện nút "Tải lại" ở góc dưới. Ván, các nhánh và tiến độ bài học được lưu trong trình duyệt nên tải lại không mất gì.

Biểu tượng của trang (trên tab, khi lưu ra màn hình chính hoặc Dock) là một quân cờ: 帥 cho trang học, 炮 cho trang phân tích, 將 cho trang thế cờ. Các file ở thư mục `icons/` (ảnh PNG nhiều cỡ và file `.webmanifest` để cài trang như một ứng dụng).

`the-co-den-di.html` là trang phân tích riêng một thế cờ (đến lượt Đen): bàn cờ Đen ở dưới, 5 nước cho Đen kèm điểm, bấm từng nước để xem mũi tên và đi theo biến của máy (Pikafish, độ sâu 26), cùng ghi chú điều cần nhớ ở thế đó. Kết quả tính sẵn bằng Pikafish nên trang mở là xem được ngay.

Máy phân tích là **Pikafish**, chạy ngay trong trình duyệt (WebAssembly, nhiều luồng; khoảng 1 triệu thế mỗi giây với 3 luồng). Lần đầu tải file mạng khoảng 48 MB, các lần sau dùng lại bản đã lưu trong trình duyệt (Cache API, hoặc IndexedDB nếu trình duyệt không cho dùng Cache API); cập nhật trang không làm tải lại file này. Nếu trình duyệt không cho lưu ở đâu cả, khung máy phân tích báo rõ lý do. Xem thế đang mở tới độ sâu 22; chấm cả ván ở độ sâu 12, 16 hoặc 20 (ván 20 nước ở độ sâu 16 mất khoảng 6 giây). Các file máy ở thư mục `engine/`, cách dịch ở `pikafish/wasm/` (xem `engine/README.md`). Trang không gửi thế cờ đi đâu. Chỉ khi trình duyệt không chạy được Pikafish (quá cũ, hoặc trang mở không qua https) thì trang mới tạm lấy điểm từ cơ sở dữ liệu trực tuyến ChessDB (gửi vị trí quân của thế đang xem), và báo rõ điều đó.

## Các biến khai cuộc được dựng thế nào

Mọi biến ở bài 3–5 do `pikafish/gen_lines.py` dựng bằng Pikafish ở độ sâu 24 (MultiPV 3):

- nước của đối thủ: nước máy chọn;
- nước của bạn: nước đầu tiên của hệ khai cuộc (danh sách `PREF`) mà máy chấm kém nước tốt nhất không quá 0.2 tốt; không có thì lấy nước máy chọn;
- biến dừng ở độ dài định trước, đi thêm (tối đa 4 nước) nếu đang giữa loạt ăn quân.

Trang hiện điểm máy chấm sau từng nước và các nước khác máy chấm gần ngang. Nhãn của mỗi biến lấy theo điểm cuối biến.
Độ sâu 24 chọn sau khi đo thời gian (4 luồng, MultiPV 3): độ sâu 20 khoảng 1.3 giây một thế, 24 khoảng 5 giây, 28 khoảng 12 giây.

## Thư mục `pikafish/`

| File | Dùng để |
| --- | --- |
| `gen_lines.py` | Dựng các biến khai cuộc, ghi `lines_gen.json` (mỗi nước kèm điểm và 3 nước tốt nhất) |
| `extend_lines.py` | Đi tiếp các biến dừng giữa loạt ăn quân |
| `course_text.py` | Lời giảng: tên biến, mô tả, chú thích từng nước, thứ tự các biến |
| `build_course.py` | Ghép `lines_gen.json` và `course_text.py` thành `const DATA=` trong `index.html` |
| `fens.json` | 47 thế cờ từ ván của bạn, kèm nước bạn đã đi |
| `run_pikafish.py` | Chạy Pikafish trên `fens.json`, ghi `results.json` |
| `results.json` | Kết quả độ sâu 20: nước máy chọn (MultiPV 3), điểm nước bạn đi, số điểm mất |
| `d24/results.json` | Cùng 47 thế, độ sâu 24; bài 8 dùng file này |
| `build_review.py`, `inject_review.py` | Đưa kết quả vào bài 8 của `index.html` |
| `audit_lines.py` | Chấm lại từng nước trong các biến đang có trên trang |
| `xq.py` | Hàm dùng chung: bàn cờ, FEN, UCI, tên nước tiếng Việt, luật đi, gọi engine |
| `wasm/` | Dịch Pikafish sang WebAssembly cho trang phân tích (`build.sh`, `patch_uci.py`, `wasm_main.cpp`, `pre.js`) |

Điểm luôn tính theo bên đến lượt đi, đơn vị centipawn (100 = 1 tốt); chiếu bí sau N nước ghi thành ±(30000 − N).

### Chạy lại

Lấy Pikafish (bản Linux ở trang release, hoặc build từ mã nguồn) và để `pikafish.nnue` cùng thư mục với file chạy:

```bash
git clone https://github.com/official-pikafish/Pikafish && cd Pikafish/src && make -j build
```

Trong thư mục `pikafish/`, dựng lại các biến (khoảng 40 phút), đi tiếp các biến dở, rồi ghép vào trang:

```bash
python3 gen_lines.py /đường/dẫn/tới/pikafish 24 lines_gen.json
```

```bash
python3 extend_lines.py /đường/dẫn/tới/pikafish 24 lines_gen.json
```

```bash
python3 build_course.py ../index.html lines_gen.json
```

Chỉ dựng lại vài biến (ghép vào `lines_gen.json` đang có):

```bash
python3 gen_lines.py /đường/dẫn/tới/pikafish 24 lines_gen.json u_57,kh_pt
```

Chấm lại 47 thế cờ trong ván của bạn và đưa vào bài 8:

```bash
mkdir -p d24 && cp fens.json d24/ && cd d24 && python3 ../run_pikafish.py /đường/dẫn/tới/pikafish 24 && rm fens.json && cd ..
```

```bash
python3 build_review.py fens.json d24/results.json > review.json && python3 inject_review.py ../index.html review.json
```
