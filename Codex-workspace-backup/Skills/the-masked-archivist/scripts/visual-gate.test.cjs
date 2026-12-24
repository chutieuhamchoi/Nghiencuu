const fs=require('node:fs'),assert=require('node:assert/strict'),v=require('./visual-gate.cjs'),path=require('node:path')
const dir=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'visual-'))
function write(f,t){fs.writeFileSync(path.join(dir,f),t)}
write('Test-moc-dung.csv','Cue,Start,End,Seconds\nC01,"00:00:00,000","00:01:40,000",100\n')
write('Test-phu-de-vi.srt','1\n00:00:00,000 --> 00:01:40,000\nTest\n')

function run(n=20,d=5,bill='',extra=0){
 const total=n*d+extra
 let end=new Date(total*1000).toISOString().slice(11,23).replace('.',',')
 write('Test-moc-dung.csv','Cue,Start,End,Seconds\nC01,"00:00:00,000","'+end+'",'+total+'\n')
 write('Test-phu-de-vi.srt','1\n00:00:00,000 --> '+end+'\nTest\n')
 let shots=[],map=['ID,Cue,Start,End,Seconds,Source,Type,Edit,On'],log=['Clip,Cue,Planned seconds,Actual billed seconds incl errors,Status,Asset']
 const stamp=x=>new Date(x*1000).toISOString().slice(14,23)
 for(let i=0;i<n+(extra?1:0);i++){
   let still=i===n,sec=still?extra:d,id=(still?'P':'V')+i,Type=still?'AI_STILL':'AI_VIDEO'
   shots.push({Cue:'C01',Type,StartMs:i*d*1000,EndMs:(i*d+sec)*1000,Subject:'Boat',Action:'Drift',Camera:'Wide',Lighting:'Day',Continuity:'Blue hull',Environment:'Lake',Prompt:'Realistic wide shot of a blue boat drifting on a lake at noon.',Negative:'No wake',Fallback:'Draw lake',Disclosure:'Illustration',Status:'PLANNED',Rights:'Internal test'})
   map.push([id,'C01',stamp(i*d),stamp(i*d+sec),sec,'source',Type,'edit','line'].join(','))
   if(!still)log.push([id,'C01',d,i?'':bill,'PLANNED',''].join(','))
 }
 write('Visual-Input.json',JSON.stringify({shots,approval:{approved:true,by:'test',reference:'fixture',reason:'test',types:['AI_VIDEO']}}))
 for(const [name,lines] of [['Motion-Map.csv',map],['Render-Log.csv',log]])write(name,lines.join('\n')+'\n')
 write('Budget.md','test');write('AI-Still-Prompts.md','test')
 v(dir,'build');v(dir)
}
run();run(1,3,'',97);run(0,5,'',100);run(19,5,5)
assert.throws(()=>run(21),/AI_VIDEO exceeds/)
assert.throws(()=>run(20,5,'0.001'),/Billed plus/)
assert.throws(()=>run(1,6),/outside/)
assert.throws(()=>run(1,2),/outside/)
assert.throws(()=>run(1,4,'-1'),/Invalid seconds/)
run();write('Visual-Audit.md','stale');assert.throws(()=>v(dir),/Stale/)
run();write('Render-Log.csv','Clip,Cue,Planned seconds,Actual billed seconds incl errors,Status,Asset\n');assert.throws(()=>v(dir),/Missing render/)
run();write('Motion-Map.csv','ID\n');assert.throws(()=>v(dir),/Motion map/)
for(const key of ['Type','Prompt','Negative','StartMs','Camera']){
  run();const input=JSON.parse(fs.readFileSync(path.join(dir,'Visual-Input.json'),'utf8'))
  delete input.shots[0][key];write('Visual-Input.json',JSON.stringify(input));assert.throws(()=>v(dir,'build'))
}
console.log('PASS budget and mapping tests')
