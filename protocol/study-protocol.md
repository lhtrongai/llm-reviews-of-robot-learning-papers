# Protocol: LLM reviewer có đoán đúng complaint của reviewer trên bài robot learning không

Bản nháp ngày 2/12/2026, viết lại 4/12/2026 (18:50) để chuyển từ CoRL 2026 sang ICLR 2027 (lý do ở nhật ký cuối). Chốt xong trước khi chạy lượt ICLR đầu tiên; sau đó chỉ sửa kèm lý do và ngày. Bản đăng ký chi tiết (seed, danh sách bài, hash) nằm trong nhật ký đăng ký trước của tác giả; seed và hash có trong repo này. Lịch chạy và chia chat: mục 10.

## Luật số 0: có review thật mới được chạy
- Trước khi chạy bất kỳ lượt nào: mở thử bài trong mẫu trên OpenReview và thấy review thật nằm đó. Không dựa vào trang chính sách của venue.
- Mỗi bài trong mẫu phải có từ 3 Official_Review công khai lúc chọn bài; review được tải và đóng băng ngay lúc chọn (lưu file và hash, không mở nội dung trước khi chạy xong).
- Kiểm 4/12/2026, 17:25-18:45: ICLR 2027 đạt (chi tiết trong nhật ký nghiên cứu CoRL, mục "Kiểm venue thay thế").

## 0. Đóng góp của bài
1. Bộ skill robot-paper-review: quy trình review mù cho robot learning (lấy luật venue lúc chạy, checklist theo nhóm lỗi, ba góc nhìn reviewer, luật xếp hạng, bước sàng lọc desk reject). Mô tả thiết kế và lý do của từng bước.
2. Catalog complaint và praise: cách xây (mã hoá review công khai tới khi bão hoà, đăng ký trước, khoảng 80 bài, 5 chủ đề, nhiều venue, người chấm thứ hai) và nội dung (nhóm lỗi, tỉ lệ là lý do reject, tỉ lệ rebuttal giải quyết, lời khen nào bù được lời chê). Nguồn số liệu: CALIBRATION.md và references/ trên repo.
3. Đánh giá: phép thử ICLR 2027 (mục 2b) và nghiên cứu chính trên mẫu ICLR 2027 mới (mục 3), kể cả kết quả âm.
- Trước khi nộp: công khai đúng hai phiên bản đã thử (commit 3b6196d và e06dca9), sau khi quét mã nội bộ và khoá bí mật. Các phiên bản cải tiến sau này có thể giữ riêng.

## 1. Câu hỏi
- Câu chính: reviewer AI (model + harness + skill robot-paper-review) bắt được bao nhiêu complaint mà reviewer thật nêu ra trên bài robot learning ở ICLR 2027, so với một reviewer người, trên cả bài điểm thấp lẫn bài điểm cao?
- Câu phụ 1: thêm catalog complaint có làm AI bắt đúng hơn không? Phép thử ICLR (mục 2b) cho kết quả âm; câu hỏi là kết quả đó có lặp lại trên một mẫu ICLR mới lớn gấp đôi không, và có giữ ở effort max (cấu hình tác giả dùng thật) không.
- Câu phụ 2: dùng skill có hơn không dùng skill không?
- Câu phụ 3: chiều của các phép so có giữ ở model hãng khác (GPT-6.2 Sol, Gemini 4 Carbon) không?
- Câu phụ 4 (thăm dò): AI đoán complaint ở bài điểm thấp có khác ở bài điểm cao không? Mỗi nhóm khoảng 7 bài, chỉ báo chiều và chênh, không kết luận chắc.
- Không trả lời: sửa theo AI có làm tăng khả năng accept không; AI có đoán đúng quyết định accept hay reject không (quyết định ICLR 2027 ra tháng 1/2027, sau hạn nộp; có thể thêm sau như phân tích phụ).

