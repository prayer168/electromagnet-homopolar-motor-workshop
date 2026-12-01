import fs from 'node:fs';
import path from 'node:path';
const root=path.resolve('.');
const out=path.join(root,'dist');
fs.mkdirSync(out,{recursive:true});
for(const p of ['index.html','worksheet.html','slides.html','css','js','data','assets','downloads','docs','qa','project.config.json','LICENSE'])fs.cpSync(path.join(root,p),path.join(out,p),{recursive:true});
console.log('Static workshop build complete: dist');
