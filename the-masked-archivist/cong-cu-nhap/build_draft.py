"""Sinh hồ sơ bàn giao nháp của TMA từ một tệp nguồn .txt.
Dùng: python3 build_draft.py <thư-mục-tập> <tệp-nguồn> <phiên-bản>
"""
import sys,re,csv,json,html,subprocess,zipfile,shutil
from pathlib import Path
INTRO="I'm the Masked Archivist. This channel opens real case files on Earth and science. Let's open this one."
INTRO_VI="Tôi là Người Lưu Trữ Đeo Mặt Nạ. Kênh này mở những hồ sơ có thật về Trái Đất và khoa học. Cùng mở hồ sơ này."
MUS={'MYS':('BGM-MYS-001 The Window','BGM-MYS-001_the-window.mp3'),'TEN':('BGM-TEN-001 The Descent','BGM-TEN-001_the-descent.mp3'),'INV':('BGM-INV-001 Evidence Board','BGM-INV-001_evidence-board.mp3'),'WON':('BGM-WON-001 Hadal Life','BGM-WON-001_hadal-life.mp3'),'RES':('BGM-RES-001 Return to the Window','BGM-RES-001_return-to-the-window.mp3'),'DRY':('Dry VO','')}
KIND={'I':'AI_STILL','M':'AI_VIDEO','G':'GRAPHIC','A':'ARCHIVE','B':'TEXT_BRAND'}
EDIT={'I':['Slow push 100 to 110%, center to detail. Cut to a detail crop halfway.','Slow pan left to right at 108%, settle on the subject. Cut to a detail crop halfway.','Layered parallax, foreground drifts slower than background. Cut to a wider crop halfway.'],'G':['Build one element at a time with the narration, then hold no longer than 8 s.'],'A':['Preserve aspect ratio and caption, then crop to the detail named in narration.'],'M':['Play once at normal speed. Cut on action to the next shot.'],'B':['Official asset only, gentle pull back, dissolve to the next shot.']}
CAMS=['Eye-level medium shot, 35 mm look','Low side angle, shallow foreground','High three-quarter angle, detail inset','Over-the-shoulder view toward the subject']
def parse(p):
    meta,chs,cue={}, [],None
    for raw in Path(p).read_text(encoding='utf-8').splitlines():
        s=raw.strip()
        if not s or s.startswith('//'):continue
        if s.startswith('$'):
            k,v=s[1:].split('=',1);meta.setdefault(k.strip(),[]).append(v.strip());continue
        if s.startswith('## '):
            a,b=s[3:].split(' | ');chs.append({'en':a.strip(),'vi':b.strip(),'cues':[]});cue=None;continue
        if s.startswith('@'):
            f=[x.strip() for x in s[1:].split('|')];cue={'src':f[0],'mus':f[1],'hold':float(f[2]) if len(f)>2 else 0,'E':'','V':'','T':'—','shots':[]};chs[-1]['cues'].append(cue);continue
        k,v=s[0],s[2:].strip()
        if k in 'EV':cue[k]=(cue[k]+' '+v).strip()
        elif k=='T':cue['T']=v
        elif k in KIND:cue['shots'].append((k,v))
        else:raise SystemExit('Dòng lạ: '+s)
    return {k:(v if len(v)>1 or k in('src','note') else v[0]) for k,v in meta.items()},chs
def tc(ms,sep='.'):
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}{sep}{ms%1000:03}"
def words(t):return len(re.findall(r"[A-Za-z0-9À-ÿ]+(?:[’'\-][A-Za-z0-9À-ÿ]+)*",t))
def split_vi(t,n=78):
    out=[]
    for sen in re.findall(r'[^.!?…]+(?:[.!?…]+["”]?|$)',t):
        sen=sen.strip()
        if not sen:continue
        while len(sen)>n:
            cut=max(sen.rfind(', ',20,n),sen.rfind('; ',20,n))
            if cut<20:cut=sen.rfind(' ',20,n)-0
            else:cut+=1
            out.append(sen[:cut].strip());sen=sen[cut:].strip()
        if out and len(out[-1])+len(sen)+1<=42 and out[-1][-1] in '.!?':out[-1]+=' '+sen
        else:out.append(sen)
    return out
