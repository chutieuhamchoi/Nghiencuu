import json,sys,html,re
from pathlib import Path
R=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(R/'cong-cu-nhap'))
from cham_diem import D,phieu,TC
X=[phieu(e,R) for e in D];h=html.escape;v=lambda x:f'{x:.1f}'.replace('.',',')
CK={'20':'Đối chiếu sử liệu Tosa về số người và số vụ đắm.','21':'Có người trong cộng đồng Luiseño hoặc Chumash đọc trước khi thu.','22':'Đọc báo cáo Anh 1948 và Argentina 2000.','23':'Thống nhất lượng khí và tầm lan theo bài khoa học gốc.','24':'Đọc toàn văn bài năm 2020. Bản tóm tắt ghi tảo nở mùa hè, báo chí ghi mùa xuân.','25':'Tìm bản gốc báo cáo cơ quan mỏ liên bang năm 1981.','26':'Kiểm độ cao khởi động lại và chuyến bay ở Alaska.','27':'Đọc sách Dark Tide. Phần Isaac Gonzales gần như chỉ dựa vào sách này.','28':'Đọc bản chụp hai cuốn nhật ký và bản đồ lụa gốc.','29':'Đối chiếu sách của Kozlovsky về đá bazan và công trường.'}
rows=''.join(f"<tr><td class=n>{x['ep']}</td><td><b>{h(x['title'])}</b><br><span>{h(x['short'])}</span></td><td class=n>{x['dur']}</td><td class=n>{x['vid']:g} s</td><td class=n>{v(x['a'])}</td><td class=n><b>{v(x['b'])}</b></td><td class=l><a href='../{x['d']}/Review.html'>Đọc</a> <a href='../{x['d']}/Phieu-cham.md'>Phiếu chấm</a> <a href='../{x['d']}/{next((R/x['d']).glob('*.zip')).name}'>ZIP</a></td></tr>" for x in X)
grid=''.join(f"<tr><td class=n>{x['ep']}</td>"+''.join(f"<td class=n>{str(s).replace('.0','').replace('.',',')}</td>" for s in x['scores'])+'</tr>' for x in X)
det=''.join(f"<section><h3>Tập {x['ep']} · {h(x['short'])}</h3><p>{h(x['ans'])}</p><ul>{''.join('<li>'+h(f)+'</li>' for f in x['fix'])}</ul><p class=k><b>Cần kiểm trước khi thu.</b> {h(CK[str(x['ep'])])}</p></section>" for x in X)
(R/'review/TMA-Tong-hop-Tap20-29.html').write_text(f"""<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Mười kịch bản Tập 20–29 · V0.3</title>
<style>:root{{color-scheme:dark}}body{{background:#101416;color:#e6e9ea;font:16px/1.6 system-ui,sans-serif;max-width:1000px;margin:0 auto;padding:32px 20px 80px}}a{{color:#f0cf87}}h1{{font-size:30px;line-height:1.2;margin:18px 0 8px}}h2{{margin:44px 0 10px;font-size:22px}}h3{{margin:0 0 6px;font-size:18px}}.w{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:680px}}th,td{{text-align:left;padding:10px 8px;border-bottom:1px solid #2b3337;vertical-align:top}}th{{color:#a9b5bb;font-weight:500;font-size:14px}}.n{{font-variant-numeric:tabular-nums;white-space:nowrap}}td span{{color:#a9b5bb;font-size:14px}}.l a{{margin-right:10px;white-space:nowrap}}section{{padding:18px 0;border-bottom:1px solid #2b3337}}ul{{margin:6px 0;padding-left:20px}}.k{{color:#c9d2d6}}</style>
<a href="../">← The Masked Archivist</a><h1>Mười kịch bản Tập 20–29 · V0.3</h1>
<p>Mỗi tập dài khoảng 20 phút, video AI không quá 90 giây, chừa ít nhất 10 giây cho lượt lỗi. Phần thêm là tình tiết mới có nguồn. Đây là bản nháp chờ duyệt. Chưa thu lời, chưa tạo hình, chưa kiểm quyền tư liệu.</p>
<div class=w><table><tr><th>Tập<th>Tiêu đề<th>Dự kiến<th>Video AI<th>V0.2<th>V0.3<th>Mở</tr>{rows}</table></div>
<h2>Đọc điểm thế nào</h2><p>Tèo tự chấm trên văn bản nên điểm có thể rộng tay. Chưa có người nghe thử hay số liệu giữ chân, vì vậy điểm không dự báo lượt xem.</p>
<div class=w><table><tr><th>Tập{''.join('<th>'+t for t in TC)}</tr>{grid}</table></div>
<h2>Việc chung còn lại</h2><ul><li>Nguồn phần lớn là bài tổng hợp hoặc báo chí. Mỗi tập cần đối chiếu ít nhất một hồ sơ gốc trước khi khóa lời.</li><li>Mỗi ảnh giữ trung bình 16–19 giây, lâu nhất gần 28 giây. Người dựng cần cắt cận hoặc đổi khung giữa ảnh.</li><li>Mốc thời gian tính theo 130 từ mỗi phút. Phải căn lại sau khi thu.</li></ul>
<h2>Từng tập</h2>{det}</html>""",encoding='utf-8')

(R/'review/TMA-Tong-hop-Tap20-29-V0.2.html').write_text('<!doctype html><meta charset=utf-8><meta http-equiv=refresh content="0;url=TMA-Tong-hop-Tap20-29.html"><title>Đã chuyển</title><a href="TMA-Tong-hop-Tap20-29.html">Mở bản mới nhất</a>',encoding='utf-8')
