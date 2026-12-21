const fs=require('node:fs'),assert=require('node:assert/strict'),v=require('./visual-gate.cjs'),path=require('node:path')
const dir=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'visual-'))
function write(f,t){fs.writeFileSync(path.join(dir,f),t)}
write('Test-moc-dung.csv','Cue,Start,End,Seconds\nC01,"00:00:00,000","00:01:40,000",100\n')
write('Test-phu-de-vi.srt','1\n00:00:00,000 --> 00:01:40,000\nTest\n')
function sample(nums=[60,15,10,12,3]){
 let time=0
 return nums.map((n,i)=>({Cue:'C01',Type:['AI_VIDEO','AI_STILL','ARCHIVE','GRAPHIC','TEXT_BRAND'][i],StartMs:time,EndMs:time+=n*1000,Subject:'Boat',Action:'Drift',Camera:'Wide',Lighting:'Day',Continuity:'Blue hull',Environment:'Lake',Prompt:'Realistic wide shot of a blue boat drifting on a lake at noon.',Negative:'No wake',Fallback:'Draw lake',Disclosure:'Illustration',Status:'PLANNED',Rights:'Internal test'})).filter(s=>s.EndMs>s.StartMs)
}
function build(shots,approval){write('Visual-Input.json',JSON.stringify({shots,approval}));v(dir,'build')}
for(const numbers of [[49,15,21,12,3],[60,21,4,12,3],[60,5,11,21,3],[60,10,10,14,6],[0,0,0,100,0],[60,15,10,12,2]])assert.throws(()=>build(sample(numbers)))
for(const k of ['Type','Prompt','Negative','StartMs','Camera']){const a=sample();delete a[0][k];assert.throws(()=>build(a))}
build(sample([50,20,5,20,5]))
build(sample([49,15,21,12,3]),{approved:true,by:'test',reference:'fixture',reason:'test',types:['AI_VIDEO']})
build(sample());v(dir);write('Visual-Audit.md','stale');assert.throws(()=>v(dir),/Stale/)
build(sample());v(dir);console.log(dir)