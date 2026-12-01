import {Resvg} from '@resvg/resvg-js';
import fs from 'node:fs';
const rows=JSON.parse(fs.readFileSync('data/slides.json','utf8'));
fs.mkdirSync('.build',{recursive:true});
for(const s of rows){const p=`assets/slides/${String(s.page).padStart(2,'0')}`;const svg=fs.readFileSync(p+'.svg','utf8');const r=new Resvg(svg,{font:{loadSystemFonts:false,fontFiles:['C:/Windows/Fonts/msjh.ttc','C:/Windows/Fonts/msjhbd.ttc','C:/Windows/Fonts/arial.ttf'],defaultFontFamily:'Microsoft JhengHei'}});fs.writeFileSync(p+'.png',r.render().asPng())}
console.log('Rendered '+rows.length+' PNG slides');
