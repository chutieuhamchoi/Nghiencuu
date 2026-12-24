const fs=require('node:fs'),p=require('node:path'),crypto=require('node:crypto');
const base=__dirname,hash=file=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
if(!process.argv[2])throw Error('Chọn thư mục mới.');
const dest=p.resolve(process.argv[2]);
if(fs.existsSync(dest)||!p.relative(base,dest).startsWith('..')&&!p.isAbsolute(p.relative(base,dest)))throw Error('Chọn thư mục mới bên ngoài bản sao.');
const rows=fs.readFileSync(p.join(base,'SHA256SUMS.txt'),'utf8').trim().split(/\r?\n/).map(line=>{
 const [,sha,file]=/^([a-f0-9]{64})  (.+)$/.exec(line)||[];
 if(!file||file.includes('\\')||file.includes(':')||file.startsWith('/')||file.split('/').some(x=>!x||x==='.'||x==='..'))throw Error('Invalid manifest');
 const src=p.join(base,file),target=p.join(dest,file.replace(/^Skills\//,'.agents/skills/'));
 if(hash(src)!==sha)throw Error('Sai tệp '+file);
 return {src,target,sha};
});
fs.mkdirSync(dest);
for(const {src,target,sha} of rows){
 fs.mkdirSync(p.dirname(target),{recursive:true});
 fs.copyFileSync(src,target,fs.constants.COPYFILE_EXCL);
 if(hash(target)!==sha)throw Error(target);
}
console.log('Đã khôi phục',rows.length,'tệp vào',dest);