## 2. Mẫu
- Nguồn: ICLR 2027 trên OpenReview (venue ICLR.cc/2027/Conference). Review viết 10/2026, công khai 5/11/2026, sau knowledge cutoff của mọi model dùng trong nghiên cứu (Opus 5.5: 6/2026; GPT-6.2 Sol: 1/6/2026; Gemini 4 Carbon: 3/2026).
- Pool:
  - Bài đang review (venueid .../Submission), title hoặc keyword thuộc robot learning (cùng biểu thức lọc đã dùng khi kiểm 4/12).
  - Note bài có ngày sửa cuối (mdate) là 5/10/2026 hoặc sớm hơn, tức tác giả không sửa gì sau khi review bắt đầu, nên PDF hiện tại là bản reviewer đã đọc (413 bài lúc kiểm 4/12). Bài rút bị loại vì không xác định được PDF có đổi khi rút.
  - Đóng góp chính thuộc một trong 4 chủ đề catalog đã bão hoà (đánh giá và robustness của policy robot; manipulation methods; locomotion, humanoid, RL và sim-to-real; dataset và benchmark), xét theo title và abstract, ghi lý do một dòng.
  - Không có trong catalog và không thuộc 12 bài đã chạy ở phép thử ICLR (so id).
  - Có từ 3 Official_Review công khai.
- Chia tầng theo điểm: điểm trung bình các review lúc đóng băng. Ngưỡng là tam phân vị của điểm trung bình trên toàn pool đủ điều kiện, tính trước khi xáo. Lấy 7 bài tầng thấp, 7 bài tầng giữa, 6 bài tầng cao.
- Thứ tự: trong mỗi tầng sắp theo id rồi xáo bằng seed cố định (ghi trong đăng ký). Bài có arXiv v1 ngày 30/6/2026 hoặc sớm hơn bị đẩy xuống cuối tầng.
- 20 bài chính + 2 bài chạy thử (bài kế tiếp sau mẫu chính ở tầng giữa và tầng thấp).
- Bài bị bộ lọc an toàn chặn ở bất kỳ điều kiện nào (sau một lần chạy lại) thì bỏ và lấy bài kế tiếp trong cùng tầng. Bài mà output trích lại chính review của nó, hoặc mở forum hay review của chính nó, cũng bị thay.
- Bản bài AI đọc: PDF hiện tại trên OpenReview (bản ẩn danh, đúng bản reviewer đọc), chuyển sang text, chạy deidentify.py để bỏ URL và dấu vết còn sót.

## 2b. Bằng chứng đã có: phép thử mù ICLR 2027 (3/12/2026)
- 10 bài robot learning ICLR 2027, đăng ký trước, Opus 5.5 effort high, full mode, tối đa 15 search và 15 fetch mỗi lượt.
- Bản 17/11 (commit 3b6196d, không catalog) so với bản 1.3.2 (commit e06dca9, có catalog).
- Top-3 recall: 49% so với 40% (bản 1.3.2 thấp hơn ở 8/10 bài). Trên issue đồng thuận: 61% so với 51%, CI95 [-20, -2]. Precision: 59% so với 61%.
- Người chấm thứ hai đồng thuận 87-91%. Chi tiết trên nhật ký nghiên cứu của phép thử.

## 3. Điều kiện so sánh
Các điều kiện:
- A. Bản 17/11 (commit 3b6196d, chỉ SKILL.md và CALIBRATION.md, không catalog), full mode, venue ICLR 2027 main track.
- B. Bản 1.3.2 (commit e06dca9, có catalog), full mode, cùng venue.
- C. Cùng model, không skill, prompt reviewer chung (cùng nội dung với prompt không skill đã viết 4/12, đổi venue sang ICLR 2027).
- D. Mốc từ con người: với mỗi bài, coi một reviewer thật là "dự đoán", đo xem reviewer đó bắt được bao nhiêu complaint của các reviewer còn lại. Không tốn chi phí model.

