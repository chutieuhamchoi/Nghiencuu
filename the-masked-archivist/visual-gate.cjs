// Node 18+. Build and verify a planned visual handoff against the locked cue CSV.
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto')
const limits={AI_VIDEO:[60,50,100],AI_STILL:[15,0,20],ARCHIVE:[10,0,100],GRAPHIC:[12,0,20],TEXT_BRAND:[3,0,5]}
function requireOK(ok,msg){if(!ok)throw Error(msg)}
function csv(data){
  const rows=[];let row=[],cell='',quoted=false
  for(let i=0;i<data.length;i++){
    const ch=data[i]
    if(ch==='"'){
      if(quoted&&data[i+1]==='"'){cell+='"';i++}
      else quoted=!quoted
    }else if(!quoted&&(ch===','||ch==='\n')){
      row.push(cell);cell=''
      if(ch==='\n'){rows.push(row);row=[]}
    }else cell+=ch
  }
  requireOK(!quoted,'CSV quotation')
  const keys=rows.shift()
  return rows.map(r=>{requireOK(r.length===keys.length,'CSV width');return Object.fromEntries(keys.map((k,i)=>[k,r[i]]))})
}
function ms(t){
  const m=/^(\d+):([0-5]\d):([0-5]\d)[,.](\d{3})$/.exec(t)
  requireOK(m,'Invalid time '+t)
  return ((+m[1]*60 + +m[2])*60 + +m[3])*1000 + +m[4]
}
function validate(dir,mode='check'){
  const file=f=>path.join(dir,f), read=f=>fs.readFileSync(file(f),'utf8').replace(/^\uFEFF/,'').replace(/\r\n/g,'\n')
  const names=fs.readdirSync(dir).filter(x=>x.endsWith('-moc-dung.csv'))
  requireOK(names.length===1,'Expected one *-moc-dung.csv')
  const data=read(names[0]).trim(), cues=csv(data+'\n')
  let total=0
  const ids=new Set()
  for(const c of cues){
    requireOK(c.Cue&&!ids.has(c.Cue)&&ms(c.Start)===total&&ms(c.End)>total&&Math.abs(Number(c.Seconds)*1000-(ms(c.End)-total))<0.001,'Cue timeline '+c.Cue)
    ids.add(c.Cue);total=ms(c.End)
  }
  requireOK(total>0,'Empty timeline')
  const srt=read(names[0].replace('-moc-dung.csv','-phu-de-vi.srt'))
  const last=[...srt.matchAll(/ --> (\d+:\d\d:\d\d,\d{3})/g)].at(-1)
  requireOK(last&&ms(last[1])<=total,'Check subtitle end against cue timeline')
  if(!fs.existsSync(file('Visual-Input.json')))throw Error('Missing Visual-Input.json • '+cues.length+' cues • '+cues.filter(c=>c.Type==='Motion graphic').length+' motion graphics • no approved shot breakdown')
  const input=read('Visual-Input.json'), {shots,approval}=JSON.parse(input)
  const totals=Object.fromEntries(Object.keys(limits).map(k=>[k,0]))
  const cols='Cue Type StartMs EndMs Subject Action Environment Camera Lighting Continuity Prompt Negative Fallback Disclosure Status Rights'.split(' ')
  const plan=[cols],prompts=['# AI video prompts'],characters=['# Continuity'],issues=[]
  let i=0,elapsed=0
  for(const c of cues){
    while(elapsed<ms(c.End)){
      const s=shots[i++],tag=c.Cue+' shot '+i
      requireOK(s&&s.Cue===c.Cue&&Object.hasOwn(limits,s.Type),tag+' missing or unknown type')
      requireOK(s.StartMs===elapsed&&Number.isSafeInteger(s.EndMs)&&s.EndMs>elapsed&&s.EndMs<=ms(c.End),tag+' gap/overlap')
      const fields=cols.slice(4).filter(k=>s.Type==='AI_VIDEO'||!['Prompt','Negative'].includes(k))
      for(const k of fields)requireOK(typeof s[k]==='string'&&s[k].trim()&&!/^(?:TBD|TODO|N\/A|-|null)$/i.test(s[k].trim()),tag+' missing '+k)
      requireOK(['PLANNED','READY','FALLBACK'].includes(s.Status),tag+' status')
      if(s.Type==='AI_VIDEO'){
        requireOK(/[a-z]{3}/i.test(s.Prompt)&&s.Prompt.trim().length>=30,tag+' prompt')
        prompts.push('## '+tag+' • '+elapsed+'–'+s.EndMs+' ms',s.Prompt,'Negative prompt • '+s.Negative)
      }
      characters.push('## '+tag,s.Subject+' • '+s.Environment+' • '+s.Lighting,s.Continuity)
      plan.push(cols.map(k=>s[k]??''))
      totals[s.Type]+=s.EndMs-elapsed;elapsed=s.EndMs
    }
  }
  requireOK(i===shots.length&&elapsed===total,'Extra shots or duration mismatch')
  requireOK(totals.GRAPHIC!==total,'All graphics')
  const audit=['# Visual audit • planned','Duration '+total/1000+' s • '+i+' shots','| Type | Shots | Seconds | % | Target % |','|---|---:|---:|---:|---:|']
  for(const [k,[goal,min,max]] of Object.entries(limits)){
    const n=totals[k],pct=n*100/total
    audit.push('| '+[k,shots.filter(s=>s.Type===k).length,n/1000,pct.toFixed(2),goal].join(' | ')+' |')
    if(n*100<min*total||n*100>max*total)issues.push(k)
  }
  if(issues.length){
    requireOK(approval&&approval.approved===true&&['by','reason','reference'].every(k=>typeof approval[k]==='string'&&approval[k].trim())&&issues.every(k=>Array.isArray(approval.types)&&approval.types.includes(k)),'Threshold violation '+issues.join(', '))
    audit.push('Exception • '+issues.join(', ')+' • '+approval.by+' • '+approval.reason+' • '+approval.reference)
  }
  for(const status of ['PLANNED','READY','FALLBACK'])audit.push(status+' • '+shots.filter(s=>s.Status===status).reduce((a,s)=>a+s.EndMs-s.StartMs,0)/1000+' s')
  audit.push('Input SHA256 • '+crypto.createHash('sha256').update(data+'\n'+input).digest('hex'),'Manual review required for realism, prompt quality, rights and exception evidence.')
  const outputs={'Visual-Plan.csv':'\ufeff'+plan.map(r=>r.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(',')).join('\n'),'AI-Video-Prompts.md':prompts.join('\n\n'),'Character-Consistency.md':characters.join('\n\n'),'Visual-Audit.md':audit.join('\n')}
  for(const [f,value] of Object.entries(outputs)){
    if(mode==='build')fs.writeFileSync(file(f),value+'\n')
    requireOK(read(f)===value.replace(/^\uFEFF/,'')+'\n','Stale '+f)
  }
  return audit.join('\n')
}
module.exports=validate
if(require.main===module)try{
  const [mode,dir]=process.argv.slice(2)
  requireOK(dir&&['build','check'].includes(mode),'Use build|check DIR')
  console.log(validate(dir,mode),'\nPASS • structure only')
}catch(e){console.error('FAIL • '+e.message);process.exitCode=1}
