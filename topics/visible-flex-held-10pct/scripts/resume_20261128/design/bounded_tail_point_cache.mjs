// Storage for the private, read-only entry.point(x) cache of the original
// closing_recalibrated_tail factory.  A miss still runs its original code.
// No profile, quadrature, linear equation, mode or tolerance is changed.
import fs from 'node:fs';

const CHUNK_ROWS=128;
const MAXIMUM_PACKED_BYTES=64*1024*1024;
const active=new Map();
const statistics={kind:'bounded_complete_tail_point_cache',
  capacity_per_entry:2048,chunk_rows:CHUNK_ROWS,
  maximum_packed_bytes:MAXIMUM_PACKED_BYTES,
  registered_entries:0,packed_bytes:0,peak_packed_bytes:0,
  has_calls:0,misses:0,get_calls:0,set_calls:0,
  fifo_evictions:0,whole_entry_evictions:0,
  complete_numeric_fields_retained:true,
  original_point_miss_arithmetic_unchanged:true};

function reserve(cache,bytes){
  if(bytes>MAXIMUM_PACKED_BYTES)throw Error('One exact point-cache block exceeds its storage budget');
  while(statistics.packed_bytes+bytes>MAXIMUM_PACKED_BYTES){
    let victim=null;
    for(const candidate of active.keys()){
      if(candidate!==cache){victim=candidate;break;}
    }
    if(victim===null)throw Error('The exact point-cache storage budget cannot retain one active entry');
    victim.clear();
    statistics.whole_entry_evictions++;
  }
  active.delete(cache);active.set(cache,true);
  statistics.packed_bytes+=bytes;
  statistics.peak_packed_bytes=Math.max(statistics.peak_packed_bytes,statistics.packed_bytes);
}

class CompletePointCache {
  constructor(capacity){
    if(!Number.isInteger(capacity)||capacity<1||capacity>2048)throw Error('Invalid point-cache capacity');
    this.capacity=capacity;this.index=new Map();this.keys=[];this.chunks=[];
    this.next=0;this.cursor=0;this.bytes=0;this.schema=null;this.width=0;
    statistics.registered_entries++;
  }
  has(key){
    statistics.has_calls++;
    const present=this.index.has(key);
    if(!present)statistics.misses++;
    return present;
  }
  validate(value){
    const outer=Object.keys(value);
    if(outer.length!==5||outer.join(',')!=='g,A,B,dA,dB')throw Error('Original complete point-cache outer schema changed');
    const keys=Object.keys(value.g);
    if(this.schema===null){this.schema=keys;this.width=keys.length+4;}
    if(keys.length!==this.schema.length||keys.some((key,i)=>key!==this.schema[i]))throw Error('Original complete point-cache geometry schema changed');
    for(const key of keys)if(typeof value.g[key]!=='number')throw Error('A complete geometry cache field is not numeric');
    for(const key of ['A','B','dA','dB'])if(typeof value[key]!=='number')throw Error('A complete point-cache field is not numeric');
  }
  get(key){
    statistics.get_calls++;
    if(!this.index.has(key))return undefined;
    const slot=this.index.get(key),block=this.chunks[Math.floor(slot/CHUNK_ROWS)],
      offset=(slot%CHUNK_ROWS)*this.width,g={};
    let i=0;for(const name of this.schema)g[name]=block[offset+i++];
    return {g,A:block[offset+i++],B:block[offset+i++],
      dA:block[offset+i++],dB:block[offset+i++]};
  }
  set(key,value){
    statistics.set_calls++;this.validate(value);
    let slot;
    if(this.index.has(key))slot=this.index.get(key);
    else if(this.index.size<this.capacity)slot=this.next++;
    else{
      slot=this.cursor;this.cursor=(this.cursor+1)%this.capacity;
      this.index.delete(this.keys[slot]);statistics.fifo_evictions++;
    }
    const chunk=Math.floor(slot/CHUNK_ROWS);
    if(!this.chunks[chunk]){
      const rows=Math.min(CHUNK_ROWS,this.capacity-chunk*CHUNK_ROWS),bytes=rows*this.width*8;
      reserve(this,bytes);this.chunks[chunk]=new Float64Array(rows*this.width);this.bytes+=bytes;
    }
    const block=this.chunks[chunk],offset=(slot%CHUNK_ROWS)*this.width;
    let i=0;for(const name of this.schema)block[offset+i++]=value.g[name];
    for(const name of ['A','B','dA','dB'])block[offset+i++]=value[name];
    this.keys[slot]=key;this.index.set(key,slot);
    return this;
  }
  clear(){
    statistics.packed_bytes-=this.bytes;active.delete(this);
    this.index.clear();this.keys=[];this.chunks=[];
    this.next=0;this.cursor=0;this.bytes=0;
  }
  get size(){return this.index.size;}
}

export function createBoundedPointCache({capacity=2048}={}){
  return new CompletePointCache(capacity);
}
export function pointCacheStatistics(){
  return {...statistics,retained_entries:active.size,
    retained_points:Array.from(active.keys()).reduce((sum,cache)=>sum+cache.size,0)};
}
if(process.env.VISIBLE_FLEX_POINT_CACHE_REPORT){
  const destination=process.env.VISIBLE_FLEX_POINT_CACHE_REPORT;
  process.once('exit',()=>{
    fs.writeFileSync(destination,JSON.stringify(pointCacheStatistics(),null,2)+'\n',{flag:'wx'});
  });
}