Các phần:
1. **Lõi (bắt buộc):** Opus 5.5 effort high x 20 bài x A và B (40 lượt), cộng D.
2. **Kiểm max (bắt buộc):** Opus 5.5 effort max x 5 bài đầu của mẫu chính (theo thứ tự đăng ký, lấy xen kẽ các tầng) x A và B (10 lượt).
3. **Không skill:** Opus 5.5 effort high x 20 bài x C (20 lượt).
4. **GPT:** gpt-6.2-sol effort max trong Codex CLI x 20 bài x A và B, rồi C.
5. **Gemini 4 Carbon:** Carbon High trong Antigravity x 5 bài của phần kiểm max x A và B (10 lượt). Chỉ 5 bài vì mỗi lượt tác giả chép kết quả bằng tay.
- Phần 2 và phần 5 so A với B bên trong chính phần đó.
- Phần GPT và Carbon chỉ so chiều với Opus; không kết luận model nào hơn vì khác cả model lẫn harness.
- Phần nào không chạy thì ghi vào hạn chế, không chạy dở một nửa.

## 4. Harness và cấu hình
- Mọi lượt Claude (lõi, kiểm max, không skill): mỗi lượt một agent Opus 5.5 mới trong phiên Claude Code cloud (công cụ Agent, cùng cách chạy với phép thử ICLR mục 2b và lõi CoRL), chốt 5/12/2026. Agent chỉ nhận prompt chạy cố định; effort đặt theo từng phần (high hoặc max). Claude Code CLI lồng trong container cloud không xác thực được (thử 5/12: api_error), và chạy nửa lõi bằng CLI trên máy tác giả là trộn harness, nên không dùng CLI cho lượt Claude.
- Cách ly memory: không tắt memory của tài khoản (tắt thì coordinator và mọi thread mất project memory). Prompt cấm dùng memory, ghi chú hay nguồn ngoài workspace. Ở chạy thử, agent ghi vào log.json (trường "context_check") việc ngữ cảnh hệ thống của nó có chứa thông tin về tác giả, project hay nghiên cứu này không; người điều phối chỉ đọc trường đó. Nếu có thì báo tác giả trước khi chạy lõi.
- Kênh Claude, theo thứ tự (chốt 5/12/2026, sửa 18:05):
  1. Credit cloud của project này (90 USD lúc 5/12).
  2. Hạn mức của tài khoản Max chính, chạy tiếp ngay trong project này, cùng phiên và cùng agent cloud.
  - Tài khoản Pro riêng không còn trong thứ tự (tác giả chọn 5/12 18:05); chỉ dùng nếu tác giả mở lại.
  - API không dùng cho lượt Claude: harness agent cloud không chạy bằng API key.
  - Chia theo bài: mọi lượt của một bài (A, B, C, và max nếu có) chạy trên cùng một kênh. Chạy theo thứ tự đăng ký (xen kẽ ba tầng điểm), nên mỗi kênh đều có bài của cả ba tầng.
  - Chuyển kênh ở ranh giới giữa hai bài: trước mỗi bài mới, nếu kênh hiện tại không còn đủ cho cả bài (theo chi phí hoặc hạn mức đo ở chạy thử) thì bài đó và các bài sau sang kênh kế tiếp. Lượt bị cắt giữa chừng thì chạy lại từ đầu trên kênh kế tiếp, ghi lại.
  - Ghi kênh của từng lượt; khi báo kết quả, kiểm thêm chênh theo kênh. Hai kênh cùng project, cùng phiên và cùng harness, chỉ khác nguồn trả tiền.