def two(l):
    if len(l)<=42:return l
    m=len(l)//2;c=[i for i,ch in enumerate(l) if ch==' ']
    i=min(c,key=lambda x:abs(x-m));return l[:i]+'\n'+l[i+1:]
def wcsv(p,rows):
    with open(p,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,quoting=csv.QUOTE_ALL,lineterminator='\n').writerows(rows)
def build(d,src,ver,out=True):
    d=Path(d);m,chs=parse(src);ep=int(m['ep']);T=f'Tap{ep:02}'
    t=0;ci=0;cues=[];srt=[];tw=0;wpm=130
    for ch in chs:
        ch['start']=t
        for c in ch['cues']:
            ci+=1;c['id']=f'C{ci:02}';c['start']=t
            if c['E']=='INTRO':c['E'],c['V']=INTRO,INTRO_VI;c['shots']=[('B','The-Masked-Archivist-Official.png')];c['T']='The Masked Archivist'
            w=words(c['E']);tw+=w
            vo=max(w*60000/wpm,len(c['V'])*1000/17)
            vo=int(round(vo));c['end']=t+vo+int(c['hold']*1000)
            ps=split_vi(c['V']);tot=sum(map(len,ps));x=t
            for i,p in enumerate(ps):
                y=t+vo if i==len(ps)-1 else x+int(vo*len(p)/tot)
                srt.append((x,y,two(p)));x=y
            t=c['end'];cues.append(c);c['ch']=ch
    total=t
    # ---- hình
    shots=[];mm=[];rl=[];stills=['# AI still prompts'];n={'M':0,'I':0,'R':0};neg=m['negative']
    for c in cues:
        assert c['shots'],c['id']+' thiếu hình'
        ln=c['end']-c['start'];vids=[s for s in c['shots'] if s[0]=='M'];rest=[s for s in c['shots'] if s[0]!='M']
        vl=5000 if ln>=9000 else 4000
        if vids and not rest:rest=[('I',vids[0][1]+' Held aftermath, no action')]
        rl_ms=ln-vl*len(vids);assert rl_ms>=1500*len(rest),(c['id'],ln)
        x=c['start'];rem=rl_ms;gs=[r for r in rest if r[0]=='G'];oth=len(rest)-len(gs);gd=min(7000,rl_ms//len(rest)) if oth else rl_ms//max(1,len(gs));left=oth or len(gs);rem=rl_ms-(gd*len(gs) if oth else 0);on=' '.join(c['E'].split()[:8]);fb=next((v for k,v in c['shots'] if k in 'G'),None)
        for k,v in c['shots'] if rest is not None and any(s[0]!='M' for s in c['shots']) else vids+rest:
            if k=='M':dur=vl
            elif k=='G' and oth:dur=gd
            else:
                dur=rem//left if left>1 else rem;rem-=dur;left-=1
            j=len(shots);key='I' if k=='I' else 'M' if k=='M' else 'R';n[key]+=1
            sid={'M':'V','I':'P','R':'R'}[key]+f"{n[key]:02}"
            cam=CAMS[j%4];ed=EDIT[k][j%len(EDIT[k])]
            label={'M':'Reconstruction','I':'Reconstruction' if m.get('stilllabel','R')=='R' else 'Illustration','G':'Schematic • not to scale unless stated','A':'Archive • verify original and credit before use','B':'Channel identity'}[k]
            fall={'M':f'Labeled still of the same moment with a slow push • {v}','I':f'Labeled pencil storyboard of the same scene • {v}','G':f'Static labeled diagram showing the same relation • {v}','A':f'Labeled redraw from {c["src"]}, clearly not presented as the original • {v}','B':'Cut to black with room tone'}[k]
            pr=''
            if k in 'MI':pr=(f'{dur/1000:g} second realistic cinematic reenactment, one continuous action. ' if k=='M' else 'Realistic editorial still. ')+f"{v}. {m['env']}. {cam}. {m['light']}. {m['cont']} 16:9, keep 15 percent safe crop and lower third clear."
            else:pr='Use specified original or draw as described'
            shots.append(dict(Cue=c['id'],Type=KIND[k],StartMs=x,EndMs=x+dur,Subject=v,Action=(v if k=='M' else ed),Environment=m['env'],Camera=cam,Lighting=m['light'],Continuity=m['cont'],Prompt=pr,Negative=neg,Fallback=fall,Disclosure=label,Status='PLANNED',Rights={'A':'Pending item, licence and credit review','B':'Owner reference • import original','G':'Own graphic • data credit on screen'}.get(k,'Planned • check output and licence')))
            mm.append([sid,c['id'],tc(x)[3:] if x<3600000 else tc(x),tc(x+dur)[3:],f'{dur/1000:g}',c['src'],KIND[k],ed,on])
            if k=='M':rl.append([sid,c['id'],f'{dur/1000:g}','0','PLANNED',''])
            if k=='I':stills.append(f"## {sid} • {c['id']}\n{pr}\n\nNegative • {neg}\n\nEdit • {ed}\n\nFallback • {fall}")
            x+=dur
        assert x==c['end']
    sec={v:sum(s['EndMs']-s['StartMs'] for s in shots if s['Type']==v)/1000 for v in KIND.values()}
    st=dict(words=tw,ms=total,cues=len(cues),chs=len(chs),srt=len(srt),sec=sec,shots=len(shots),intro=next(c['start'] for c in cues if c['E']==INTRO))
    if not out:return st,cues,chs,m
    # ---- ghi tệp
    cps=max((len(x[2])*1000/(x[1]-x[0]) for x in srt));st['cps']=round(cps,1)
    (d/f'{T}-phu-de-vi.srt').write_text('\n\n'.join(f"{i}\n{tc(a,',')} --> {tc(b,',')}\n{l}" for i,(a,b,l) in enumerate(srt,1))+'\n',encoding='utf-8')
    (d/f'{T}-chapters.txt').write_text('\n'.join(f"{ch['start']//60000:02}:{ch['start']//1000%60:02} {ch['en']}" for ch in chs)+'\n',encoding='utf-8')
    for key,nm in (('E','loi-dan'),('V','loi-doc-VI')):
        L=[]
        for ch in chs:
            L.append(f"[{ch['start']//60000:02}:{ch['start']//1000%60:02} {ch['en' if key=='E' else 'vi']}]")
            for c in ch['cues']:
                L.append(c[key])
                if c['hold']>=1.5:L.append(f"[PAUSE {c['hold']:g}s]")
        (d/f'{T}-{nm}.txt').write_text('\n\n'.join(L)+'\n',encoding='utf-8')
    rows=[['Cue','Start','End','Seconds','On','Picture','Source','Text','Label','Exit on','Fallback','Audio','Rights','Hold']]
    for c in cues:
        ss=[s for s in shots if s['Cue']==c['id']];w=c['E'].split()
        rows.append([c['id'],tc(c['start']),tc(c['end']),f"{(c['end']-c['start'])/1000:g}",' '.join(w[:8]),' → '.join(f"[{s['Type']}] {s['Subject']}" for s in ss),c['src'],c['T'],' / '.join(dict.fromkeys(s['Disclosure'] for s in ss)),' '.join(w[-6:]),ss[0]['Fallback'],MUS[c['mus']][0],' / '.join(dict.fromkeys(s['Rights'] for s in ss)),f"{c['hold']:g}"])
    wcsv(d/f'{T}-moc-dung.csv',rows)
    (d/'Visual-Input.json').write_text(json.dumps({'shots':shots,'approval':None},ensure_ascii=False,indent=1),encoding='utf-8')
    wcsv(d/'Motion-Map.csv',[['ID','Cue','Start','End','Seconds','Source','Type','Edit','On']]+mm)
    wcsv(d/'Render-Log.csv',[['Clip','Cue','Planned seconds','Actual billed seconds incl errors','Status','Asset']]+rl)
    (d/'AI-Still-Prompts.md').write_text('\n\n'.join(stills)+'\n',encoding='utf-8')
    B=[f'# Ngân sách hình ảnh • Tập {ep}',f'Trần 100 giây video AI, tính cả trên phim lẫn giây tính phí. Bản nháp dùng **{sec["AI_VIDEO"]:g} giây** với {len(rl)} clip, còn {100-sec["AI_VIDEO"]:g} giây dự phòng cho lượt lỗi.','','| Ưu tiên | Clip | Cue | Giây | Hành động cần thấy | Dự phòng |','|---:|---|---|---:|---|---|']
    vs=[(r,s) for r,s in zip(mm,shots) if s['Type']=='AI_VIDEO']
    for i,(r,s) in enumerate(vs,1):B.append(f"| {i} | {r[0]} | {r[1]} | {r[4]} | {s['Subject']} | Ảnh tĩnh cùng khoảnh khắc, đẩy máy chậm |")
    B.append('\nThứ tự trên theo dòng thời gian. Nếu phải cắt, giữ clip mở đầu, clip ở bước ngoặt và clip cuối trước. Chưa sinh clip nào, chưa phát sinh chi phí.')
    (d/'Budget.md').write_text('\n'.join(B)+'\n',encoding='utf-8')
    M=['# Music • draft edit plan','Fade in 1 s, fade out 2 s inside the range, under speech. Fallback • Dry VO. Chưa nghe thử dưới lời.',''];i=0
    while i<len(cues):
        j=i
        while j+1<len(cues) and cues[j+1]['mus']==cues[i]['mus']:j+=1
        a,f=MUS[cues[i]['mus']];M.append(f"{tc(cues[i]['start'])} – {tc(cues[j]['end'])} • {a}"+(f" • On “{' '.join(cues[i]['E'].split()[:6])}” • Exit “{' '.join(cues[j]['E'].split()[-5:])}” • [MP3](https://chutieuhamchoi.github.io/Nghiencuu/nhac-nen/mp3/{f})" if f else ''));i=j+1
    (d/'Music.md').write_text('\n\n'.join(M)+'\n',encoding='utf-8')
    src_list='\n'.join('- '+s for s in m['src']);notes='\n'.join('- '+s for s in m['note'])
    dur=tc(total)[3:8];head=f"# The Masked Archivist • Tập {ep} • {m['short']} • {ver}\n\n**{m['title']}**\n\nThumbnail • {m['thumb']}\n"
    body=[head,f"\n{tw} từ EN • {dur} dự kiến ở 130 từ/phút, nới theo phụ đề Việt • {len(chs)} chương • {len(cues)} cue\n\nBẢN NHÁP. EN là lời thu, VI để đối chiếu. Chỉ đọc EN.\n"]
    for ch in chs:
        body.append(f"\n## {ch['start']//60000:02}:{ch['start']//1000%60:02} · {ch['en']} / {ch['vi']}\n")
        for c in ch['cues']:
            ss=[s for s in shots if s['Cue']==c['id']];pic='\n'.join(f"  - {s['Type']} • {s['Subject']} • *{s['Disclosure']}*" for s in ss)
            body.append(f"\n### {c['id']} · {tc(c['start'])} – {tc(c['end'])}\n\n- Nguồn: {c['src']} • Nhạc: {MUS[c['mus']][0]} • Chữ trên hình: {c['T']}"+(f" • Giữ {c['hold']:g} s sau lời, giữ nguyên khung cuối" if c['hold'] else '')+f"\n- Hình:\n{pic}\n\n**EN** {c['E']}\n\n**VI** {c['V']}\n")
    (d/'kich-ban.md').write_text(''.join(body)+f"\n## Nguồn\n\n{src_list}\n",encoding='utf-8')
    (d/'nguon-va-quyen.md').write_text(f"# Nguồn, giới hạn và quyền • Tập {ep}\n\n## Nguồn\n\n{src_list}\n\n## Điểm phải kiểm trước khi thu\n\n{notes}\n\n## Quyền hình ảnh\n\nChưa xin hoặc xác nhận quyền cho tư liệu nào. Mọi cue ARCHIVE có hình vẽ lại làm phương án thay thế, gắn nhãn rõ, không trình bày như bản gốc.\n",encoding='utf-8')
    pct='\n'.join(f"| {k} | {v:.1f} | {v*100000/total:.1f}% |" for k,v in sec.items())
    (d/'README.md').write_text(head+f"\n**BẢN NHÁP HỒ SƠ BÀN GIAO.** Chưa thu, chưa sinh hình, chưa kiểm quyền. Cần chủ kênh duyệt trước khi khóa lời.\n\n{tw} từ EN • {dur} dự kiến • {len(chs)} chương • {len(cues)} cue • {len(srt)} mục SRT • {len(shots)} cảnh\n\n**Câu hỏi trung tâm:** {m['question']}\n\n**Trả lời sớm:** {m['early']}\n\n**Trả lời cuối:** {m['answer']}\n\n**Mô tả video (nháp):** {m['desc']}\n\n## Tệp trong gói\n\n- `kich-ban.md` kịch bản song ngữ kèm cue • `{T}-loi-dan.txt` lời thu EN • `{T}-loi-doc-VI.txt` bản Việt để duyệt\n- `{T}-moc-dung.csv` • `{T}-chapters.txt` • `{T}-phu-de-vi.srt` mốc dự kiến, căn lại sau khi thu\n- `Visual-Input.json`, `Visual-Plan.csv`, `Motion-Map.csv`, `Budget.md`, `AI-Still-Prompts.md`, `AI-Video-Prompts.md`, `Render-Log.csv`, `Visual-Audit.md`, `Character-Consistency.md`\n- `Music.md` • `nguon-va-quyen.md` • `Phieu-cham.md` điểm trước và sau nâng cấp • `Review.html` đọc duyệt nhanh\n\n## Phân bổ hình\n\n| Loại | Giây | Tỷ lệ |\n|---|---:|---:|\n{pct}\n\n## Phải kiểm trước khi thu\n\n{notes}\n",encoding='utf-8')
    H=[f"<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Tập {ep} · {html.escape(m['short'])} · {ver}</title><style>:root{{color-scheme:light dark}}body{{font:17px/1.6 system-ui,sans-serif;max-width:1000px;margin:auto;padding:20px}}h2{{margin-top:2em;border-top:1px solid #8886;padding-top:1em}}.c{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:18px 0}}.m{{grid-column:1/-1;font-size:13px;opacity:.7}}@media(max-width:700px){{.c{{grid-template-columns:1fr;gap:6px}}}}</style><h1>{html.escape(m['title'])}</h1><p>Tập {ep} · {ver} · bản nháp · {dur} dự kiến · {tw} từ</p><p>Thumbnail: <b>{html.escape(m['thumb'])}</b></p>"]
    for ch in chs:
        H.append(f"<h2>{ch['start']//60000:02}:{ch['start']//1000%60:02} · {html.escape(ch['vi'])}</h2>")
        for c in ch['cues']:H.append(f"<div class=c><div class=m>{c['id']} · {tc(c['start'])[3:8]} · {html.escape(' → '.join(v for _,v in c['shots']))}</div><div>{html.escape(c['V'])}</div><div lang=en>{html.escape(c['E'])}</div></div>")
    (d/'Review.html').write_text(''.join(H)+'</html>',encoding='utf-8')
    return st,cues,chs,m
if __name__=='__main__':
    st,*_=build(sys.argv[1],sys.argv[2],sys.argv[3]);print(json.dumps(st,ensure_ascii=False))
