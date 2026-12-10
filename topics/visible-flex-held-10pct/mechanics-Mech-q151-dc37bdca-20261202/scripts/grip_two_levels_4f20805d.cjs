// Draw measured 10° L1 envelopes and 5° L2 curves. Requires sharp and Noto Sans CJK SC.
const sharp=require('sharp')
const data=JSON.parse(require('node:fs').readFileSync(0,'utf8'))
const hs=['2','4','6','8'], kinds=['FF','FS','CF','CS']
const colors=['#1086AD','#103753','#EB8036','#8B2E21']
const titles=['轴向总驱动力矩  /  N·m','正侧腰指开力  /  N','瓣幅比  C / C₀','膜能  /  mJ','弯曲能  /  mJ','双面最大绝对主应变  /  %']
const bounds=[[[-.05,.05],[-.15,.15],[-.3,.3],[-.7,.7]],[[0,1.6],[0,5.4],[0,12],[0,28]],
  [[.9,1.4],[.7,1.4],[.2,1.4],[0,1.4]],[[0,2.5],[0,5],[0,11],[0,30]],
  [[0,8],[0,54],[0,180],[0,400]],[[0,.54],[0,.8],[0,1],[0,1.4]]]
const f=x=>+x.toFixed(3)
async function chart(id) {
 const c=[], W=1870,H=1490
 const rect=(x,y,w,h,fill)=>c.push('<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'"/>')
 function line(x,y,x2,y2,col,w,dash='none'){
   c.push('<path d="M'+x+' '+y+'L'+x2+' '+y2+'" stroke="'+col+'" stroke-width="'+w+'" stroke-dasharray="'+dash+'"/>')
 }
 function text(x,y,s,sz=20,weight=400,col='#314F5B',anchor='start'){
   c.push('<text x="'+x+'" y="'+y+'" font-size="'+sz+'" font-weight="'+weight+'" fill="'+col+'" text-anchor="'+anchor+'">'+s+'</text>')
 }
 c.push('<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" font-family="Noto Sans CJK SC, sans-serif">')
 rect(0,0,W,H,'#fff')
 text(45,65,id?'腕部稳轴时的壳能与表面应变':'腕部稳轴时的手力、力矩与瓣幅',43,700,'#102F43')
 text(1820,58,'q151    /    H150    /    PA12',26,700,'#24657B','end')
 text(46,111,'从自然 A 转到 360° 后卸回 0°。彩线为 L2 的 145 个控制，灰带为 L1 四种握法的取值范围。两级仍有超差。',24)
 kinds.forEach((k,i)=>{
   const x=46+382*i
   line(x,163,x+62,163,colors[i],i%2?3.4:5,i%2?'12 6':'none')
   text(x+78,171,['固定指距 · 下端自由','固定指距 · 两端同步','弹性指距 · 下端自由','弹性指距 · 两端同步'][i],22,500)
 })
 rect(1588,150,50,24,'#D1DFE3');text(1650,171,'L1 包络',22)
 line(46,201,1820,201,'#A0B3BB',1.5)
 for(let a=0;a<3;a++){
   const j=id*3+a,x=205+a*566,w=480,h=210
   text(x+w/2,253,titles[j],27,700,'#132E40','middle')
   hs.forEach((u,row)=>{
     const y=296+row*277,[lo,hi]=bounds[j][row],m=[1,1,1,1000,1000,100][j]
     const X=(i,n)=>f(x+w*i/n),Y=z=>f(y+h*(1-(z-lo)/(hi-lo)))
     if(!a){
       rect(28,y+69,76,72,'#EAF1F3')
       text(66,y+99,'0.'+u,26,700,'#173A52','middle')
       text(66,y+126,'mm',20,500,'#31586A','middle')
     }
     let band=[]
     for(let i=0;i<=72;i++) {
       const q=kinds.map(k=>data[u+k][0][i][j]*m)
       band.push([X(i,72),Y(Math.min(...q)),Y(Math.max(...q))])
     }
     const pts=band.map(p=>[p[0],p[1]]).concat(band.slice().reverse().map(p=>[p[0],p[2]]))
     c.push('<polygon points="'+pts.join(' ')+'" fill="#D1DFE3"/>')
     for(let n=0;n<=2;n++){
       const z=f(lo+n*(hi-lo)/2)
       line(x,Y(z),x+w,Y(z),'#9DB3BD',1.15)
       text(x-10,Y(z)+7,z,20,400,'#3A515D','end')
     }
     line(x+w/2,y,x+w/2,y+h,'#647985',1.6,'4 4')
     for(const l of [0,2,1,3]){
       const points=data[u+kinds[l]][1].map((r,i)=>{
         const v=m*r[j]
         if(!Number.isFinite(v)||v>hi+1e-8||v<lo-1e-8)throw Error('axis')
         return [X(i,144),Y(v)]
       })
       c.push('<polyline fill="none" stroke-linejoin="round" stroke="'+colors[l]+'" stroke-width="'+(l%2?2.15:3.9)+'" stroke-dasharray="'+(l%2?'9 6':'none')+'" points="'+points.join(' ')+'"/>')
     }
     ;[0,180,360,180,0].forEach((t,i)=>text(x+w*i/4,y+h+30,t+'°',19,i===2?700:400,'#3A515D','middle'))
   })
 }
 line(46,1404,1820,1404,'#A0B3BB',1.5)
 text(46,1456,'横轴按加载次序排列，竖虚线处换向。各行纵轴刻度不同，曲线重合的部分可查逐项数表。',22)
 text(1820,1456,'L1  10°    /    L2  5°',23,700,'#24657B','end')
 c.push('</svg>')
 const dest='figures/q151_contact_'+(id?'shell':'loads')+'_L1_4f20805d.png'
 const info=await sharp(Buffer.from(c.join(''))).png({palette:true,colours:96,dither:0,compressionLevel:9,effort:8}).toFile(dest)
 console.log(dest,info.size)
}
chart(0).then(()=>chart(1)).catch(e=>{console.error(e);process.exitCode=1})
