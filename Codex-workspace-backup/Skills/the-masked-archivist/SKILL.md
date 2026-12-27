---
name: the-masked-archivist
description: Xây dựng, so sánh, dịch, rà, chấm và bàn giao kịch bản điều tra cho The Masked Archivist (TheMaskedArchivist, TMA). Dùng cả khi người dùng nói “mở hồ sơ”, “sửa tập”, “chấm lại” trong dự án này. Không dùng cho kênh khác hay chỉ sửa website.
---

# The Masked Archivist

## Xác định đúng hồ sơ

- Xác định kênh qua đề bài, cuộc trò chuyện hoặc thư mục. Kiểm mã, tiêu đề, phiên bản, ngôn ngữ và phạm vi. Chỉ đánh giá khi được nhờ chấm. Giữ bản đã duyệt và những đoạn được yêu cầu giữ. Khi sửa, tạo phiên bản mới và nêu khác biệt. Trao đổi tiếng Việt. Mặc định lời thu, chữ trên hình và chỉ dẫn dựng bằng tiếng Anh phổ thông, phụ đề Việt. Nếu người dùng muốn duyệt tiếng Việt trước, ghi trạng thái bản duyệt và giữ sẵn vị trí hai câu nhận diện.
- Tìm thư mục the-masked-archivist có các tệp quy trình trong kho dự án, kể cả checkout ẩn như .mh370-publish. Khi có thể, đối chiếu [kho chính](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/the-masked-archivist) với bản đang làm. Ưu tiên yêu cầu hiện tại rồi quy trình mới nhất. Nếu thiếu kho, dùng bản ngoại tuyến trong storytelling-vi/production-workflows/the-masked-archivist ở thư mục skills cùng cấp. Không lấy riêng phiếu rà nhịp làm toàn bộ quy trình.
- Đọc quy-trinh-kich-ban.md cho đề tài, nhịp, điểm và mã tập. Khi viết, sửa, dịch hoặc nghiệm thu, đọc thêm nhan-dien-nhan-vat.md và phần liên quan của quy-trinh-va-tieu-chuan-kich-ban-ban-giao.md, gồm bộ 10 quy tắc. Phân biệt mục bắt buộc với gợi ý. Bảng 10 quy tắc viết khác bảng 10 mục chấm. Với lời Việt, vận dụng nguyên tắc chung của storytelling-vi nếu có. Không lặp vòng gọi skill.
- Mã K dùng trong kho đề tài và đề cương. Cấp số tập khi chính thức viết, đối chiếu số đã dùng và giữ mã K lịch sử. Không ghi lên kho công khai chỉ vì đang viết.

## Không đưa số Case vào nội dung khán giả

**Quy tắc thường trực, bắt buộc, từ 27/12/2026.** Tuyệt đối không nhắc, hiển thị hoặc mô tả số Case, số tập, mã hồ sơ hay mã K trong nội dung hướng tới khán giả, dù viết bằng chữ, chữ số hay số La Mã.

- **Phạm vi cấm.** Kịch bản và lời thoại Anh/Việt, lời thu, phụ đề. Tiêu đề, thumbnail, mô tả video, tên chapter. Prompt tạo ảnh và video AI. Chữ trên màn hình. Intro, outro, CTA. Bìa hồ sơ, tài liệu, con dấu, đạo cụ và mọi chi tiết trong cảnh dựng.
- **Chỉ dùng nội bộ.** Số tập, mã K và mã cue chỉ nằm trong hệ thống quản lý, tên tệp, bảng theo dõi và hồ sơ kỹ thuật bàn giao, gồm dòng tiêu đề quản lý ở đầu tệp.
- **Cách thay thế.** Khi cần nhận diện hồ sơ trên hình, dùng tên sự kiện, địa danh hoặc bìa hồ sơ không đánh số. Trong prompt, tả bìa trơn hoặc ghi đúng tên sự kiện.
- **Giữ nguyên.** Số liệu lịch sử, ngày tháng, số nạn nhân, khoảng cách và những con số có ý nghĩa thực tế trong câu chuyện. Giữ nguyên văn câu nhận diện đã khóa “This channel opens real case files on Earth and science. Let's open this one.”
- **Cổng kiểm bắt buộc trước khi duyệt kịch bản và trước khi đóng gói.** Rà lời Anh/Việt, SRT, tiêu đề, thumbnail, mô tả, chapter, cột Text, mô tả hình và mọi prompt. Tìm Case, Episode, File, No., #, Tập, Hồ sơ, Vụ, Mã đi kèm số ở cả ba dạng, cùng mã K. Đọc từng kết quả để phân biệt với số liệu thật. Xem cả hình đã tạo, vì AI có thể tự thêm số lên bìa hoặc con dấu. Phát hiện vi phạm thì sửa và rà lại trước khi bàn giao.
- **Áp dụng.** Mọi hồ sơ làm từ 27/12/2026, gồm Hồ Nyos. Không rà lại các tập trước, không sửa hồ sơ đã bàn giao.

