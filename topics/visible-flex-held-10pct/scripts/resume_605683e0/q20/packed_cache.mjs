// Preserve all ten native binary64 values of a geometry-cache entry at common dyadic abscissas.
const fieldNames=['r','drdx','logw','dlogwdx','chi','j0'];
const resultNames=['A','B','dA','dB'];
const grid=4096,blockSize=64,width=fieldNames.length+resultNames.length;
function index(x) {
  const z=x*grid;
  return Number.isInteger(z)&&z>=0&&z<=grid?z:-1;
}
export class PackedPointCache {
  constructor() { this.blocks=new Map();this.irregular=new Map();this.checked=false; }
  has(x) {
    const i=index(x);
    if(i<0)return this.irregular.has(x);
    return this.blocks.get(Math.floor(i/blockSize))?.present[i%blockSize]===1;
  }
  set(x,v) {
    const i=index(x);
    if(i<0){this.irregular.set(x,v);return;}
    if(!this.checked){
      if(Object.keys(v.g).sort().join()!==[...fieldNames].sort().join()||
         Object.keys(v).sort().join()!==['g',...resultNames].sort().join())
        throw Error('Original geometry cache contains unknown fields');
      this.checked=true;
    }
    const slot=Math.floor(i/blockSize),offset=i%blockSize;
    let block=this.blocks.get(slot);
    if(!block){
      block={present:new Uint8Array(blockSize),data:new Float64Array(blockSize*width)};
      this.blocks.set(slot,block);
    }
    let n=offset*width;
    for(const k of fieldNames)block.data[n++]=v.g[k];
    for(const k of resultNames)block.data[n++]=v[k];
    block.present[offset]=1;
  }
  get(x) {
    const i=index(x);
    if(i<0)return this.irregular.get(x);
    const a=this.blocks.get(Math.floor(i/blockSize)).data,j=(i%blockSize)*width;
    return {g:{r:a[j],drdx:a[j+1],logw:a[j+2],dlogwdx:a[j+3],chi:a[j+4],j0:a[j+5]},
      A:a[j+6],B:a[j+7],dA:a[j+8],dB:a[j+9]};
  }
}
