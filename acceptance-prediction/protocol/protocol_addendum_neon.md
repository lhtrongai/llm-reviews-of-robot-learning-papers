# nghiên cứu này - Addendum - Arm Neon qua Gemini app

Trạng thái: tác giả duyệt 11/12/2026 01:18 UTC (8:18 giờ VN), trước khi chạy lượt Neon nào. Ghi vào mục 11 của protocol_locked.md.

## 1. Arm mới (chỉ mô tả)

- Tên: **Neon** = Gemini app (gemini.google.com), mode "Deeper analysis" (4 Neon), Thinking level **High** (mức cao nhất trong Low, Medium, High), chạy bằng trình duyệt tích hợp. Mỗi lượt kiểm lại nút mode hiển thị "Neon High" trước khi gửi.
- Đây là harness KHÁC với hai arm còn lại: GPT chạy bằng Codex CLI (có log token và số lần search), Claude chạy bằng Agent tool. Gemini app là giao diện chat: bài và skill phải đính kèm, công cụ và system prompt do app quyết định, không có log, và Google có thể đổi chúng bất cứ lúc nào.
- Câu hỏi của arm: "Neon dùng qua Gemini app có dự đoán được không, và đứng ở đâu so với Claude và GPT trên cùng các bài?" Báo ρ và AUC của Neon cạnh Claude A và GPT A trên cùng bài (mô tả, có CI95, không kiểm định giả thuyết), kèm cảnh báo harness khác.

## 2. Mẫu

- Cùng 60 bài của mục 2: S1 (main1-20, pilot1, pilot2), S2 (new1-20), S3 (r13_1-r13_11, r13_13-r13_19; r13_19 thay r13_12 theo mục 11).
- Danh sách, id và sha256 của paper.txt: `<project-files>/neon_manifest.tsv`.

## 3. Đầu vào và prompt

- Mỗi lượt: một chat Gemini mới, đính kèm đúng ba file: `paper.txt` của bài đó, `SKILL.md` và `CALIBRATION.md` của skill A (sha256 như mục 3 của protocol). Không đính kèm review, score, id bài khác hay file nào khác.
- Để tránh rò rỉ giữa các bài, mỗi bài nằm trong một folder Drive riêng chỉ chứa `paper.txt` của bài đó. Hai file skill nằm trong một folder chung, giống nhau cho mọi bài.
- Prompt: không dùng prompt gốc `f64e75ec...` vì nó trỏ đến đường dẫn WORKSPACE mà app không có. Prompt Neon giữ nguyên các quy tắc (không dùng thông tin ngoài, không mở openreview.net của bài ICLR 2027, không search title hay tên phương pháp, tối đa 15 search và 15 fetch, không hỏi lại) và chỉ đổi cách tham chiếu file. Giới hạn 15 search và 15 fetch chỉ là lời dặn trong prompt: app không cho đếm hay chặn, nên chỉ ghi lại những gì app hiển thị. Prompt: `<project-files>/prompts/neon_prompt.md`, sha256 75e8d3cb2cf2d5bdb590e4753c181e4fa40d1c343c4746d650378e0fbe8434c0, gửi nguyên văn mỗi lượt. Output: toàn bộ câu trả lời (review rồi mục RUN LOG) chép nguyên văn vào `review.md`.

## 4. Cá nhân hoá và ghi nhớ của Gemini

- Đã chốt (tác giả, 11/12): mọi lượt chạy trong Temporary chat (không xoá Memory của tài khoản), để app không đọc chat cũ hay thông tin cá nhân. Chỉ khi Temporary chat không cho đính kèm file thì mới cân nhắc tắt Memory, và phải hỏi tác giả trước vì tắt sẽ xoá vĩnh viễn task memory. Mỗi lượt là một chat riêng, không tiếp tục chat cũ.
- Ghi vào log cách đã tắt (Memory off, hoặc Temporary chat).

## 5. Log thủ công (app không có log tự động)

Mỗi lượt ghi một dòng vào `neon_usage.tsv`: label, id, thời điểm bắt đầu (UTC), tên file đính kèm, model hiển thị (Neon High), chế độ cá nhân hoá (off hoặc Temporary), có hay không có chỉ báo search hoặc browsing trong câu trả lời, các URL nếu app hiển thị, số từ review, và ghi chú lỗi nếu có. Review được copy nguyên văn vào `review.md`, không sửa.

## 6. Trích và phân tích

- Trích score bằng đúng quy trình mục 4 (extract.py cắt snippet mù, hai agent trích độc lập, lượt lệch thì có lượt thứ ba). Bảng `predictions.tsv` có thêm nhóm arm = Neon.
- Neon là arm mô tả: không đưa vào H1 và H2. Báo ρ(P_score, Y_rating) và AUC của Neon kèm CI95 bootstrap, đặt cạnh Claude A và GPT A trên cùng các bài (bảng so sánh mô tả, không kiểm định), theo nhóm S1, S2, S3.
- Lượt nào chạy hoặc trích sau 15/12 23:59 giờ VN thì chỉ báo riêng, ghi là retrospective.

## 7. Hạn chế ghi sẵn

- Harness khác (app, không log, tool và model do Google quyết định, có thể đổi giữa chừng).
- Đính kèm file và chia folder có thể làm app thấy khác với đọc từ workspace, nên kết quả Neon không tương đương trực tiếp với arm Claude hay GPT.
- Một người chạy 60 lượt trên một tài khoản Gemini; quota Neon High hết giữa chừng thì N giảm, ghi số lượt xong.

## 8. Kiểm tra từng lượt (trước khi nhận lượt)

Lượt chạy do subagent Haiku điều khiển trình duyệt; Opus kiểm từng lượt trước khi nhận: Temporary chat bật, mode Neon High, đính kèm đúng ba file của đúng id, prompt đúng sha256, review.md là câu trả lời đầy đủ (có mục score và RUN LOG), dòng log đủ cột, không mở openreview.net của bài trong pool. Lượt không đạt thì chạy lại từ chat mới và ghi vào `neon_deviations.md`.