- Phần GPT: Codex CLI 0.174.0 trên máy tác giả, CODEX_HOME riêng, gpt-6.2-sol effort max, sandbox unelevated, web search live, tính vào subscription ChatGPT Plus (khoảng 9% hạn mức 5 giờ và 1,5% hạn mức tuần mỗi lượt).
- Phần Carbon: Antigravity desktop (This Computer, No Project, quyền Default, chỉ cấp quyền đọc file gộp skill và paper.txt), theo quy trình review mù của tác giả. Mỗi bản (A, B) là một file gộp (SKILL.md, CALIBRATION.md và references nếu có, đã bỏ link GitHub chứa username). Antigravity không đọc được trang web (chỉ search); ghi vào hạn chế.
- Cố định: tên model đầy đủ, effort theo từng phần, full mode, tối đa 15 search và 15 fetch mỗi lượt (đặt bằng prompt), cùng một nội dung prompt chạy (đổi venue sang ICLR 2027 so với bản CoRL).
- Mỗi lượt một workspace sạch: chỉ paper.txt + bộ skill của điều kiện đó. Liệt kê file thư mục skill ở đầu mỗi lượt.
- Cấm trong lượt: mở bất kỳ trang OpenReview nào của bài ICLR 2027, search title hay tên phương pháp của bài, đọc file ngoài workspace. Mọi URL và query được ghi log; lượt vi phạm thì chạy lại từ đầu.
- Mỗi lượt ghi: tài khoản và kênh, model, effort, phiên bản skill và CLI, thời gian, token hoặc chi phí, hạn mức sau lượt. Lưu log ngay sau mỗi lượt. Lượt bị cắt ngang thì chạy lại từ đầu.
- Công khai khi nộp: hai phiên bản skill đã thử, harness, file cấu hình, script chạy, toàn bộ review AI thô và bảng mã hoá complaint thật.

## 5. Chấm
- Chấm tất cả các phần ở cùng một nơi (một thread chấm trong project "Robot Paper Review" bên tài khoản Pro, từ 5/12), cùng người mã hoá, cùng model và prompt chấm cho mọi điều kiện.
- Review thật: dùng bản đã đóng băng lúc chọn bài (reviewer còn sửa review trong rebuttal); ghi ngày tải.
- Mã hoá complaint thật vào nhóm lỗi của catalog TRƯỚC khi mở output AI. Đánh dấu complaint có từ 2 reviewer trở lên. Agent mã hoá không thấy output AI.
- Chấm mù: các bản AI hiện dưới tên ngẫu nhiên theo từng bài, bảng ánh xạ chỉ mở sau khi chấm xong.
- Metric định trước: top-3 recall ghép cặp theo bài (chính), precision (chốt chặn), full-list recall, top-3 recall trên issue đồng thuận. Một phần = 0.5 (chính), báo thêm độ nhạy với 0 và 1.
- Người chấm thứ hai (Sonnet) chấm lại ít nhất 20% số bài; báo đồng thuận và kappa.
- So từng cặp điều kiện bằng chênh ghép cặp theo bài, CI95 bootstrap 10.000 lần. Câu phụ 1 gọi là lặp lại nếu chênh trung bình B trừ A nhỏ hơn 0 và B cao hơn A ở dưới một nửa số bài; lặp lại chắc chắn nếu CI95 nằm trọn dưới 0. Phần 5 bài (max, Carbon) và câu phụ 4 chỉ báo chiều và chênh trung bình.
- Mốc người: xoay theo từng reviewer thật; AI được chấm trên đúng các đích đó.

## 6. Chạy thử trước (2 bài)
- 2 bài x A và B (4 lượt) trên credit cloud của project: đo thời gian, token và chi phí mỗi lượt, kiểm cấu hình và điều kiện mù. Không tính vào mẫu chính. Từ số đo, tính lại lịch ở mục 10 trước khi chạy lõi.