Tự áp dụng ở mọi cuộc trò chuyện, không chờ chủ kênh nhắc lại.

## Từ vật chứng đến câu chuyện

1. Chọn một mâu thuẫn có thể kiểm tra. Viết một câu về điều người đã biết vụ việc vẫn muốn khám phá. Chốt cùng lúc câu hỏi trên tiêu đề, hình thumbnail, hành động mở, câu trả lời có thể bảo vệ và hệ quả với con người. Kiểm tra quyền hoặc hình thay thế cho vật chứng quyết định.
2. Với từng tuyên bố quan trọng, lập hàng **nhận định | sự kiện, quan sát, giả thuyết hay cáo buộc | nguồn gốc và trang, hình hoặc timestamp | phản chứng | giới hạn | cách nói và nhãn**. Thống nhất múi giờ, đơn vị và ghi phép đổi. Không dùng ảnh minh họa, bình luận hay lời một tác giả làm bằng chứng độc lập.
3. Mỗi chương đi từ câu hỏi, qua manh mối và phép kiểm, đến điều thay đổi. Để phát hiện dẫn sang câu hỏi tiếp. Đặt câu hỏi “Ta tự kiểm tra được gì?” khi lên đề cương. Có thể chỉ là đọc chéo hai nhật ký. Nếu không đủ dữ liệu, thuật lại phép kiểm của nguồn và nêu giới hạn. Khi có video tham khảo hoặc mô hình, đọc [Cách thử giả thuyết và đối chiếu MH370](references/doi-chieu.md).
4. Khung đầu đủ sáng, có hành động trong 3 giây, trước 15 giây thấy vật chứng hoặc hiểu câu hỏi, trước 30 giây nghe câu hỏi trung tâm và thấy mâu thuẫn. Phân biệt kết quả báo trước với phát hiện cần được chứng minh trong 60 giây đầu. Tính cả im lặng.
5. **Từ Tập 05**, ngay sau giây 30 khi đã nêu câu hỏi hoặc vật chứng và trước lúc mở hồ sơ, đặt câu chuẩn trong chính lời thu Anh. Lần đầu xuất hiện ghi [The-Masked-Archivist-Official.png](https://drive.google.com/file/d/15iCDQkCCYcnLnvnFGpSltA8Z642xn6_b/view?usp=drivesdk) ở cue hình.
   
   > I'm the Masked Archivist. This channel opens real case files on Earth and science. Let's open this one.

6. Rà câu hỏi người xem đang giữ theo khối 60–90 giây. Quay về vật chứng trong tối đa 90 giây. Thay cảnh đơn thuần chưa tạo tiến triển. Nếu tiêu đề được trả lời sớm, cho thấy hệ quả đòi hỏi điều tra tiếp ngay tại đó, hoặc kết sớm. Giữ chỗ cho người chịu ảnh hưởng, tránh gán cảm xúc hoặc động cơ.
7. Kết hồ sơ bằng vật chứng đã đổi nghĩa, trả lời đúng mức và chỉ ra điều gì còn thiếu. **Sau câu kết**, dành khoảng lặng nếu cần, rồi đọc lời mời đăng ký bằng tiếng Anh. Có thể đổi câu mẫu cho hợp tập. Không thay bằng hình hoặc chuyển lên giữa tập.

   > If you want the next file opened, subscribe. The archive is far from empty.

## Chọn Hook khi tiêu đề đã tiết lộ kết cục

- Xác định điều người xem đã biết từ title và thumbnail. Trước giây 30, mở thêm một câu hỏi có thể kể tiếp từ nguồn thật. Thử đọc bỏ câu nhắc lại kết cục. Nếu hết tò mò, thay điểm mở.
- Thử hai hướng khi phù hợp. A dùng phản xạ sinh tồn rồi cho thấy trở ngại bất ngờ. D mở bằng phát hiện cụ thể từ chuyến trước, dẫn tới quyết định trở lại và biến cố. Chọn theo lời hứa của tập. Sau câu nhận diện, tiếp tục đúng cảnh hoặc câu hỏi đang bỏ ngỏ trước khi chuyển sang tiểu sử hay giải thích khoa học.
- Kiểm tra điều người nghe có thể suy ra từ hai câu đặt cạnh nhau. Với Ran, nói rõ tàu tự hành không chở người ngay trong Hook nếu mở bằng nỗi sợ mắc kẹt. Phân biệt bản đồ năm 2022 với chuyến mất tích năm 2024. Không biến khoảng cách khảo sát thành vị trí mất liên lạc hay ngầm gán nguyên nhân cho cảnh quan. Chỉ giữ chi tiết khoa học giúp hiểu một quyết định, trở ngại hoặc phát hiện.

## Title Promise & Retention

Trước khi viết Hook, ghi một dòng về lý do người đã biết kết cục vẫn muốn xem. Chọn nghịch lý có căn cứ hoặc một câu hỏi cụ thể. Với title Why, xác định nguồn giải thích được đến đâu. Nếu nguyên nhân chưa rõ, nói rõ điều đó và cho thấy vì sao dữ liệu hiện có chưa giải đáp được.

Trước khi khóa bản thu và đóng gói, đọc lại từ góc nhìn người vừa nhấp vào video. Dùng các mốc dưới đây linh hoạt cho tập 22–30 phút. Đây là mốc biên tập, không phải ngưỡng Analytics. Giữ các yêu cầu nhận diện và rà vật chứng 60–90 giây ở trên.

- 10 giây và 30 giây. Điều gì khiến người nghe dừng lại? Họ đã hiểu câu hỏi trung tâm và mối liên hệ với thumbnail chưa?
- Phút 2–3. Chỉ ra câu hoặc cảnh thực hiện một phần lời hứa tiêu đề. Việc nhắc lại kết cục chưa đủ. Nếu cần, hé lộ một diễn biến rồi quay về quá khứ với một câu hỏi cụ thể.
- Phút 5, 10, 15 và 20. Lần lượt kiểm tra điều còn tò mò, phát hiện đổi cách hiểu, diễn biến có tiến lên và lý do nghe đến cuối. Trong đoạn hồi tưởng dài, cứ khoảng 3–5 phút rà xem bí ẩn chính đã tiến thêm nhờ chi tiết nào. Tránh chèn câu hỏi cho đủ nhịp.
- Khi kết thúc. Chi tiết nào đã đổi nghĩa? Ví dụ “Ran was late” từng gợi chuyện vui rồi trở thành nỗi lo. Dùng chi tiết riêng của từng hồ sơ. Kiểm tra phần giải thích khoa học có giúp hiểu lựa chọn, rủi ro hoặc phát hiện. Khi thiếu thời lượng, khai thác thêm diễn biến có nguồn trước khi mở rộng tiểu sử hay kỹ thuật.

Gộp kết quả vào phiếu rà từng chương. Với chỗ chưa đạt, ghi câu neo, lý do và cách sửa, rồi kiểm lại trên bản đã chỉnh. Không tự cộng điểm hay dự báo CTR từ việc đạt các mốc này.

## Chấm và nghiệm thu

- Kiểm tra bản thật, dẫn câu, chương, mốc hoặc nguồn. Dùng đúng thứ tự chín điểm /10 — Chủ đề, Chiều sâu khoa học, Tính bí ẩn, Hook mở đầu, Storytelling, Plot twist, Khả năng giữ chân người xem, Phù hợp chủ đề kênh The Masked Archivist, Tổng thể. Mục 10 là tổng chín điểm chia chín, làm tròn một chữ số. Trên 7,0 trước bàn giao. Chấm lại cùng thang, cùng ngôn ngữ, giữ điểm phần không đổi. Chỉ so với điểm cũ cùng thang. Tách thiếu sót bắt buộc khỏi điểm nghệ thuật.
- Phiếu rà từng chương ghi câu hỏi, vật chứng và giới hạn, thay đổi, lý do đi tiếp hoặc dừng, nguy cơ và cách thử. Chọn ba chỗ dễ mất người xem nhất, nhất là ngay sau lời giải tiêu đề. Ghi dự báo riêng với số liệu thật. Không quy lượt xem cho kịch bản nếu chưa đối chiếu nguồn truy cập, hiển thị, CTR và retention.
- Khi dựng hoặc bàn giao, đọc [phiếu sản xuất](references/ban-giao.md). Dò hai câu nhận diện trong TXT thực tế và mốc xuất hiện. Có thể dùng [trình kiểm tra](scripts/check_episode.py) với Python 3, truyền đường dẫn TXT hoặc ZIP và --episode 15 (thay bằng đúng số). Thêm --scores theo sau bởi chín điểm khi chấm. Công cụ đọc tại chỗ. Xác minh thủ công ý nghĩa, thời điểm, nguồn và quyền trước khi kết luận.

## Kiểm tra hình ảnh bắt buộc

**TMA · tối đa 100 giây video AI mỗi tập.** Không có tỷ lệ tối thiểu và không cần dùng hết. Mỗi clip 3–5 giây. 20 × 5 giây chỉ là ví dụ. Chọn cảnh mà hành động thực sự thay đổi câu chuyện như cú va chạm, phản ứng, khoảnh khắc quyết định hoặc hình ảnh trở lại với ý nghĩa khác. Ghi lý do, câu neo và mốc vào ra. Xen kẽ từ mở đầu đến kết, tránh xếp dồn hoặc chia đều máy móc. Giữ nguyên lời thu, nhạc, phụ đề và độ dài nếu chỉ đổi hình.

Dùng ảnh AI chân thực cho phần còn lại cùng tư liệu, đồ họa và nhận diện. Không giới hạn tỷ lệ ảnh. Mỗi ảnh có mã P, prompt tiếng Anh, negative prompt, góc máy, ánh sáng, bối cảnh, nhân vật, khoảng trống cắt hình và phương án thay thế. Mô tả điểm đầu, cuối, hướng, tốc độ và chủ thể cần nhấn khi zoom, pan, đổi nét hoặc tách lớp trong phần mềm dựng. Đổi góc hay thêm chi tiết khi ảnh bị giữ quá lâu. Khung cuối giữ tĩnh tính riêng vào AI_STILL. Image-to-video và chuyển động do mô hình sinh tính vào AI_VIDEO.

Kiểm hai trần riêng biệt, đều 100 giây. Cộng chính xác thời lượng AI_VIDEO trên timeline và tổng giây tính phí kể cả làm tròn theo gói, biến thể, kéo dài và lượt lỗi. Trước mỗi lượt, cộng chi phí đã phát sinh với phần dự kiến còn lại. Nếu vượt, thay cảnh ít quan trọng bằng ảnh hoặc tư liệu trước khi tạo. Không tự tạo lại. Không dùng phê duyệt tỷ lệ để vượt trần. Khi thay hồ sơ đã duyệt, sao lưu riêng và so SHA-256 trước khi sửa, tăng phiên bản, giữ ZIP cũ.

Bàn giao thêm Budget.md (lý do và thứ tự ưu tiên), AI-Still-Prompts.md khi dùng ảnh gốc, Motion-Map.csv và Render-Log.csv. Mỗi cảnh một dòng Motion-Map.csv theo thứ tự shots với ID,Cue,Start,End,Seconds,Source,Type,Edit,On. Mốc mm:ss.mmm. Clip có ID V01, V02… riêng. Render-Log.csv gồm Clip,Cue,Planned seconds,Actual billed seconds incl errors,Status,Asset. Ghi một dòng mỗi clip, Planned seconds là giây tính phí dự kiến còn lại, ít nhất bằng độ dài clip chưa tạo. Cập nhật lũy kế giây đã tính phí, kể cả khi đổi sang ảnh. Đặt READY khi đã có tệp, FALLBACK khi bỏ clip (giữ dòng chi phí, bỏ video khỏi timeline), cả hai ghi 0 giây còn lại. PLANNED khi chưa xong. Hồ sơ không dùng video vẫn giữ tiêu đề sổ và các khoản đã mất. Rà thủ công hóa đơn, quyền và tính chân thực. Ví dụ cũ chỉ tham khảo nội dung.

Video phải có prompt tiếng Anh, negative prompt, hành động, bối cảnh, ánh sáng, máy, liên tục, nhãn và phương án dự phòng. Giữ GRAPHIC tối đa 20%, TEXT_BRAND tối đa 5%, ARCHIVE linh hoạt.

Đọc mục Nghiệm thu hình ảnh trong quy trình bàn giao. Dùng scripts/visual-gate.cjs build rồi check trên thư mục nháp, kiểm Visual-Plan.csv, AI-Video-Prompts.md, Character-Consistency.md, Visual-Audit.md và đối chiếu Visual-Input.json. Kiểm thủ công hình, quyền và bằng chứng duyệt ngoại lệ tỷ lệ. Đóng ZIP qua scripts/pack-visual.ps1 -Dir DIR -Zip ZIP -Reviewed sau khi rà. Kiểm lại bản giải nén trước khi đăng. FAIL hoặc thiếu kiểm tra thì chưa bàn giao. check_episode.py chỉ kiểm phần lời, không thay thế bước này.


## Khi nào trả lời câu hỏi của tiêu đề?

Với tiêu đề Why, ghi câu hỏi chính, câu trả lời hẹp nhất có căn cứ và mốc người nghe nhận được câu trả lời ấy. Nếu nguồn cho phép, cho biết ít nhất một phần lý do trong 10–15% đầu hoặc sớm hơn khi tự nhiên. Đây là mốc biên tập tham khảo. Không tính một vật gợi ý là lời giải. Nếu chưa biết nguyên nhân, nói rõ giới hạn và điều có thể kiểm chứng.

Sau mỗi câu trả lời lớn, đọc tiếp hai câu. Người nghe còn muốn biết điều gì, và câu chuyện có trả được điều đó bằng chi tiết mới, hệ quả hoặc chuyển biến cảm xúc không? Chuyển từ mục đích sang cái giá, trải nghiệm hoặc kết quả. Tránh hứa tìm ra thủ phạm, người ra quyết định hay động cơ khi hồ sơ không xác định được. Chỉ trì hoãn câu trả lời nếu có lý do kể chuyện cụ thể. Khi chuyển lời giải lên sớm, bỏ các đoạn giả vờ chưa biết, sửa câu nối và cho lần nhắc sau một chức năng mới. Ghi mốc kiểm tra sau lời giải, tách dự báo khỏi dữ liệu retention thật.

Trong phiếu TMA, ghi theo từng mốc: câu hỏi trên tiêu đề, câu trả lời sớm, nguồn và giới hạn, lý do nghe tiếp, đoạn giải đáp sau. Ví dụ Nautilus V2.6: muốn ghi hình → máy quay trên băng và trong tàu thấy hai điều khác nhau → có xác định được cuộn phim của lần thử ấy không? Phân biệt mục tiêu, kết quả và người đề xuất. Khi sửa lời, đồng bộ Anh–Việt, cue, phụ đề, nhạc, chương, ảnh, nhật ký clip, trang đọc và ZIP. Giữ ngân sách 100 giây.

## Nâng cấp kịch bản chuyên sâu • V1.5

Khi chấm, rà, nâng cấp hoặc nghiệm thu kịch bản dài, đọc [9 tiêu chí và phiếu nâng cấp](references/nang-cap-kich-ban.md). Chấm từng chương theo A–E, ghi nhịp cảm xúc, kiểm chiều sâu nhân vật, nhập vai, lựa chọn, nghịch lý vật chứng và ưu tiên cảnh AI. Trước khi sửa lập danh sách khóa. Sau khi sửa đối chiếu và so điểm với bản nguồn. Giữ riêng điểm chương và điểm toàn tập. Nếu chỉ chấm, không sửa bản gốc.
