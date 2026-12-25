"""Sinh Phieu-cham.md từ điểm biên tập ghi tay. Điểm là tự đánh giá trên văn bản, không phải dữ liệu người xem."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from build_draft import build
TC=['Chủ đề','Chiều sâu khoa học','Tính bí ẩn','Hook mở đầu','Storytelling','Plot twist','Khả năng giữ chân','Phù hợp kênh','Tổng thể']
# d: thư mục, a/b: chín điểm trước và sau, why: vì sao điểm đổi, ch: từng chương (ABCDE trước, sau, ghi chú), risk, lock
D=[
dict(d='20-torishima',a=[8.5,7.5,8,8.5,8,8,7.5,8.5,8],b=[8.5,7.5,8,8.5,8.5,8.5,8,8.5,8.5],
 why={'Storytelling':'Thêm lựa chọn phơi bao nhiêu chim, cảnh ba người cùng đứng đầu, và lúc phải quyết định có bước lên thuyền hay không.','Plot twist':'Mô hình con thuyền để lại cho người sau làm đoạn kết có thêm một lần đổi nghĩa.','Khả năng giữ chân':'Mỗi chương có một quyết định cụ thể. Chương 7 vẫn có nguy cơ lỏng sau khi họ về nhà.','Tổng thể':'Từ kể diễn biến sang kể những lựa chọn.'},
 fix=['Câu “hàng trăm chiếc cốc” không có nguồn, đổi thành từng hàng vỏ trứng và chi tiết mỗi ngày một vỏ nước.','“Những tháng duy nhất nuôi sống họ” quá tay vì họ có ăn chút hải sản, đã nói nhẹ lại.','Đồ họa đứng một mình được ghép thêm ảnh.'],
 ch=[('22211','22222','Hai câu trả lời khoa học đến sớm, rồi chuyển sang câu hỏi làm sao về nhà.'),('12221','12221','Chi tiết tháng đắm tàu trùng mùa hải âu là điểm lạ tốt nhất.'),('22212','22222','Câu hỏi phơi bao nhiêu con cho người xem một lựa chọn.'),('22222','22222','Cuộc gặp nhìn từ phía mười một người mới dạt vào.'),('22222','22222','Đóng tàu từ xác tàu. Thêm câu hỏi ở lại hay đi.'),('12221','22222','Mô hình con thuyền và ngày giỗ mười ba năm.'),('12221','12221','Manjirō dễ bị cảm giác là chuyện khác. Giữ ngắn.')],
 risk=['Chương 7 kể sang Manjirō và vụ phun trào 1902. Nếu bản thu thấy chậm, cắt vụ phun trào trước.','Nhiều con số người ở chương 4. Đồ họa cần đếm người theo từng lần dạt vào.','Người xem có thể tưởng hải lưu luôn đưa tàu tới đảo. Giữ chữ “every so often”.'],
 lock=['Người đàn ông khoác áo lông chim ở đầu và cuối.','“You’d use the only thing the sea ever brought you. Wrecks.”','Lễ giỗ năm thứ mười ba, đúng ngày anh về.']),
dict(d='21-lone-woman',a=[8,7,8,7.5,8,8.5,7,8,7.5],b=[8,7.5,8.5,8,8.5,8.5,7.5,8,8],
 why={'Chiều sâu khoa học':'Giải thích vì sao một ký ức truyền miệng cần được đối chiếu với nhiều lời kể.','Tính bí ẩn':'Hook giờ có một nghịch lý rõ. Không ai hiểu bà, vậy sao lại biết chuyện của bà?','Hook mở đầu':'Câu hỏi cuối hook gọn hơn và có thể tự nghiệm ra.','Storytelling':'Thêm cảnh dựng nhà bằng xương cá voi và đoạn đồ vật được làm cho hai người.','Khả năng giữ chân':'Có thêm một nấc điều tra ở giữa. Phần truyền thuyết vẫn khá dài.','Tổng thể':'Mạch từ lời đồn tới lời kể gốc rõ hơn.'},
 fix=['Bản dịch tên tàu Peor es Nada bị ngược nghĩa ở lời Anh, đã sửa thành “better than nothing”.','Thêm bước giải thích vì sao tin sổ ghi chép hơn tờ báo.','Đồ họa bốn từ được ghép với ảnh.'],
 ch=[('22212','22222','Lời kể sai lớn nhất bị bác ngay ở phút 2.'),('12221','12222','Thêm vì sao lời đoán thành lịch sử.'),('12221','12222','Bảy tuần cuối có người lắng nghe.'),('22211','22222','Chuỗi truyền miệng, thêm phép đối chiếu.'),('22222','22222','Hai người trên đảo. Đỉnh cảm xúc.'),('12221','12221','Phần khai quật dừng cần giọng tôn trọng, không tranh luận.')],
 risk=['Chương 2 kể lại truyền thuyết hơn hai phút. Nếu người nghe thử thấy đã biết, rút đoạn cú nhảy.','Một số khán giả lớn lên với cuốn tiểu thuyết có thể thấy bị phản bác. Giữ câu khen cuốn sách.','Nói về cộng đồng bản địa đang sống. Cần người trong cộng đồng đọc trước.'],
 lock=['“But if nobody understood her, how did anybody know her story?”','Hai hàng dấu chân ở cảnh cuối.','“She wasn’t abandoned by a ship. She turned one down.”']),
dict(d='22-star-dust',a=[8.5,8,8.5,8.5,7,8,7.5,9,7.5],b=[8.5,8.5,8.5,8.5,8,8,8,9,8.5],
 why={'Chiều sâu khoa học':'Thêm lý do đồng hồ tốc độ vẫn đúng mà vị trí lại sai, và phép tự gõ Morse đã được kiểm bằng bảng mã.','Storytelling':'Có tên và việc của những người trên máy bay. Bản đầu gần như chỉ có số liệu.','Khả năng giữ chân':'Giảm đồ họa từ 34% xuống dưới 20% và thêm câu hỏi vì sao cả đống kim loại lại không ai thấy.','Tổng thể':'Hai bí ẩn được nối rõ hơn.'},
 fix=['Đồ họa từ 34% xuống khoảng 14%.','Khoảng cách tám mươi cây số giờ nói rõ là tính tới đường băng.','Thêm phép gõ STENDEC. Chuỗi chấm gạch trùng khớp với SCTI và tín hiệu kết thúc.'],
 ch=[('22212','22222','Lỗi vị trí được trả lời ngay, còn lại hai câu hỏi.'),('12211','12221','Thêm người trong khoang.'),('22222','22222','Con số bị thiếu thay vì con số sai.'),('12121','12222','Bảy chữ cái với các gia đình.'),('22221','22222','Sông băng trả máy bay. Thêm câu hỏi bỏ sót bằng cách nào.'),('22212','22222','Người xem tự gõ được.')],
 risk=['Người đã biết vụ STENDEC có thể chờ lời giải từ đó suốt 9 phút. Nhắc lại từ đó ở chương 4 để giữ lời hứa.','Đoạn gõ Morse cần âm thanh thật chính xác, sai nhịp là hỏng cả phép thử.','Nguồn chính là bản tổng hợp. Cần báo cáo gốc trước khi khóa.'],
 lock=['“It was never four minutes from landing.”','Hình ảnh đi ngược chiều băng chuyền.','“Only the wind disagreed, and nobody knew to ask it.”']),
dict(d='23-nyos',a=[8.5,8.5,8.5,8.5,7.5,8,7.5,9,8],b=[8.5,8.5,8.5,8.5,8,8.5,8,9,8.5],
 why={'Storytelling':'Thêm hình ảnh người sống sót phải là người đi xem.','Plot twist':'Vết loét cũng là dấu vết giả, giống như mùi lưu huỳnh. Hai manh mối cùng quay lại chỉ về khí.','Khả năng giữ chân':'Cuộc họp năm 1987 biến việc tìm nguyên nhân thành câu hỏi sửa được hay phải bỏ chạy.','Tổng thể':'Trả nốt câu hỏi còn bao nhiêu hồ khác.'},
 fix=['Bỏ cảnh ngọn đèn tắt vì không có nguồn cho đêm đó.','Đồ họa từ 26% xuống khoảng 14%.','Bản đầu hỏi còn hồ nào khác rồi quên trả lời. Đã thêm Kivu.'],
 ch=[('22222','22222','Nguyên nhân có trước phút 2, rồi mở câu hỏi lớn hơn.'),('22222','22222','Lời kể của Nkwain.'),('22222','22222','Chuỗi manh mối giả.'),('22221','22222','Chai nước ngọt, dễ thử ở nhà.'),('12222','22222','Từ lời cảnh báo bị lỡ tới chiếc ống.')],
 risk=['Chủ đề nặng. Giữ hình trống người, không nhạc dồn ở đoạn Nkwain.','Chương 4 và 5 có nhiều giải thích. Chai nước ngọt phải làm thật trước máy quay hoặc bằng clip rõ.','Số liệu lượng khí và tầm lan chưa thống nhất giữa các nguồn.'],
 lock=['“It breathes out. One long breath it had been holding for years.”','“The bottom of the lake had come to the top.”','Đoạn Nkwain đi sang giường con gái, giữ khoảng lặng.']),
dict(d='24-cooper',a=[8,7,8,8,7,7.5,7,8,7.5],b=[8,8,8.5,8,8,8,7.5,8,8],
 why={'Chiều sâu khoa học':'Dùng tóm tắt bài gốc trên Scientific Reports, thêm phép thử thả tờ tiền xuống sông vào tháng Mười Một.','Tính bí ẩn':'Số tiền không xuống sông đêm đó mở ra câu hỏi nó đã ở đâu qua mùa đông.','Storytelling':'Bớt trình bày bằng chứng kiểu báo cáo, thêm các khoảnh khắc người xem phải chọn.','Plot twist':'Phát hiện tảo cát được giữ lại để người nghe cảm nhận trước khi tổng kết.','Khả năng giữ chân':'Đồ họa giảm mạnh. Kết vẫn mở nên có thể có người thấy hụt.','Tổng thể':'Lập luận chặt hơn và thành thật hơn.'},
 fix=['Bản đầu nói tảo nở mùa xuân. Bài gốc ghi loài nở mùa hè. Đã sửa thành mùa ấm.','Bản đầu kết luận tiền nằm khô trong nhiều tháng. Bằng chứng chỉ cho biết nó chưa xuống sông. Đã sửa.','Đồ họa từ 41% xuống khoảng 15%.'],
 ch=[('22212','22222','Ba thứ đặt trên bàn. Nói rõ không đi tìm danh tính.'),('12221','12222','Nhân chứng duy nhất là số tiền.'),('12121','12222','Ghi bằng bút chì.'),('22222','22222','Dây chun, thử được ở nhà.'),('22121','22222','Đang bẻ cong tấm bản đồ.'),('22222','22222','Tảo cát, phần mạnh nhất.'),('12221','12221','Kết mở, giữ được giới hạn.')],
 risk=['Nhiều người tìm Cooper để biết ông ta là ai. Câu từ chối ở đầu phải đọc tự tin.','Chương 3 về lớp cát dễ khô. Có thể rút nếu bản thu chậm.','Kết không có thủ phạm. Cảnh khu rừng cuối phải đủ sức nặng.'],
 lock=['“Money doesn’t float upstream.”','“We’re bending the map until the money fits.”','Phép thử dây chun.']),
dict(d='25-peigneur',a=[8.5,7.5,7.5,8.5,8,8.5,8,8.5,8],b=[8.5,8.5,7.5,8.5,8.5,8.5,8,8.5,8.5],
 why={'Chiều sâu khoa học':'Thêm cột muối chống trần và phép tính lượng muối tan theo lượng nước.','Storytelling':'Đoạn cuối quay về buổi tập dượt, nối lại với chiếc thang máy.','Tổng thể':'Cái hồ biến mất và những người thoát ra được kể thành một chuyện.'},
 fix=['Đồ họa từ 23% xuống khoảng 10%.','Thuyết nhầm bản đồ rất phổ biến trên mạng. Kịch bản nhắc tới và nói rõ chưa được xác nhận.','Thêm cảnh xà lan nhìn từ bờ.'],
 ch=[('22222','22222','Câu trả lời muối tan có trước phút 2.'),('22221','22222','Cột muối chống trần.'),('22222','22222','Một chiếc thang, năm mươi lăm người.'),('12222','22222','Vòng lặp nước và muối, kênh chảy ngược, xà lan nổi lên.'),('12221','12222','Bằng chứng tan mất. Buổi tập dượt.')],
 risk=['Sau khi 55 người lên hết ở khoảng phút 6, người xem có thể nghĩ là xong. Chuyển ngay sang ông Viator.','Chuyện đã được nhiều kênh làm. Khác biệt nằm ở chiếc thang và bằng chứng bị tan.','Nhiều kỳ quan liền nhau ở chương 4. Giữ khoảng nghỉ giữa từng cái.'],
 lock=['“The lake was eating its own drain.”','“Fifty-five people went to work under that lake. Fifty-five came up.”','Ống khói đánh dấu nơi từng là mặt đất.']),
dict(d='26-ba9',a=[8.5,8,8,9,8,8.5,8,9,8],b=[8.5,8.5,8,9,8.5,8.5,8.5,9,8.5],
 why={'Chiều sâu khoa học':'Thêm nguồn USGS và SKYbrary cho thủy tinh nóng chảy và radar.','Storytelling':'Thêm đêm phi hành đoàn chưa biết lỗi có phải do mình.','Khả năng giữ chân':'Chuyến bay ở Alaska năm 1989 cho phần giải thích một diễn biến mới, thay vì dừng ở bài học.','Tổng thể':'Phần sau khi hạ cánh không còn hụt.'},
 fix=['Đồ họa từ 32% xuống khoảng 12%.','Lý do radar không thấy tro giờ nêu cả hạt nhỏ, theo SKYbrary.','Câu về bản hướng dẫn viết cho một động cơ không có nguồn, đã bỏ.'],
 ch=[('22222','22222','Nguyên nhân có trước phút 2, căng thẳng nằm ở chỗ phi hành đoàn không biết.'),('12222','12222','Âm thanh tắt đi.'),('22222','22222','Mặt nạ của cơ phó hỏng buộc phải chọn.'),('22222','22222','Thêm câu hỏi lỡ lỗi do mình.'),('12222','22222','Rơi xuống lại là thứ cứu họ. Alaska.')],
 risk=['Phi hành đoàn nói rất hóm hỉnh. Đừng kể thành chuyện cười.','Chương 5 giải thích dài. Cảnh đường cháy trên chảo phải rõ.','Tập ngắn nhất loạt, khoảng 11 phút. Không kéo dài thêm nếu không có tình tiết mới.'],
 lock=['“So the thing that looked like the disaster, falling out of the sky, was what saved them.”','“A mountain, one grain at a time, hitting the glass.”','Khoảnh khắc nghe thấy tiếng gió.']),
dict(d='27-molasses',a=[8,8,7,8.5,8,8,7.5,8,8],b=[8,8.5,7,8.5,8.5,8,8,8,8],
 why={'Chiều sâu khoa học':'Thêm áp suất ở chân bồn và cách giải thích mật rỉ cư xử như lở đất.','Storytelling':'Thêm trạm cứu hỏa, và tên hai em nhỏ thay cho con số.','Khả năng giữ chân':'Ý “hôm qua cũng có sao đâu” giữ căng thẳng trước lúc vỡ. Phần tòa án vẫn chậm hơn.'},
 fix=['Bản đầu viết 119 gia đình. Nguồn ghi 119 cư dân. Đã sửa.','Đoàn tàu “vừa chạy qua” không có trong nguồn, thay bằng toa xe điện bị xô khỏi ray.','Bỏ năm kết luận của Ogden trong lời thu vì nguồn đang dùng không nêu.'],
 ch=[('22222','22222','Lớp sơn nâu và câu trả lời thép mỏng.'),('12222','22222','Chỉ đầy tám lần.'),('12222','22222','Trạm Engine 31.'),('22222','22222','Hai lọ mật rỉ, lở đất rồi keo.'),('22221','22221','Quả bom không có thật.'),('12222','12222','Vết rò là một lời nhắn.')],
 risk=['Câu chuyện đã quen với người Mỹ. Tiêu đề về lớp sơn phải đi trước, đừng mở bằng con sóng.','Tuyệt đối không giọng đùa. Hai mươi mốt người chết.','Chương 5 dễ chậm. Giữ dưới hai phút.'],
 lock=['Lớp sơn nâu ở đầu và cuối.','“It only remembers how to be slow once it stops.”','“A leak is a message.”']),
dict(d='28-lady-be-good',a=[8.5,6.5,8.5,9,8,8,8,8.5,8],b=[8.5,7,8.5,9,9,9,8.5,8.5,8.5],
 why={'Chiều sâu khoa học':'Thêm nhu cầu nước và quy tắc đi trong sa mạc. Vẫn là tập thiên về con người.','Storytelling':'Hai tấm bản đồ thành sợi chỉ xuyên suốt, từ lúc lạc tới phần kết.','Plot twist':'Máy bay còn nước, thức ăn và vô tuyến chạy được, chỉ cách chừng hai mươi cây số.','Khả năng giữ chân':'Mỗi phát hiện năm 1960 đổi nghĩa một chi tiết trước đó.','Tổng thể':'Tập có cảm xúc mạnh nhất loạt.'},
 fix=['Bỏ tuổi của Moore và độ cao nhảy dù vì chưa có nguồn.','Quãng đường cả nhóm sửa thành gần tám mươi dặm, theo tạp chí Air and Space Forces.','Chi tiết nước và vô tuyến đã có nguồn Smithsonian và Lưu trữ Quốc gia.'],
 ch=[('22222','22222','Không ai hạ cánh nó. Hai tấm bản đồ.'),('22222','22222','Cùng một hướng, trước mặt hay sau lưng.'),('22222','22222','Chiếc máy bay bỏ lại, nửa lít nước, nhật ký.'),('12222','22222','Từng người được tìm thấy.')],
 risk=['Chương 3 đều nặng. Nhịp thở của người dẫn quan trọng hơn nhạc.','Thời gian nhảy giữa 1943, 1959 và 1960. Chữ trên hình phải ghi rõ năm.','Không để “con tàu ma” lấn chuyện con người.'],
 lock=['Chiếc máy bay đáp xuống tốt hơn bất cứ ai tính được.','“Every one of those is easy to see from here, on the real map.”','Đôi giày hướng về nhà.']),
dict(d='29-kola',a=[9,8,8.5,8,7,8,7.5,9,8],b=[9,8.5,8.5,8,8,8.5,8,9,8.5],
 why={'Chiều sâu khoa học':'Thêm hố khoan ở Đức gặp đúng giới hạn nhiệt ấy, có nguồn GFZ.','Storytelling':'Có đời sống ở công trường và ví dụ gõ tường, bớt cảm giác danh sách phát hiện.','Plot twist':'Tin đồn được giải thích bằng cách nó được dựng lên, thay vì chỉ bị bác.','Khả năng giữ chân':'Đồ họa giảm mạnh, mỗi phát hiện có một hình ảnh đời thường.','Tổng thể':'Câu hỏi vì sao bịt lại được trả đủ hai lần, sớm và cuối.'},
 fix=['Bản đầu ghi Everest còn thừa một dặm rưỡi. Tính lại là hơn hai dặm.','Bản đầu ghi bảy năm đào. Từ 1970 tới 1984 là mười bốn năm. Đã sửa.','Đồ họa từ 45% xuống khoảng 13%.'],
 ch=[('22212','22222','Chiếc nắp và câu trả lời nhiệt.'),('12221','12222','Nghề đào một cái hố.'),('22222','22222','Gõ tường, bazan không có, sự sống cổ.'),('22221','22222','Ống gãy, kem đánh răng, hố ở Đức.'),('22222','22222','Lời bịa dựng trên một điều thật.'),('12222','12222','Chiếc nắp đổi nghĩa.')],
 risk=['Nhiều người bấm vào vì tiếng gào. Hook nhắc tới nó, chương 5 phải trả đủ.','Chương 3 có bốn phát hiện liền nhau. Giữ khoảng lặng trước đoạn hóa thạch.','Đề tài rất đông kênh làm. Thumbnail phải là chiếc nắp nhỏ, không phải miệng hố khổng lồ.'],
 lock=['“You could cover it with your hand spread out.”','“The map was right about where. It was wrong about what.”','“It isn’t holding anything in.”']),
]
# ---- V0.3: bản 20 phút. c: chín điểm mới; why3: lý do điểm đổi; ch3: (điểm V0.2 hoặc None nếu chương mới, điểm V0.3, ghi chú)
Z='22222'
N={
'20-torishima':dict(c=[8.5,8,8,8.5,9,9,8,8.5,8.5],why3={'Chiều sâu khoa học':'Thêm mật độ tàu men bờ và số phận loài hải âu, có nguồn Nippon.com và Cambridge.','Storytelling':'Có thêm sức nặng của mười chín năm, sáu tấc chỗ ngồi mỗi người và lời thẩm vấn khi về.','Plot twist':'Đoạn kết đảo vai. Lũ chim từng đưa người đi, giờ con người đưa chim đi.'},
 fix3=['Thêm chương Món nợ về cuộc săn hải âu và chương trình cứu loài.','Thêm lý do không tàu nào đi ngang, dù mỗi năm có khoảng bảy nghìn chuyến vào Edo.','Thêm bảy người được cứu năm 1868, vẫn trữ nước trong vỏ trứng.'],
 ch3=[('22222',Z,'Giữ nguyên.'),('12221','22221','Nỗi sợ Hắc Lưu có nguồn.'),(Z,Z,'Mười tám người không rời đảo.'),(Z,Z,'Anh biết tháng Tám trông thế nào.'),(Z,Z,'Không tàu nào tới, trừ khi đã hỏng.'),(Z,Z,'Ghềnh đen và buổi thẩm vấn.'),('12221','12222','Vỏ trứng vẫn dùng bảy mươi năm sau.'),(None,Z,'Chương mới, trả món nợ với lũ chim.')],
 risk3=['Chương Món nợ mở một chủ đề mới ở phút 16. Nếu nghe thử thấy mệt, rút còn hai cảnh, giữ câu “Now people were carrying the birds”.'],lock3=['“The only way a ship ever reached this island was by being broken.”']),
'21-lone-woman':dict(c=[8,8,8.5,8,9,8.5,8,8,8.5],why3={'Chiều sâu khoa học':'Dòng thời gian theo Cục Công viên Quốc gia và chuỗi báo 1847, bài 1880, tiểu thuyết 1960.','Storytelling':'Ba chuyến tìm kiếm và một tháng ở trại cho thấy bà bằng hành động.','Khả năng giữ chân':'Chiếc giỏ được xếp lại là một nấc hồi hộp thật ở phút 7.','Tổng thể':'Nửa đầu bớt phụ thuộc vào lời kể truyền thuyết.'},
 fix3=['Thêm chương Ba chuyến đi, với chiếc giỏ bị đổ ra rồi được xếp lại.','Thêm tháng ở trại. Bà là người chăm lo cho nhóm thợ săn.','Thêm phép thử kể chuyện bằng tay để hiểu vì sao có lời đồn về lũ chó.'],
 ch3=[(Z,Z,'Giữ nguyên.'),('12222','12222','Thêm số phận con tàu và bài báo.'),(None,Z,'Chương mới. Bà biết họ đang tìm.'),('12222',Z,'Con dao làm từ đai thùng, bầy chó, chiếc bình.'),(Z,Z,'Giữ nguyên.'),(Z,Z,'Vì sao có chuyện chó hoang.'),('12221','12222','Hơn bốn trăm năm mươi tài liệu.')],
 risk3=['Phần suy luận về ra hiệu là của kịch bản. Giữ câu “I can’t prove that’s how it happened”.'],lock3=['“She was watching them search for her.”']),
'22-star-dust':dict(c=[8.5,8.5,8.5,8.5,8.5,8.5,8,9,8.5],why3={'Storytelling':'Hành khách có đồ mang theo, người mẹ chờ con, đoàn lính đi năm ngày.','Plot twist':'Trong lúc mọi người đi tìm, máy bay đã trên đường trở lại với họ.'},
 fix3=['Dùng bản lời phim NOVA làm nguồn mới cho hành khách và cuộc tìm kiếm.','Thêm phép tính gió ngược bằng số tròn.','Bỏ qua cách đọc ETA LATE vì chuỗi Morse không khớp khi kiểm lại.'],
 ch3=[(Z,Z,'Giữ nguyên.'),('12221',Z,'Tro cốt người chồng và viên kim cương.'),(Z,Z,'Đồng hồ bảo đã tới, thật ra mới nửa đường.'),('12222',Z,'Người mẹ chờ tới cuối đời.'),(Z,Z,'Một trăm lính, một trăm con la, hai ngày.'),(Z,Z,'ADN, viên kim cương, tốc độ mặt đất.')],
 risk3=['Chương 5 dài hơn năm phút. Khoảnh khắc “somebody called out” phải có khoảng lặng.'],lock3=['“It was already on its way down to them.”']),
'23-nyos':dict(c=[8.5,8.5,8.5,8.5,9,8.5,8,9,8.5],why3={'Storytelling':'Hai người, Che và Suley, đi suốt từ đêm ấy tới đoạn kết.'},
 fix3=['Thêm lời kể của Ephriam Che và Halima Suley, theo Smithsonian.','Thêm cái chai bật nắp và bài báo bị từ chối năm 1986.','Thêm ngày bật ống năm 2001. V0.2 chỉ nói chiếc ống bằng một câu.'],
 ch3=[(Z,Z,'Giữ nguyên.'),(Z,Z,'Ông tưởng trời sắp mưa.'),(None,Z,'Chương mới. Không có ruồi.'),(Z,Z,'Giữ nguyên.'),(Z,Z,'Giữ nguyên.'),(Z,Z,'Cái hồ tự trả lời.'),(None,Z,'Chương mới. Nút bấm và cột nước.')],
 risk3=['Đoạn Suley rất nặng. Giữ ba giây im lặng, không nhạc.'],lock3=['“The only escape was up.”']),
'24-cooper':dict(c=[8,8,8.5,8,8.5,8.5,7.5,8,8],why3={'Storytelling':'Có ông Himmelsbach còn hai tuần là nghỉ hưu và gia đình ăn nốt bữa dã ngoại.','Plot twist':'Ba xấp tiền còn đúng thứ tự ngân hàng, và thiếu mười tờ.'},
 fix3=['Thêm manh mối số sê-ri còn nguyên thứ tự.','Thêm hai bên tranh luận để người xem tự chọn.','Thêm giới hạn của phép thử tảo cát.'],
 ch3=[(Z,Z,'Giữ nguyên.'),('12222',Z,'Chiếc dù giả, chiếc cà vạt, người bắt chước.'),('12222','12222','Túi bánh mì và cụ già câu cá.'),(Z,Z,'100, 100, 90.'),(Z,Z,'Hai tuần tới ngày nghỉ hưu.'),(Z,Z,'Thêm phần chữ nhỏ.'),('12221',Z,'Thiên nhiên đối chất với con người.')],
 risk3=['Tập này vẫn không có lời giải cuối. Hai mươi phút là dài với kết mở, đây là tập em lo giữ chân nhất.'],lock3=['“Rivers scatter things. People keep them together.”']),
'25-peigneur':dict(c=[8.5,8.5,7.5,8.5,9,8.5,8,8.5,8.5],why3={'Storytelling':'Randy La Salle lái ngược hướng thang máy, và 275 người mất việc sau khi thoát chết.'},
 fix3=['V0.2 nói thang chở tám người mà bốn chuyến đưa hết 55 người lên. Phép tính sai, đã bỏ con số.','Thêm đội cứu hộ ba năm liền vô địch quốc gia.','Thêm lý lẽ của cả ba bên trong vụ kiện.'],
 ch3=[(Z,Z,'Giữ nguyên.'),(Z,Z,'Vì sao cả hai công ty cùng ở đó.'),(Z,Z,'Người lái ngược hướng.'),(Z,Z,'Một cái hồ bằng mười một dặm hầm.'),(None,Z,'Tách từ chương trước. Thác nước và cơn ác mộng.'),('12222',Z,'Lỗ hổng không ai khoan.')],
 risk3=['Phần sau tai nạn dài hơn sáu phút. Câu hỏi trách nhiệm đặt hai tấm bản đồ lên nhau phải đến sớm.'],lock3=['“Driving away from the elevator.”']),
'26-ba9':dict(c=[8.5,8.5,8,9,9,9,8.5,9,8.5],why3={'Storytelling':'James Ferguson chụp ảnh vợ, rồi trở lại ở cuối tập.','Plot twist':'Động cơ hỏng đầu tiên lại ít hư nhất, và câu lạc bộ tàu lượn dẫn tới một đám cưới.'},
 fix3=['Thêm hai đồng hồ tốc độ lệch nhau và lý do.','Thêm quyết định không thả bánh xe, và đường băng thiếu tín hiệu dẫn đường.','Thêm kết với hành khách, theo RNZ.'],
 ch3=[(Z,Z,'Giữ nguyên.'),('12222',Z,'Thứ gì đang cọ vào máy bay?'),(Z,Z,'Quy tắc ba nghìn sáu trăm mét.'),(Z,Z,'Không biết là gì, nhưng biết nó ở đâu.'),(None,Z,'Tách từ chương trước. Hai người đọc số.'),(Z,Z,'Động cơ số bốn, lần phun thứ chín, đám cưới.')],
 risk3=['Đoạn năm 2010 ở Iceland là liên hệ hiện đại. Cắt trước tiên nếu bản thu dài.'],lock3=['“You don’t need the name of the thing. You need to know which way is out.”']),
'27-molasses':dict(c=[8,8.5,7.5,8.5,9,8,8,8,8.5],why3={'Tính bí ẩn':'Cuộc gọi dọa cho nổ có thật, khiến lời biện hộ của công ty không còn vô lý.','Storytelling':'Isaac Gonzales thành sợi dây xuyên suốt, từ mảnh gỉ tới công viên hôm nay.','Tổng thể':'Có một người biết trước, và không ai nghe.'},
 fix3=['Thêm Isaac Gonzales, người ngủ cạnh bồn và mang mảnh gỉ tới sếp.','Thêm gia đình Clougherty và người cha bên cửa sổ.','Thêm ví dụ đai bồn nước và chai tương cà.'],
 ch3=[(Z,Z,'Giữ nguyên.'),(Z,Z,'Gonzales chạy trong đêm.'),(Z,Z,'Ba khung cửa sổ.'),(Z,Z,'Bạn sẽ nổi, và đó không phải vấn đề.'),('22221',Z,'Một cuộc gọi so với ba năm rò.'),('12222',Z,'Công viên hôm nay, quay lại Gonzales.')],
 risk3=['Phần Gonzales gần như chỉ dựa vào một cuốn sách. Phải đọc sách trước khi khóa.'],lock3=['“They got one phone call about dynamite. They got three years of leaks.”']),
'28-lady-be-good':dict(c=[8.5,7.5,8.5,9,9.5,9,8.5,8.5,9],why3={'Chiều sâu khoa học':'Bảng giới hạn cơ thể đặt cạnh quãng đường thật.','Storytelling':'Hai chiếc ví, bàn tay đặt trên vai, và Woravka chỉ cho họ nơi cuộc đi bộ bắt đầu.','Tổng thể':'Tập mạnh nhất loạt.'},
 fix3=['Mức sức người sửa từ 30 về 25 dặm theo nguồn.','Thêm ốc đảo Kufra nằm ngay ngoài mép bản đồ lụa.','Thêm Shelley mang giấy tờ của Ripslinger.'],
 ch3=[(Z,Z,'Giữ nguyên.'),(Z,Z,'Mỗi mười phút là ba mươi dặm.'),(Z,Z,'Những ống pháo sáng gọi Woravka.'),(None,Z,'Chương mới. Kufra và vết bánh xe.'),(Z,Z,'Lỡ mất vì sáu mươi feet.'),(None,Z,'Chương mới. Hai chiếc ví.')],
 risk3=['Hai chương cuối đều buồn. Đoạn truyền hình năm 1960 là chỗ thở, đừng cắt.'],lock3=['“He was still planning on getting home.”']),
'29-kola':dict(c=[9,8.5,8.5,8,8.5,8.5,8,9,8.5],why3={'Storytelling':'Có mốc so sánh với Voyager, năm đứng chờ khách, và lần thử cuối năm 1994.'},
 fix3=['V0.2 ghi ống thép. Nguồn ghi ống nhôm. Đã sửa và giải thích vì sao.','Tách hai mốc, cuộc đua xuống đáy dừng năm 1992 và nhánh cuối năm 1994.','Thêm Kola-92, khi các nhà khoa học kiểm lại phép gõ tường bằng đá thật.'],
 ch3=[(Z,Z,'Giữ nguyên.'),('12222',Z,'Ống nhôm, và Voyager.'),(Z,Z,'Nước không sôi, khí hydro.'),(Z,Z,'Mũi khoan đợi khách.'),(Z,Z,'Vì sao tin đồn vẫn sống.'),('12222','12222','Lớp phủ chưa ai chạm tới.')],
 risk3=['Đồ họa cao nhất loạt, gần 16%. Nếu thêm sơ đồ khi dựng phải bớt chỗ khác.'],lock3=['“That one hole let them check their hearing for the whole planet.”']),
}
for e in D:
    x=N[e['d']];e.update(a=e['b'],b=x['c'],why=x['why3'],fix=x['fix3'],ch=x['ch3'],risk=x['risk3']+e['risk'][:2],lock=x['lock3']+e['lock'])
# ---- V0.4: bản 22 phút. Ngưỡng cần vượt 8,5.
N4={
'20-torishima':dict(c=[8.5,8,8,8.5,9.5,9,8,8.5,9],why={'Storytelling':'Chín bộ hài cốt được dành chỗ trên con thuyền vốn đã chật. Đếm trăng suốt mười hai năm.','Tổng thể':'Mỗi chương có một hình ảnh giữ lại được.'},
 fix=['Thêm chín người đã mất được đưa về, theo nguồn tiếng Nhật.','Thêm quãng biển chỉ vài ngày sau mười hai năm chờ.','Bớt các câu “Think about” lặp lại.'],
 ch=[Z,Z,Z,Z,Z,Z,'12222',Z],notes=['Giữ nguyên.','Giữ nguyên.','Đếm trăng lưỡi liềm.','Giữ nguyên.','Bão thành kho gỗ.','Mười bốn người sống, chín người được đưa về.','Vỏ trứng vẫn dùng bảy mươi năm sau.','Món nợ với lũ chim.'],new=[],
 risk=['Chi tiết chín bộ hài cốt dựa vào một chú thích tiếng Nhật. Phải tìm sử liệu trước khi thu.'],lock=['“And in that space they had also made room for nine who couldn’t sit up.”']),
'21-lone-woman':dict(c=[8,8.5,9,9,9,8.5,8.5,8,8.5],why={'Chiều sâu khoa học':'Nêu rõ ba nhà nghiên cứu, cách họ đối chiếu và vật còn lại.','Tính bí ẩn':'Chiếc giỏ tự được xếp lại trên một hòn đảo tưởng không có ai.','Hook mở đầu':'Mở bằng hành động có thật thay cho dấu chân.','Khả năng giữ chân':'Lời giải của cảnh mở nằm ở phút 7, kéo người xem qua phần truyền thuyết.'},
 fix=['Hook mới với chiếc giỏ bị đổ ra rồi được xếp lại.','V0.3 có câu “Why?” treo lơ lửng vì cảnh mới chen vào. Đã sửa.','Thêm hai chiếc kim xương, và những người Chumash không ai phỏng vấn.'],
 ch=[Z,'12222',Z,Z,Z,Z,Z,'12222'],notes=['Hook mới.','Đời sống trên đảo và con tàu.','Tách thành chương riêng.','Giải thích hook.','Không phóng viên nào hỏi những người kia.','Hai chiếc kim xương. Không nằm dưới cát.','Phép tính tuổi người con.','Giữ nguyên.'],new=[2],
 risk=['Chủ đề kén người xem hơn các tập tai nạn. Thumbnail phải là chiếc giỏ hoặc hai hàng dấu chân.'],lock=['“Every piece is back in the basket.”']),
'22-star-dust':dict(c=[8.5,9,8.5,8.5,8.5,9,8,9,9],why={'Chiều sâu khoa học':'Dùng báo cáo chính thức năm 1947. Dự báo gió chỉ khoảng một phần ba gió thật.','Plot twist':'Họ không bay mò. Họ có con số, và con số ấy sai.','Tổng thể':'Cơ trưởng bị trách năm 1947, được minh oan năm 2000, khép thành một vòng.'},
 fix=['Thêm báo cáo gốc của Anh ngày 22/12/1947.','Sửa chỗ kể hai lần chuyện đoàn quân đội leo lên.','Tách hai chương dài.'],
 ch=[Z]*8,notes=['Giữ nguyên.','Lần đầu chỉ huy qua Andes.','Dự báo 38, thật gần 100.','Báo cáo và một câu trách.','Hai ngày lương thực.','Tách thành chương riêng.','Giữ nguyên.','Tách thành chương riêng.'],new=[5,7],
 risk=['Con số một phần ba so hai phép đo khác nhau. Nhờ người am hiểu khí tượng kiểm trước khi thu.'],lock=['“If they planned for the wind they’d been given, they planned for about a third of it.”']),
'23-nyos':dict(c=[8.5,8.5,8.5,8.5,9,8.5,8,9,9],why={'Tổng thể':'Từ một đêm tới công việc của cả một thế hệ, kết bằng người canh mặt nước.'},
 fix=['Thêm những người sống sót vì tối đó không ở nhà.','Thêm cú điện thoại lúc một giờ sáng ở Nhật.','Tách chương cuối dài sáu phút.'],
 ch=[Z]*8,notes=['Giữ nguyên.','Giữ nguyên.','Sống nhờ một việc vặt.','Giữ nguyên.','Giữ nguyên.','Giữ nguyên.','Một đêm so với ba mươi năm.','Tách thành chương riêng.'],new=[7],
 risk=['Tập nặng. Hai phút đầu và chương Buổi sáng hôm sau không được dùng nhạc dồn.'],lock=['“Making it safe is the work of a whole generation.”']),
'24-cooper':dict(c=[8,9,9,8.5,8.5,9,8,8.5,8.5],why={'Chiều sâu khoa học':'Đọc bài khoa học gốc, gồm phép thử bể nước, phép thử chôn và giới hạn.','Tính bí ẩn':'Tờ tiền tự nói không phải đêm ấy, ngay trong hook.','Hook mở đầu':'Hook có nghịch lý thay vì chỉ có phát hiện.','Plot twist':'Tảo nằm sâu giữa xấp tiền. Tiền ở trong nước trước, rồi mới tới cát.','Khả năng giữ chân':'Các giả thuyết bị loại dần, kết có câu trả lời một phần.','Phù hợp kênh':'Trọng tâm chuyển hẳn sang bằng chứng khoa học.','Tổng thể':'Hết cảm giác hai mươi phút không đi tới đâu.'},
 fix=['V0.3 nói bằng chứng không phân biệt được các giả thuyết. Bài gốc loại trừ việc chôn tiền khô. Đã viết lại hai chương cuối.','V0.3 ghi vài tờ tiền được khảo sát. Đúng ra chỉ một tờ.','Thêm hạt titan trên cà vạt, kèm lần quét năm 2024 không xác nhận thêm.'],
 ch=[Z,Z,Z,'12222',Z,Z,Z,Z],notes=['Hook mới.','Chiếc cà vạt.','Tách thành chương riêng.','Lớp cát, ghi bằng bút chì.','Giữ nguyên.','Giữ nguyên.','Xấp tiền mở ra như cánh quạt.','Loại dần, còn hai.'],new=[2],
 risk=['Kết luận khoa học dựa trên một tờ tiền và một bài báo. Giữ đoạn chữ nhỏ, không được cắt.'],lock=['“It was in open water first. Then the sand.”']),
'25-peigneur':dict(c=[8.5,8.5,8,8.5,9,9,8.5,8.5,8.5],why={'Tính bí ẩn':'Người đứng cạnh ống khói được gài ngay phút 2.','Plot twist':'Mũi khoan có vẻ đã tìm trúng một căn phòng trống.','Khả năng giữ chân':'Có một câu hỏi về con người kéo qua mốc 55 người đã thoát.'},
 fix=['Gài người đứng cạnh ống khói từ phút 2, trả ở phút 11.','Dùng lời kể trực tiếp của Viator và Romero.','Khôi phục chi tiết buộc thuyền vào cây, nay có nguồn Fox 8.'],
 ch=[Z,Z,Z,Z,Z,Z,Z],notes=['Gài câu hỏi về ống khói.','Khung ảnh rung mỗi mười lăm giây.','Tưởng là đi họp.','Người trên ban công.','Giữ nguyên.','Căn phòng trống.','Tách thành chương riêng.'],new=[6],
 risk=['Nhân chứng trên ban công chỉ có từ một bình luận trên mạng. Lời đọc đã nói rõ là chưa kiểm chứng được. Không xác nhận thêm thì bỏ cả phần gài ở phút 2.'],lock=['“An empty room.”']),
'26-ba9':dict(c=[8.5,8.5,8.5,9,9,9,8.5,9,9],why={'Tính bí ẩn':'Câu hỏi thứ hai mở ở phút 16. Có ai biết mà không báo không?','Tổng thể':'Có thêm những người sống dưới chân núi, và lần thứ hai chỉ ba tuần sau.'},
 fix=['Thêm chuyến Singapore Airlines ba tuần sau, theo UPI năm 1982.','Thêm hơn sáu mươi nghìn người phải rời làng.','Chuyển lời Moody nhiều năm sau ra khỏi cảnh vừa hạ cánh.'],
 ch=[Z]*7,notes=['Giữ nguyên.','Giữ nguyên.','Rơi mà không thấy mình đang rơi.','Giữ nguyên.','Giữ nguyên.','Giữ nguyên.','Tách thành chương riêng.'],new=[6],
 risk=['Đoạn so tốc độ hạ độ cao cần một phi công đọc.'],lock=['“The word just hadn’t reached the controllers.”']),
'27-molasses':dict(c=[8,9,8,9,9,8.5,8.5,8,9],why={'Chiều sâu khoa học':'Dòng chảy trọng lực, độ đặc tăng ba lần, và phép thử một phần trăm.','Tính bí ẩn':'Câu hỏi chính đổi thành vì sao không ai nghe anh.','Hook mở đầu':'Người thợ ngủ cạnh bồn được đưa lên hook.','Plot twist':'Phép thử có trong hợp đồng, chỉ mất vài ngày.','Khả năng giữ chân':'Câu hỏi về Gonzales được giữ tới câu cuối.','Tổng thể':'Mở và kết trả lời cùng một câu hỏi.'},
 fix=['Hook và câu kết viết lại quanh Isaac Gonzales.','Dùng lời khai của Jell thay cho câu thuật chung.','Thêm Nicole Sharp lần theo vụ việc như thám tử.'],
 ch=[Z,Z,Z,Z,Z,Z,Z],notes=['Hook mới.','Một phần trăm của một phép thử.','Tách thành chương riêng.','Dòng chảy trọng lực.','Đặc lên gấp ba.','Cái giá của phép thử.','Vì sao không ai nghe?'],new=[2],
 risk=['Người Mỹ đã quen vụ này. Hook phải đọc nhanh tới câu người thợ ngủ cạnh bồn.'],lock=['“And it answered with a brush.”']),
'28-lady-be-good':dict(c=[8.5,8,8.5,9,9.5,9,8.5,8.5,9],why={'Chiều sâu khoa học':'Thêm hồ sơ Lưu trữ Quốc gia và cách tìm ra danh tính chiếc máy bay.'},
 fix=['V0.3 ghi “hôm sau” ngay sau ngày 12/4, sai trình tự. Đã sửa.','Thêm dòng nhật ký đầu tiên của Toner.','Thêm chi tiết căn cứ không có hồ sơ máy bay mất tích.'],
 ch=[Z]*6,notes=['Giữ nguyên.','Nhiều đội khác đã quay về.','Một dòng nhật ký.','Giữ nguyên.','Không có trong danh sách nào.','Ô cửa kính màu.'],new=[],
 risk=['Các nguồn ghi vị trí Shelley và Ripslinger khác nhau. Cần hồ sơ Operation Climax.'],lock=['“That’s a young man who thinks he’ll fill in the details later.”']),
'29-kola':dict(c=[9,9,8.5,8,8.5,8.5,8,9,8.5],why={'Chiều sâu khoa học':'Thêm việc giới khoa học không tin có nước, và kho mẫu đá còn lại.'},
 fix=['V0.3 chen đoạn hydro vào giữa đoạn hóa thạch. Đã đổi thứ tự.','Thêm vì sao mục tiêu là mười lăm nghìn mét.','Thêm so sánh với vực Mariana.'],
 ch=[Z]*6,notes=['Giữ nguyên.','Một con số tròn đẹp.','Không ai tin họ.','Giữ nguyên.','Giữ nguyên.','Đi bộ xuống mười hai cây số.'],new=[],
 risk=['Hook mạnh nhờ tin đồn hơn là nhờ hình. Thử thêm một hook mở bằng tiếng gào rồi so.'],lock=['“In a few minutes you’d have walked seven miles down.”']),
}
for e in D:
    x=N4[e['d']];old=[c[1] for c in e['ch']];ch=[];k=0
    for j,(q,n) in enumerate(zip(x['ch'],x['notes'])):
        if j in x['new']:ch.append((None,q,n))
        else:ch.append((old[k],q,n));k+=1
    assert k==len(old),(e['d'],k,len(old))
    e.update(a=e['b'],b=x['c'],why=x['why'],fix=x['fix'],ch=ch,risk=x['risk']+e['risk'][:2],lock=x['lock']+e['lock'])
clk=lambda ms:f'{ms//60000:02d}:{ms//1000%60:02d}'
v=lambda x:f'{x:g}'.replace('.',',')
tb=lambda s:round(sum(s)/9+1e-9,1)
def phieu(e,root):
    d=root/e['d'];S1,c1,h1,m=build(d,d/'nguon/v0.3.txt','V0.3',False);S2,c2,h2,m=build(d,d/'nguon/v0.4.txt','V0.4',False)
    assert len(h2)==len(e['ch']) and len(e['a'])==len(e['b'])==9
    g=lambda s:s['sec']['GRAPHIC']*1000/s['ms']*100
    o=[f"# Tập {m['ep']} • {m['short']} • Phiếu chấm V0.3 → V0.4","",
     "Tèo tự chấm trên văn bản, bản kéo dài lên khoảng 22 phút. Đây là nhận định biên tập. Chưa có bản thu, chưa có người nghe thử và chưa có số liệu retention, nên điểm không dự báo lượt xem.","",
     "## Mười mục","","| # | Tiêu chí | V0.3 | V0.4 | Lý do |","|---:|---|---:|---:|---|"]
    for i,(t,a,b) in enumerate(zip(TC,e['a'],e['b']),1):
        w=e['why'].get(t);assert (a!=b)==bool(w),(e['d'],t)
        o.append(f"| {i} | {t} | {v(a)} | {v(b)} | {w or 'Giữ nguyên.'} |")
    o+=[f"| 10 | **Trung bình chín mục** | **{v(tb(e['a']))}** | **{v(tb(e['b']))}** | Mục tiêu trên 8,5 |","",
     "## Số đo từ tệp","","| | V0.3 | V0.4 |","|---|---:|---:|",
     f"| Từ tiếng Anh | {S1['words']} | {S2['words']} |",f"| Thời lượng dự kiến | {clk(S1['ms'])} | {clk(S2['ms'])} |",
     f"| Đồ họa | {v(round(g(S1),1))}% | {v(round(g(S2),1))}% |",f"| Video AI | {v(S1['sec']['AI_VIDEO'])} giây | {v(S2['sec']['AI_VIDEO'])} giây |","",
     "## Từng chương","","A mục tiêu hoặc điều có thể mất. B dữ kiện đổi tình thế. C căn cứ và giới hạn. D cảm xúc và hình dung. E lý do nghe tiếp. Mỗi mục 0 tới 2, tổng 10.","",
     "| Chương | Mốc | V0.3 | V0.4 | A B C D E (V0.4) | Ghi chú |","|---|---:|---:|---:|---|---|"]
    for h,(a,b,n) in zip(h2,e['ch']):
        o.append(f"| {h['vi']} | {clk(h['cues'][0]['start'])} | {sum(map(int,a)) if a else 'mới'} | {sum(map(int,b))} | {' '.join(b)} | {n} |")
    o+=["","## Lời hứa của tiêu đề","",f"- Tiêu đề: {m['title']}",f"- Câu nhận diện kênh bắt đầu ở {clk(c2[2]['start'])}, sau giây 30.",f"- Câu trả lời đầu tiên bắt đầu ở {clk(c2[3]['start'])}. {m['early']}",f"- Câu trả lời đầy đủ nằm ở chương cuối, từ {clk(h2[-1]['cues'][0]['start'])}.","",
     "## Đã sửa trong lượt nâng cấp",""]+['- '+x for x in e['fix']]+["","## Ba chỗ dễ mất người xem",""]+[f'{i}. {x}' for i,x in enumerate(e['risk'],1)]+["","## Đoạn nên khóa",""]+['- '+x for x in e['lock']]+["","## Còn phải kiểm","","Xem `README.md` và `nguon-va-quyen.md`. Hầu hết nguồn đang là bài tổng hợp hoặc báo chí, chưa phải hồ sơ gốc.",""]
    (d/'Phieu-cham.md').write_text('\n'.join(o),encoding='utf-8')
    return dict(d=e['d'],ep=m['ep'],short=m['short'],title=m['title'],a=tb(e['a']),b=tb(e['b']),dur=clk(S2['ms']),words=S2['words'],g=g(S2),vid=S2['sec']['AI_VIDEO'],scores=e['b'],fix=e['fix'],desc=m['desc'],ans=m['answer'])
if __name__=='__main__':
    import json
    R=Path(__file__).resolve().parent.parent
    print(json.dumps([phieu(e,R) for e in D],ensure_ascii=False))