## 7. Ngân sách và dừng
- Lõi, kiểm max, không skill: credit cloud của project (90 USD), rồi hạn mức subscription Max chính trong cùng project; cùng harness agent cloud (mục 4).
- API: không dùng cho lượt Claude.
- Phần chấm: tài khoản Pro (có thêm usage), toàn bộ ở một thread; khoảng 6 triệu token.
- Subscription ChatGPT Plus: phần GPT (60 lượt khoảng 90% hạn mức tuần; bản C chạy sau khi hạn mức tuần reset).
- Gói Google (Antigravity): phần Carbon; tốn thời gian của tác giả để chép kết quả.
- Phí SCI-2027: 220 USD nếu trình bày online. Hạn SCI 30/12.
- Dừng nếu: bài trong mẫu không có review công khai (luật số 0).

## 8. Venue
- Đích: SCI-2027 (Springer LNNS, Scopus), Track 1, hạn 30/12/2026, 10-12 trang, nộp online. Một tác giả.
- Nếu không kịp mà không cắt bước bắt buộc: MAPR 2027.
- arXiv: cs.RO làm danh mục chính (đã có endorsement), cross-list cs.AI và cs.DL; đăng gần lúc nộp, sau khi hỏi chính sách preprint của SCI.

## 9. Hạn chế ghi sẵn
- Reviewer là reviewer ICLR (venue ML) đọc bài robot learning, không phải reviewer của venue robotics; không còn phép so giữa hai loại venue.
- Mẫu chỉ gồm bài không sửa sau khi review bắt đầu; có thể lệch so với toàn bộ bài robot learning ở ICLR 2027. Không có bài rút và chưa có quyết định cuối; "bài yếu" là bài điểm thấp.
- Catalog và calibration của skill có dùng review ICLR 2027 của các bài khác, nên skill được thử trên đúng loại review nó đã học; kết quả có thể cao hơn ở venue mới.
- Kết luận gắn với cấu hình model + harness + skill + effort. Phần max và Carbon chỉ 5 bài; Carbon đọc skill dưới dạng file gộp và không đọc được trang web.
- Mẫu nhỏ (10 bài phép thử, 20 bài nghiên cứu chính; câu phụ 4 khoảng 7 bài mỗi nhóm).
- Người viết skill cũng là người chấm (giảm bằng chấm mù, người chấm thứ hai và mã hoá trước).
- Chạy trên hai kênh trả tiền (credit cloud, rồi hạn mức Max) trong cùng project và cùng harness agent cloud; giảm bằng chia theo bài và báo chênh theo kênh. Agent cloud ở project này có thể thấy memory của project (không tắt được riêng); prompt cấm dùng và chạy thử kiểm.

## 10. Lịch chạy và chia chat (4/12/2026, tính lại sau chạy thử)
| Khi nào | Việc | Chat | Kênh |
| --- | --- | --- | --- |
| 5/12 | Đăng ký trước (nhật ký nghiên cứu mới), chọn bài và đóng băng review qua trình duyệt trên máy tác giả, dựng workspace lượt Claude trong cloud; giao danh sách mẫu và PDF đã đóng băng cho GPT/Carbon run session | setup session | Credit cloud |
| 5-6/12 | Chạy thử 4 lượt, đo chi phí mỗi lượt | setup session | Agent cloud, credit cloud |
| 6-12/12 | Lõi 40 lượt, không skill 20 lượt, kiểm max 10 lượt | setup session | Agent cloud: credit cloud, rồi hạn mức Max |
| 5-16/12 | GPT: dựng gói, A và B trước, C sau khi hạn mức tuần reset 11/12 | GPT/Carbon run session - Run - ICLR GPT and Carbon arms | Codex CLI, ChatGPT Plus |
| 5-16/12 | Carbon: dựng gói, 10 lượt | GPT/Carbon run session - Run - ICLR GPT and Carbon arms | Antigravity, tác giả chép kết quả |
| 7-9/12 | Chấm tất cả các phần (bước 1 đã khoá 5/12) | grading session (project Pro) | Tài khoản Pro |
| Từ 5/12, song song | Viết phần skill và catalog | Chat viết bài | |
| 20-29/12 | Viết phần kết quả, công khai hai phiên bản skill, nộp SCI | Chat viết bài | |

