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
clk=lambda ms:f'{ms//60000:02d}:{ms//1000%60:02d}'
v=lambda x:f'{x:g}'.replace('.',',')
tb=lambda s:round(sum(s)/9+1e-9,1)
def phieu(e,root):
    d=root/e['d'];S1,c1,h1,m=build(d,d/'nguon/v0.1.txt','V0.1',False);S2,c2,h2,m=build(d,d/'nguon/v0.2.txt','V0.2',False)
    assert len(h2)==len(e['ch']) and len(e['a'])==len(e['b'])==9
    g=lambda s:s['sec']['GRAPHIC']*1000/s['ms']*100
    o=[f"# Tập {m['ep']} • {m['short']} • Phiếu chấm V0.1 → V0.2","",
     "Tèo tự chấm trên văn bản, một lượt nâng cấp. Đây là nhận định biên tập. Chưa có bản thu, chưa có người nghe thử và chưa có số liệu retention, nên điểm không dự báo lượt xem.","",
     "## Mười mục","","| # | Tiêu chí | V0.1 | V0.2 | Lý do |","|---:|---|---:|---:|---|"]
    for i,(t,a,b) in enumerate(zip(TC,e['a'],e['b']),1):
        w=e['why'].get(t);assert (a!=b)==bool(w),(e['d'],t)
        o.append(f"| {i} | {t} | {v(a)} | {v(b)} | {w or 'Giữ nguyên.'} |")
    o+=[f"| 10 | **Trung bình chín mục** | **{v(tb(e['a']))}** | **{v(tb(e['b']))}** | Mức cần đạt trên 7,0 |","",
     "## Số đo từ tệp","","| | V0.1 | V0.2 |","|---|---:|---:|",
     f"| Từ tiếng Anh | {S1['words']} | {S2['words']} |",f"| Thời lượng dự kiến | {clk(S1['ms'])} | {clk(S2['ms'])} |",
     f"| Đồ họa | {v(round(g(S1),1))}% | {v(round(g(S2),1))}% |",f"| Video AI | {v(S1['sec']['AI_VIDEO'])} giây | {v(S2['sec']['AI_VIDEO'])} giây |","",
     "## Từng chương","","A mục tiêu hoặc điều có thể mất. B dữ kiện đổi tình thế. C căn cứ và giới hạn. D cảm xúc và hình dung. E lý do nghe tiếp. Mỗi mục 0 tới 2, tổng 10.","",
     "| Chương | Mốc | V0.1 | V0.2 | A B C D E (V0.2) | Ghi chú |","|---|---:|---:|---:|---|---|"]
    for h,(a,b,n) in zip(h2,e['ch']):
        o.append(f"| {h['vi']} | {clk(h['cues'][0]['start'])} | {sum(map(int,a))} | {sum(map(int,b))} | {' '.join(b)} | {n} |")
    o+=["","## Lời hứa của tiêu đề","",f"- Tiêu đề: {m['title']}",f"- Câu nhận diện kênh bắt đầu ở {clk(c2[2]['start'])}, sau giây 30.",f"- Câu trả lời đầu tiên bắt đầu ở {clk(c2[3]['start'])}. {m['early']}",f"- Câu trả lời đầy đủ nằm ở chương cuối, từ {clk(h2[-1]['cues'][0]['start'])}.","",
     "## Đã sửa trong lượt nâng cấp",""]+['- '+x for x in e['fix']]+["","## Ba chỗ dễ mất người xem",""]+[f'{i}. {x}' for i,x in enumerate(e['risk'],1)]+["","## Đoạn nên khóa",""]+['- '+x for x in e['lock']]+["","## Còn phải kiểm","","Xem `README.md` và `nguon-va-quyen.md`. Hầu hết nguồn đang là bài tổng hợp hoặc báo chí, chưa phải hồ sơ gốc.",""]
    (d/'Phieu-cham.md').write_text('\n'.join(o),encoding='utf-8')
    return dict(d=e['d'],ep=m['ep'],short=m['short'],title=m['title'],a=tb(e['a']),b=tb(e['b']),dur=clk(S2['ms']),words=S2['words'],g=g(S2),vid=S2['sec']['AI_VIDEO'],scores=e['b'],fix=e['fix'],desc=m['desc'],ans=m['answer'])
if __name__=='__main__':
    import json
    R=Path(__file__).resolve().parent.parent
    print(json.dumps([phieu(e,R) for e in D],ensure_ascii=False))
