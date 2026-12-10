// Render the historical H150 K17 charts with the later L2 control overlaid.
const sharp=require('sharp')
const src=JSON.parse(require('node:fs').readFileSync(0,'utf8'))
const colors=['#136D92','#108368','#B58A05','#D2622A','#733862']
const title=['总能','拉伸能','弯曲能']
const angles=[0,30,45,60,90]
const W=1650,H=670
const limits={H010:[.8,.012,.8],H020:[6.4,.08,6.4],H040:[52,1.2,52],H060:[180,5,180]}
async function draw(key) {
 const data=src[key],s=[]
 const text=(x,y,t,size=19,color='#31495B',anchor='start',b=400)=>
  s.push('<text x="'+x+'" y="'+y+'" font-size="'+size+'" font-weight="'+b+'" fill="'+color+'" text-anchor="'+anchor+'">'+t+'</text>')
 const line=(x,y,u,v,c,w=1,d='none')=>
  s.push('<path d="M'+x+' '+y+' L'+u+' '+v+'" stroke="'+c+'" stroke-width="'+w+'" stroke-dasharray="'+d+'"/>')
 s.push('<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" font-family="Noto Sans CJK SC, sans-serif"><rect width="100%" height="100%" fill="white"/>')
 text(45,55,'H150    /    '+Number(key.slice(1))/100+' mm    从满瓣减至零幅',34,'#193F55','start',700)
 angles.forEach((deg,i)=>{
  const left=860+150*i
  line(left,44,left+56,44,colors[i],4)
  text(left+67,52,deg+'°',23,colors[i],'start',700)
 })
 line(48,85,1600,85,'#AFC3C9')
 for(let j=0;j<3;j++){
  const xl=92+j*535,top=165,bot=488,w=418,hi=limits[key][j]
  text(xl,133,title[j]+'  /  mJ',26,'#1D4C60','start',700)
  for(let n=0;n<=4;n++){
    const y=bot-(bot-top)*n/4,x=xl+w*n/4
    line(xl,y,xl+w,y,'#CBD9DE')
    line(x,top,x,bot,'#E2E9ED')
    text(xl-14,y+7,Number((hi*n/4).toFixed(4)),18,'#365468','end')
    text(x,bot+30,1-n/4,18,'#365468','middle')
  }
  text(xl+w/2,556,'瓣幅比   C / C₀',20,'#365468','middle')
  for (let leg of [0,2]) angles.forEach((deg,i)=>{
   let a=data[deg][leg],p=[]
   a.forEach((v,k)=>{
    if(v[j]*1000>hi||v[j]<0)throw Error('range')
    const x=xl+w*k/24,y=bot-(bot-top)*1000*v[j]/hi
    p.push((k?'L':'M')+x.toFixed(2)+' '+y.toFixed(2))
    if(leg==2 && k%4==0) s.push('<circle cx="'+x+'" cy="'+y+'" r="3.6" fill="'+colors[i]+'"/>')
   })
   s.push('<path d="'+p.join(' ')+'" stroke="'+colors[i]+'" stroke-width="'+(leg==2?3:2.2)+'" stroke-dasharray="'+(leg==2?'none':'7 5')+'" fill="none" stroke-linejoin="round"/>')
  })
 }
 line(48,585,1600,585,'#AFC3C9')
 line(48,626,115,626,'#344D5C',3)
 text(131,634,'L2 / F15',22)
 line(295,626,365,626,'#344D5C',2.2,'7 5')
 text(380,634,'K17 / M5',22)
 text(1600,634,'每角 25 点，按各自初幅归一。两组位移空间与积分设置均有差别。',21,'#365468','end')
 s.push('</svg>')
 const dest='figures/q151_amplitude_H150_h'+key.slice(1)+'_K17_4f20805d.png'
 const info=await sharp(Buffer.from(s.join(''))).png({palette:true,colours:72,dither:0,compressionLevel:9,effort:8}).toFile(dest)
 console.log(key,info.size)
}
async function main(){for(const key of Object.keys(limits))await draw(key)}
main().catch(e=>{console.error(e);process.exitCode=1})