- Chuyển file: setup session đóng băng mẫu, review và PDF (kèm hash) rồi giao cho GPT/Carbon run session; GPT/Carbon run session dựng gói GPT và Carbon trên máy tác giả, chạy song song với phần Claude; kết quả để trong thư mục study_files trên máy tác giả; setup session lấy về chấm chung.
- Các bước bắt buộc (luật số 0, lõi, kiểm max, chấm mù có người chấm thứ hai, mốc người) không bị cắt vì thiếu thời gian; không kịp thì lùi venue (MAPR 2027).
- Các phần thêm (không skill, GPT, Carbon) cũng chạy hết; chỉ khi chọn giữ hạn SCI mà không kịp mới bỏ, theo thứ tự Carbon, GPT, không skill. tác giả quyết khi tới lúc.

## Nhật ký thay đổi
- 2/12/2026: bản nháp đầu và các sửa đổi trong ngày.
- 3/12/2026: cố định bản 17/11 sau phép thử ICLR; kết hợp hai câu hỏi; điều kiện A, B, C, D; full mode; chia lõi và phần thêm; thêm mục 0.
- 4/12/2026 (00:20-00:45): ưu tiên bản trước review và cột "issue còn đúng"; thêm phần kiểm max qua API, phần Carbon, mục 10; các bước bắt buộc không cắt vì thời gian.
- 4/12/2026 (17:15-18:50): nghiên cứu CoRL 2026 dừng trước khi chấm. Review thật của CoRL 2026 không có trên OpenReview (kiểm 7 bài, có đăng nhập), dù trang chính thức ghi sẽ công khai; chat làm catalog đã ghi từ 20/11 là CoRL 2025 và 2026 không có review. Lỗi thiết kế: chốt venue theo trang chính sách mà không mở thử một bài. Các lượt CoRL đã chạy (lõi 40, không skill 20, max 10, GPT và Carbon một phần) không chấm được; số liệu và chi phí giữ trong nhật ký nghiên cứu CoRL. Thêm luật số 0. Chuyển sang ICLR 2027: review công khai sau cutoff, có cả bài điểm thấp, PDF của 413 bài không sửa sau 5/10 là bản reviewer đọc (bỏ cột "issue còn đúng"). Thêm câu phụ 4 (thăm dò); câu phụ 1 thành lặp lại trên mẫu mới. Mọi lượt Claude chạy bằng Claude Code CLI trên máy tác giả, tài khoản Pro riêng rồi Max, với ba luật chia tài khoản; không dùng API. GPT dùng gpt-6.2-sol effort max (cùng tầng Opus; Astra quá tốn hạn mức Plus). tác giả duyệt 18:46.
- 5/12/2026 (setup session): Kênh Claude đổi thành Pro, rồi API, rồi Max (mục 4, 7, 9): API dùng hết credit còn lại, trần bằng số dư lúc chuyển trừ 3 USD, chạm trần tự chuyển Max; dừng hỏi tác giả trước khi chuyển Pro sang API; mỗi kênh một hồ sơ CLI riêng, preflight kiểm apiKeySource. Sửa trước khi ghi đăng ký trước.
- 5/12/2026 (setup session, sau dòng trên, trước đăng ký trước): tác giả có 90 USD credit cloud cho project và muốn chạy ở đây trước. Harness lượt Claude đổi thành agent cloud (tác giả chọn trên card): CLI lồng trong container không xác thực được, và giữ một harness cho cả lõi. Kênh: credit cloud, rồi Pro (agent cloud), rồi Max; bỏ API khỏi lượt Claude. Không tắt memory tài khoản; cách ly bằng prompt và kiểm ở chạy thử (mục 4).
- 5/12/2026 (setup session, 17:23): tác giả mở chat riêng "GPT/Carbon run session - Run - ICLR GPT and Carbon arms" để chạy GPT và Carbon song song với phần Claude. setup session giữ phần Claude, chọn mẫu, đóng băng và chấm; giao mẫu và PDF cho GPT/Carbon run session (mục 10). Không đổi thiết kế.
- 5/12/2026 (setup session, 18:05, trước chạy thử): tác giả chọn khi hết 90 USD credit cloud thì chạy tiếp ngay trong project này bằng hạn mức tài khoản Max, bỏ bước tài khoản Pro (mục 4, 6, 7, 9, 10). Cùng phiên, cùng harness; chỉ khác nguồn trả tiền.
- 5/12/2026 (setup session, 18:48, sau chạy thử, trước lõi): context_check của 4 lượt chạy thử đều là yes (ngữ cảnh hệ thống của agent có danh sách skill đã cài, tên connector, username một connector; không có gì về bài hay nghiên cứu). tác giả chọn thêm một câu vào prompt A, B, C: cấm gọi skill, plugin, connector, MCP hay memory đã cài (A, B: skill duy nhất là các file trong skill/ của workspace). Hash mới: skill f64e75ec00f3edb7, không skill 493fbe3a69af212c. Không tạo được loại agent chỉ có công cụ file, shell, web giữa phiên.
- 5/12/2026 (setup session, 20:50): hạn mức tuần Max còn khoảng 10%. main5-main20 chạy bên project Pro (thread Claude run session main5-20, cùng harness). tác giả chọn chấm toàn bộ bên tài khoản Pro, trong một thread, cùng model và prompt chấm cho mọi điều kiện (mục 5, 7). Bước mã hoá review thật làm trước, độc lập với output AI.
- 5/12/2026 (setup session, 21:10): tác giả chọn chấm bước 2 khi đủ mọi arm của mỗi bài (Claude, GPT, Carbon), một agent chấm mọi bản của một bài. GPT bản C chạy ngay sau A và B (không chờ reset 11/12), dự kiến GPT xong tối 6/12; chấm bước 2 bắt đầu khoảng 7/12 khi Carbon cũng xong (thay mốc 16-20/12 ở mục 10). Bước 1 (mã hoá review thật) đã khoá 5/12 trong thread grading session bên Pro.
- 5/12/2026 (setup session, 23:05): tác giả đổi ý, chấm bước 2 thành hai đợt: 2a chấm các bản Claude của cả 20 bài ngay (mỗi bài một agent Opus chấm mọi bản Claude, tên ngẫu nhiên Random(20261206+N), Sonnet chấm lại 4 bài theo Random(20261205)); 2b chấm GPT và Carbon sau, cùng RUBRIC.md. Kiểm độ lệch giữa hai đợt: ở 2b chấm lại bản Claude của 3 bài (Random(20261207)) dưới tên mới, báo đồng thuận, kappa và chênh Top-3 recall. Chi tiết: STEP2_CLAUDE.md. So Claude với GPT, Carbon là so giữa hai đợt chấm, nên chỉ báo mô tả kèm độ lệch đo được.
- 6/12/2026 (setup session, 07:30): bước 2b chia hai đợt theo tác giả: 2b-Carbon chấm ngay (main1-5, Carbon A và B), 2b-GPT sau. Ở 2b-Carbon, mỗi bài một agent Opus chấm mù 4 bản (Carbon A, B và Claude A, B high) theo Random(20262206+N), nên so Carbon với Claude nằm trong cùng người chấm; 10 bản Claude được chấm lại để đo độ lệch so với 2a. Bản Carbon được làm sạch trước khi làm mù: bỏ dòng nhật ký công cụ Antigravity phía trên tiêu đề đầu tiên, thay token lộ arm (skill_armA_merged.md, armA, armB) và tiền tố đường dẫn thư mục máy; bản Claude giữ bản sao byte. Không có người chấm thứ hai ở đợt này. Ba bài kiểm độ lệch đã đăng ký (main9, 12, 13) giữ cho 2b-GPT. Chi tiết: STEP2B_CARBON.md.
