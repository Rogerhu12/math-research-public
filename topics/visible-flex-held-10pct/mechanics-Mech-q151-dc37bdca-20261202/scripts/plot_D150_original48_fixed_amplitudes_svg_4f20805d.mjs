#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

function figure(csv,summary){
  const [header,...lines]=csv.trim().split(/\r?\n/), fields=header.split(',');
  const values=lines.map(line=>Object.fromEntries(line.split(',').map((v,i)=>[fields[i],v])));
  if(values.length!==summary.full_counts||values.length!==120+summary.terminal_controls_measured)throw Error('Control count');
  const width=1040,height=620, pieces=['<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 1040 620">',
    '<title>D150 free shell fixed-amplitude energy paths</title>',
    '<desc>Five measured paths for the 0.6 mm D150 shell. Lines join consecutive saved fields. An open marker at zero denotes a separate reference field.</desc>',
    '<rect width="100%" height="100%" fill="white"/>',
    '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#27313a}.grid{stroke:#dde3e6;stroke-width:.7}.axis{stroke:#67747d;stroke-width:.9}</style>'];
  const label=(x,y,t,size=12,anchor='start',weight=400)=>pieces.push('<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" font-size="'+size+'" font-weight="'+weight+'">'+t+'</text>');
  const styles=[['U_J','Total','#1d2b36',''],['Um_J','Membrane','#b54a14','2 4'],['Ub_J','Bending','#007c87','7 3']];
  label(33,32,'Fixed-amplitude energy of the D150 free shell',23,'start',650);
  label(33,55,'h = 0.6 mm   ·   L2 meridian space, M5, F15   ·   original control rings   ·   G5 / 128-angle source readout',13);
  const zero=[summary.separate_reference_zero_J,summary.separate_reference_zero_Um_J,summary.separate_reference_zero_Ub_J];
  for(const [panel,deg] of [0,30,45,60,90].entries()){
    const rows=values.filter(r=>Number(r.degree)===deg).sort((a,b)=>a.i-b.i);
    if(rows.length!==24+Number(summary.terminal_controls_measured===5))throw Error('Missing measured controls '+deg);
    const status=summary.by_angle[String(deg)].terminal_connected_to_reference_zero;
    const x0=54+(panel%3)*342,y0=112+Math.floor(panel/3)*267,w=277,h=169;
    const max=Math.max(...rows.map(r=>1000*Number(r.U_J)),1000*zero[0]);
    const decade=10**Math.floor(Math.log10(max/4));
    const step=[1,2,2.5,5,10].map(k=>k*decade).find(q=>q>=max/4);
    const ceil=Math.ceil(max/step)*step, x=r=>x0+w*Number(r),y=v=>y0+h-h*1000*Number(v)/ceil;
    label(x0,y0-17,deg+'°',16,'start',650);
    for(let n=0;n<=Math.round(ceil/step);n++){
      const z=n*step,Y=y(z/1000);pieces.push('<path class="grid" d="M'+x0+' '+Y+'h'+w+'"/>');
      label(x0-7,Y+4,String(z),10,'end');
    }
    pieces.push('<path class="axis" fill="none" d="M'+x0+' '+y0+'v'+h+'h'+w+'"/>');
    for(const f of [0,.25,.5,.75,1]){const X=x(f);pieces.push('<path class="axis" d="M'+X+' '+(y0+h)+'v4"/>');label(X,y0+h+17,String(f),10,'middle');}
    label(x0+w/2,y0+h+36,'Prescribed amplitude C/C₀',11,'middle');
    label(x0+1,y0-3,'mJ',9);
    for(const [i,[col,,color,dash]] of styles.entries()){
      let segments=[];
      for(const row of rows){
        if(!segments.length||row.previous_field_link!=='true')segments.push([]);
        segments.at(-1).push(row);
      }
      for(const seg of segments){
        const coords=seg.map(r=>[x(r.C_over_C0).toFixed(2),y(r[col]).toFixed(2)]);
        const path=coords.map(([X,Y],n)=>(n?'L':'M')+X+' '+Y).join(' ');
        pieces.push('<path d="'+path+'" fill="none" stroke="'+color+'" stroke-width="'+(i===0?2.2:1.65)+'" stroke-dasharray="'+dash+'"/>');
        for(const [X,Y] of coords)pieces.push('<circle cx="'+X+'" cy="'+Y+'" r="1.6" fill="'+color+'"/>');
      }
      if(status!==true)pieces.push('<circle cx="'+x(0)+'" cy="'+y(zero[i]).toFixed(2)+'" r="3.4" fill="white" stroke="'+color+'" stroke-width="1.3"/>');
    }
  }
  const L=738,T=378;for(const [i,[,name,color,dash]] of styles.entries()){
    const Y=T+27*i;pieces.push('<path d="M'+L+' '+Y+'h39" fill="none" stroke="'+color+'" stroke-width="2" stroke-dasharray="'+dash+'"/>');
    label(L+49,Y+4,name,13);
  }
  pieces.push('<circle cx="'+(L+8)+'" cy="'+(T+91)+'" r="4" fill="white" stroke="#52626b" stroke-width="1.4"/>');
  label(L+24,T+95,'C = 0 reference field',12);
  label(L,T+127,'Each path starts at C/C₀ = 1.',12);
  label(L,T+148,'A gap marks an unverified connection.',12);
  return pieces.join('\n')+'\n</svg>\n';
}

const [table,summaryFile,out]=process.argv.slice(2);
if(!table||!summaryFile||!out)throw Error('Usage: node plot.mjs CSV SUMMARY SVG');
const csv=readFileSync(table,'utf8'),summary=JSON.parse(readFileSync(summaryFile));
if(createHash('sha256').update(csv).digest('hex')!==summary.csv_sha256)throw Error('Changed curve table');
writeFileSync(out,figure(csv,summary));
