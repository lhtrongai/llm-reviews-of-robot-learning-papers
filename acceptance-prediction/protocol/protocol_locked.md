# nghiên cứu này - Protocol - LLM review có dự đoán điểm reviewer và quyết định ICLR 2027 không

Trạng thái: đã đăng ký trước. tác giả duyệt 7/12/2026 lúc 20:41 UTC với N = 60 (18 lượt mới). Bản khoá là `protocol_locked.md` (sha256 ghi trong nhật ký riêng của tác giả). Mọi thay đổi sau mốc này ghi vào mục 11.

Đây là nghiên cứu tiếp theo, tách khỏi nghiên cứu chính (AI có bắt đúng complaint của reviewer không). Câu hỏi ở đây: AI có xếp hạng bài giống reviewer và AC không.

## 0. Mốc thời gian quyết định thiết kế

- ICLR 2027 công bố quyết định ngày **16/12/2026** (trang https://www.iclr.cc/Conferences/2027/Dates, đọc 7/12/2026; reviewer-AC discussion 19/11 đến 16/12). Không phải cuối tháng 1.
- Vì vậy thiết kế là **dự đoán prospective**: mọi output AI và mọi con số trích từ output phải được tạo, trích và khoá (sha256 ghi trong nhật ký riêng và trong commit repo) **trước 15/12/2026 23:59 giờ VN** (16:59 UTC, tức sáng 15/12 giờ Los Angeles). Khi đó không lượt nào có thể thấy quyết định, kể cả qua search.
- Lượt nào xong sau mốc khoá thì không vào phân tích chính (chỉ được báo riêng, ghi là retrospective).

## 1. Câu hỏi

- **Chính 1 (điểm):** score mà reviewer AI (Claude Opus 5.5 effort high + skill A) đưa ra có tương quan thứ hạng với điểm trung bình của reviewer thật không?
- **Chính 2 (quyết định):** score AI có phân biệt bài được accept với bài không được accept không?
- **So với người:** trên cùng đích, AI dự đoán tốt hơn, kém hơn, hay không tách được với một reviewer thật đơn lẻ (leave-one-reviewer-out)?
- **Phụ (mô tả):** GPT-6.2 Sol + skill A có cùng chiều không; skill có làm score khớp hơn không (A, B, C trên 20 bài main; A, v1.4 trên 20 bài nghiên cứu skill v1.4); effort max có khác high không (5 bài).
- **Thăm dò:** score AI có thêm thông tin ngoài điểm reviewer không (bài AC quyết khác thứ tự điểm trung bình); AI nghiêng về reject nhiều tới đâu.
- **Không hỏi:** sửa theo AI có làm tăng khả năng accept không; model nào giỏi hơn.

## 2. Mẫu

Tất cả là bài robot learning ICLR 2027 trong pool đủ điều kiện của nghiên cứu chính (`<project-files>/select/eligible_step7.tsv`, 180 bài: không sửa PDF sau 5/10/2026, từ 3 review, 4 chủ đề catalog), tầng theo `tiers.json` (seed 20261205). Ba nhóm:

| Nhóm | Bài | Output Claude A high đã có | Lượt mới |
| --- | --- | --- | --- |
| S1 | main1-main20, pilot1, pilot2 (22) | có, chạy 5-6/12 | 0 |
| S2 | 20 bài của nghiên cứu skill v1.4 (new1-new20) | nghiên cứu skill v1.4 chạy (A và v1.4, Claude và GPT) | 0 thêm cho nghiên cứu này |
| S3 | 18 bài mới (r13_1-r13_18) | không | 18 lượt Claude A high |

- **Mục tiêu N = 60** (22 + 20 + 18). **Sàn N = 42** (S1 + S2) nếu quota không đủ cho S3.
- **Lấy S3:** đi tiếp đúng thứ tự tầng đã đăng ký, sau bài cuối cùng nghiên cứu skill v1.4 đã xét trong từng tầng (kể cả bài nghiên cứu skill v1.4 loại). 6 low, 6 mid, 6 high, xen kẽ low, mid, high. Áp lại arXiv push-down. Kiểm lại lúc chọn, giống nghiên cứu skill v1.4 mục 3: mdate vẫn ≤ 5/10/2026, còn từ 3 Official_Review, chưa rút. Bài không đạt thì lấy bài kế tiếp cùng tầng, ghi lý do. Không xem title hay review trước khi khoá danh sách.
- S3 không chạy nghiên cứu skill v1.4 nên không cần mã hoá complaint; chỉ cần paper.txt (đã deidentify, có sha256) và id.
- **Loại khỏi phân tích:** lượt mở forum hay review của chính bài (log URL), lượt vi phạm luật cấm của prompt; bài bị safety filter chặn sau một lần chạy lại. Các bài này thay được bằng bài kế tiếp cùng tầng nếu còn kịp trước mốc khoá, nếu không thì N giảm.
- **Vì sao giữ pool không sửa PDF:** AI đọc đúng bản reviewer đọc, và S1, S2 đã nằm trong pool này. Cái giá: bài được accept thường có upload bản sửa trong rebuttal, nên pool này có thể ít bài accept (xem mục 6 và 9).
- **Không dùng:** 20 bài calibration của skill A (16-17/11; A đã học từ chúng) và 12 bài phép thử ICLR 3/12 (khác thời điểm, chỉ có thể báo như phân tích độ nhạy nếu tìm đủ file).

## 3. Điều kiện và harness

- **Arm chính:** Claude Opus 5.5 effort high, skill A (bản 17/11, commit 3b6196d; SKILL.md 2ea8800e..., CALIBRATION.md 48f6c7de...), prompt skill sha256 f64e75ec00f3edb7 nguyên văn, mỗi lượt một agent mới (Agent tool, general-purpose, opus, high), workspace sạch (paper.txt + skill/), tối đa 15 search và 15 fetch. Đúng harness của S1 và nghiên cứu skill v1.4, nên ba nhóm dùng chung một arm.
- **Arm phụ có sẵn, không tốn lượt mới:** Claude B, C (main1-20), Amax và Bmax (main1-5), GPT A, B, C (main1-20), Carbon A, B (main1-5), Claude v1.4 và GPT A, v1.4 (S2).
- **GPT A trên S3 (tuỳ chọn):** chỉ chạy nếu quota tuần ChatGPT Plus còn sau 40 lượt GPT của nghiên cứu skill v1.4 (khoảng 1,3-1,5% weekly mỗi lượt, 18 lượt khoảng 25%). Không chạy thì GPT chỉ phân tích trên S1 + S2.
- **Kênh:** Claude trên tài khoản Pro (thread chạy của nghiên cứu skill v1.4 hoặc thread chạy riêng, cùng harness); GPT trên Codex CLI máy tác giả. Không API, không extra usage trả tiền, không cloud credit.
- Không đổi prompt chạy. Score là sản phẩm sẵn có của skill (mục 7 "Score, confidence, lean"), nên không cần thêm dòng nào vào prompt; nhờ vậy S1 dùng lại được.

## 4. Biến AI (trích trước mốc khoá)

Mỗi review.md có mục "Score, confidence, lean" với score band trên một thang AI tự giả định (lượt S1 ghi thang 2027 là UNVERIFIED, thường giả định 0-10), còn ICLR 2027 thật dùng thang 1-4 (thấy trong review đã đóng băng). Nên chỉ dùng thông tin thứ hạng:

- **P_score (chính):** trung điểm score band chia theo thang AI tự nêu: s = (trung điểm - min thang) / (max thang - min thang), trong [0, 1]. Không có band thì suy từ lean theo bảng ở dưới.
- **P_lean (phụ):** lean quy về 5 mức thứ tự: 1 clear reject, 2 reject, 3 borderline reject, 4 borderline accept, 5 accept. Bảng quy đổi s khi chỉ có lean: 0,1; 0,3; 0,45; 0,6; 0,8.
- **P_major (phụ):** số weakness nhãn BLOCK hoặc MAJOR trong review (đảo dấu khi tính tương quan).
- **Cách trích:** script `extract.py` đọc đúng mục 7 bằng regex. Ô nào script không đọc được thì một agent Sonnet đọc đoạn mục 7 (đã bỏ title, id) theo prompt trích cố định; một agent Sonnet thứ hai trích lại độc lập 20% số bài (random.Random(20261213)); báo tỉ lệ khớp. Bảng `predictions.tsv` (label, nhóm, arm, P_score, P_lean, P_major, nguồn trích) khoá bằng sha256 trước mốc.

## 5. Biến người (lấy sau 16/12)

- Lấy sau khi quyết định ra (dự kiến sáng 17/12 giờ VN), bằng trình duyệt trên máy tác giả, gọi API theo lô (`notes?ids=...&details=replies`, không gọi từng bài).
- **Luật số 0:** mở thử 2 bài trong mẫu và thấy Decision công khai trước khi lấy cả lô. Nếu ICLR không công khai quyết định của bài reject thì Chính 2 chỉ còn accept so với chưa rõ và phải ghi lại trước khi phân tích.
- **Y_rating:** điểm trung bình của mọi Official_Review lúc lấy (điểm cuối). Độ nhạy: điểm lúc đóng băng (S1 đóng băng 5/12, S2, S3 lúc chọn bài).
- **Y_dec:** 1 nếu accept (mọi hình thức: poster, spotlight, oral), 0 nếu reject. Bài rút sau mốc chọn bài tính là 0 ở phân tích chính; độ nhạy bỏ hẳn các bài đó.
- Ghi thêm, chỉ để mô tả: meta-review recommendation, hình thức accept.

## 6. Phân tích (định trước)

Đơn vị là bài. Bootstrap 10.000 lần theo bài, seed 20261216. Script `analysis.py` viết và chạy thử trên dữ liệu giả, khoá sha256 trước mốc khoá; sau 16/12 chỉ chạy, không sửa (sửa thì ghi mục 11 và báo cả hai bản).

- **H1 (Chính 1):** Spearman ρ(P_score, Y_rating), CI95 bootstrap. "AI dự đoán được điểm" khi CI95 nằm trọn trên 0.
- **H2 (Chính 2):** AUC(P_score → Y_dec), CI95 bootstrap. "AI phân biệt được accept" khi CI95 nằm trọn trên 0,5. Chỉ là phép thử chính khi có ít nhất 8 bài accept và 8 bài không accept; nếu không thì báo mô tả và ghi lý do.
- **H3 (so với người, leave-one-reviewer-out):** ở mỗi bài, rút ngẫu nhiên một reviewer r; đích là trung bình các reviewer còn lại; "dự đoán người" là điểm của r; AI dự đoán cùng đích. Tính Δρ = ρ_AI - ρ_người, lặp rút r bên trong mỗi vòng bootstrap. Với quyết định: ΔAUC = AUC(P_score) - AUC(điểm của r). Kết luận theo CI95 của Δ: trọn dưới 0 là "AI kém hơn một reviewer", trọn trên 0 là "AI hơn", còn lại là "không tách được với N này" (không gọi là "ngang").
- **Mốc tham chiếu:** AUC của điểm trung bình reviewer với quyết định (đo mức quyết định bám điểm); độ chính xác của luật "luôn đoán reject".
- **Phụ, chỉ báo chiều và CI:** cùng H1, H2 cho GPT A (S1 + S2, cộng S3 nếu chạy); chênh ρ ghép cặp giữa arm A, B, C (20 bài main) và A, v1.4 (S2, từng model); Amax so với A (5 bài); P_lean và P_major thay cho P_score; ρ trong từng nhóm S1, S2, S3.
- **Thăm dò (ghi rõ là thăm dò):** (a) logistic Y_dec ~ Y_rating + P_score, báo hệ số của P_score và likelihood ratio test; (b) bài "AC lệch thứ tự" (accept dưới ngưỡng điểm, hoặc reject trên ngưỡng): AI đứng về phía điểm hay phía AC; (c) bảng lean AI so với quyết định, tỉ lệ AI nói reject; (d) ở 20 bài main: sai số dự đoán điểm có liên quan Top-3 recall (phiên chấm điểm của nghiên cứu chính) không.
- **Power:** với N = 60, phát hiện được ρ khoảng 0,35 trở lên (80%, alpha 0,05). AUC phụ thuộc số bài accept; nếu chỉ khoảng 8-10 bài, CI95 của AUC rộng khoảng ±0,15, nên H2 có thể chỉ là bằng chứng yếu. Với N = 42, ngưỡng ρ khoảng 0,42.

## 7. Rò rỉ và mù

- Mọi lượt AI chạy trước khi quyết định có, nên không thể thấy quyết định.
- Điểm reviewer đã công khai lúc chạy. Prompt cấm mở OpenReview của bài và cấm search title hay tên phương pháp; log URL và query của mọi lượt được kiểm (không fetch forum id nào trong `pool_ids_194.txt`). Ở nghiên cứu chính, 19/70 lượt thấy trang arXiv của chính bài trong kết quả search nhưng không mở; arXiv không có điểm ICLR, nên ghi là hạn chế, không loại.
- Biến AI trích và khoá trước khi lấy biến người, nên người trích không thể bị ảnh hưởng bởi quyết định.

## 8. Ngân sách, lịch, việc của tác giả

Không lượt nào trả phí. Claude dùng quota tài khoản Pro, GPT dùng quota Plus, phân tích chạy trong container.

| Khi nào (giờ VN) | Việc | Ai, ở đâu |
| --- | --- | --- |
| 8/12 | tác giả duyệt protocol, khoá file, ghi nhật ký | tác giả, nghiên cứu này |
| 8-9/12 | Chọn S3 ngay sau khi nghiên cứu skill v1.4 khoá danh sách; kiểm mdate, review, rút bài; PDF sang paper.txt, deidentify, hash. Gộp chung phiên trình duyệt với nghiên cứu skill v1.4 nếu được | nghiên cứu này, trình duyệt máy tác giả |
| 9-13/12 | 18 lượt Claude A high trên S3 (sau hoặc xen với nghiên cứu skill v1.4); GPT A trên S3 nếu còn quota | Thread chạy Pro; Codex máy tác giả |
| đến 14/12 | Viết `extract.py`, `analysis.py`, chạy thử trên dữ liệu giả; trích P_score cho S1, S2, S3 | nghiên cứu này |
| trước 15/12 23:59 | Khoá `predictions.tsv`, `extract.py`, `analysis.py`: sha256 vào nhật ký và một commit trên repo nghiên cứu (chỉ hash và protocol, không id bài) | nghiên cứu này |
| 17/12 | Lấy quyết định và điểm cuối (luật số 0 trước) | nghiên cứu này, trình duyệt máy tác giả |
| 17-20/12 | Chạy analysis.py, viết kết quả | nghiên cứu này |

- **Dừng:** hết quota Pro thì dừng ở ranh giới giữa hai bài, N là số bài đã xong trước mốc khoá. nghiên cứu skill v1.4 chậm thì bài nào của S2 chưa có Claude A trước mốc khoá thì ra khỏi phân tích chính.

## 9. Hạn chế ghi sẵn

- Pool chỉ gồm bài không sửa PDF trong rebuttal; bài accept hay sửa PDF, nên tỉ lệ accept trong mẫu có thể thấp hơn ICLR chung và AUC kém chính xác. Kết quả chỉ nói cho loại bài này.
- Reviewer là reviewer ICLR (venue ML) đọc bài robot learning.
- AI không biết thang 1-4 của ICLR 2027 nên chỉ dùng thứ hạng; không đánh giá calibration tuyệt đối của score.
- Skill A có CALIBRATION.md học từ review ICLR 2027 của bài khác; có thể giúp AI đoán khẩu vị reviewer ICLR năm nay.
- Các arm phụ là mẫu nhỏ (5-20 bài), chỉ mô tả.
- Một người thiết kế, chạy và phân tích; giảm bằng khoá trước biến AI, script và mốc quyết định.

## 10. Đầu ra

- Bài ngắn riêng (arXiv tech report, sau đó tìm venue phù hợp, ví dụ workshop về peer review hoặc proceedings Scopus đầu 2027). Dữ liệu, script và id bài công khai sau khi quyết định ra, cùng đợt công bố dữ liệu của nghiên cứu chính.

## 11. Nhật ký thay đổi

- 7/12/2026: bản nháp (nghiên cứu này). tác giả duyệt 20:41 UTC, chọn N = 60 (S3 = 18 lượt Claude A high trên Pro).
- 7/12/2026 (ghi thêm lúc soạn): Phát hiện quyết định ICLR 2027 ra 16/12, không phải cuối tháng 1, nên đổi từ "chạy sau khi có quyết định" sang dự đoán prospective khoá trước 15/12.
- 7/12/2026 20:50 UTC, trước khi xem bất kỳ bài S3 nào: làm rõ mục 2 "Lấy S3". nghiên cứu skill v1.4 ghi một số bài là "reserve" (đã kiểm điều kiện nhưng không dùng). Các bài này chưa bị dùng và chưa bị loại, nên chúng là bài kế tiếp theo đúng thứ tự tầng và được xét trước cho S3. Chỉ bỏ bài đã dùng (main, pilot, new1-new20), bài nghiên cứu skill v1.4 loại (rút) và bài bị arXiv push-down. Danh sách ứng viên theo thứ tự: `select/s3_candidates.tsv` (sha256 8d439d05...). Việc chọn và đóng băng do nghiên cứu skill v1.4 làm trong cùng phiên trình duyệt, theo đúng kiểm tra của nghiên cứu skill v1.4 mục 3.
- 7/12/2026 21:10 UTC, trước mọi lần trích: đổi cách trích ở mục 4. Thử trên 74 review Claude có sẵn của S1 cho thấy mục score viết rất khác nhau (thang 1-4, 0-10, 1-10, có review nêu hai thang), nên regex dễ lấy nhầm số. Cách mới: `extract.py` chỉ cắt mục score thành snippet mù (mã Random(20261214)) và đếm P_major bằng regex trong mục weaknesses; hai agent trích độc lập toàn bộ snippet theo `EXTRACT_PROMPT.md` (thay vì 20%); chỗ hai lượt lệch (P_score lệch hơn 0,05 hoặc lean khác) thì có lượt thứ ba, lấy trung vị. Khi review nêu nhiều thang, lấy band nêu đầu tiên. Script và prompt: `analysis/` (SHA256SUMS).
- 8/12/2026 09:25 UTC: lỗi đóng gói, không ảnh hưởng dữ liệu. MANIFEST.sha256 trong gói Pro S3 có một dòng hash cho chính nó (hash file rỗng, ghi lúc file đang được tạo), nên `sha256sum -c` báo 1 FAILED; cả 72 dòng nội dung đều OK. Thread chạy Pro tiếp tục và ghi vào runs/deviations.md. S3 bắt đầu chạy lúc ~09:23 UTC.
- 8/12/2026 14:40 UTC: 18 lượt S3 trên Pro xong 12:22 UTC (runs/, deviations.md). r13_12: lượt đầu bị cắt vì giới hạn 5 giờ; chạy lại #1 bị safety classifier chặn, không có output; chạy lại #2 xong nhưng cũng bị classifier ngắt một lần và log ghi model chuyển từ claude-opus-5-5 sang claude-opus-4-8 giữa phiên. Theo mục 2 (bị safety filter chặn sau một lần chạy lại thì thay bằng bài kế tiếp cùng tầng), r13_12 ra khỏi phân tích chính; output chạy lại #2 chỉ dùng cho một kiểm tra độ nhạy mô tả. Bài thay: r13_19 = 75Wo4JB0F7 (high, hạng 7 trong selection_log_r13.tsv). Lượt của r13_19 chạy trong project này trên hạn mức Max, cùng harness Agent (opus, high, prompt f64e75ec), ghi là lệch kênh. r13_8: log thiếu khoá n_searches, n_fetches nhưng danh sách đủ (9, 12), giữ.
- 11/12/2026 01:25 UTC, trước mọi lượt Neon: thêm arm mô tả Neon (Gemini app, Neon High, Temporary chat) trên cùng 60 bài. Chi tiết ở `protocol_addendum_neon.md` (sha256 15a84f070b50a2fc1873acf39f44ec01bc88b2e1654eec5eda347942489e2c93). tác giả duyệt 01:18 UTC. Không đổi arm chính, H1, H2 hay mốc khoá.
- 12/12/2026 18:20 UTC, trước mọi lần trích: (a) Trích arm Claude và GPT ngay (tác giả muốn dùng quota tuần còn lại; mọi lượt Claude và GPT đã xong), còn arm Neon trích sau trong một lô riêng cùng script và prompt khi phiên chạy Neon chạy xong, vẫn trước mốc khoá. (b) Sửa lỗi cắt snippet trong `extract.py`: review GPT dùng heading cấp 1 ("# 7. Score band") nên bị bỏ qua và rơi vào fallback (7/263 snippet), và 2 snippet lấy nhầm heading weakness có chữ "score". Thêm lượt tìm đầu tiên: heading mọi cấp có tiêu đề bắt đầu bằng số mục rồi score/rating/recommendation/lean. Sau sửa, cả 263 snippet bắt đầu bằng đúng heading mục score. Không đổi prompt trích, mã Random(20261214) hay cách combine. sha256 mới trong `analysis/SHA256SUMS`. (c) r13_12 (đã thay) được trích với nhóm "S3x" để không vào phân tích chính.
- 13/12/2026 08:10 UTC, trước lần trích Neon: phiên chạy Neon chốt arm Neon với 60/60 review hợp lệ (tác giả xác nhận đã chạy xong). Review Neon được chép từ chữ trên trang hoặc tác giả dán, nên mất dấu heading markdown ("7. Score Band, ..." thay vì "## 7. ..."), và extract.py không tìm được mục score. Thêm bước chuẩn hoá `extract_neon/normalize_neon.py`: chỉ thêm "## " trước các dòng tên mục cấp cao của skill (số 0-9 rồi tên mục chuẩn), không đổi chữ nào khác; bản chuẩn hoá ở `extract_neon/normalized/`. Sau đó chạy extract.py, prompt và combine y như lô chính, trong thư mục riêng `extract_neon/`. Cả 60 snippet bắt đầu bằng đúng heading mục 7.
