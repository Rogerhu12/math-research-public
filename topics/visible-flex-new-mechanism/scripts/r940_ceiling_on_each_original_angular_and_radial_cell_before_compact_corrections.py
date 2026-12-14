"""Certify the unmodified affine cells by the pinned chord test.
Keep the successful ceilings and a list of whole cells to replace.
The integer 0 in the ceiling file denotes an unresolved cell.
"""
import sys,json,hashlib,shutil,importlib.util
from pathlib import Path

def main():
 reference,cfgfile,sector=sys.argv[1:]
 sector=int(sector);assert sector in range(4)
 spec=importlib.util.spec_from_file_location('certified_poses',reference)
 c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
 cfg=json.loads(Path(cfgfile).read_text())
 cfg.update(ppm=[90,94,96,98,100],refine=2,depth_max=6,stop_after=30000)
 assert cfg['quadrant']==240
 Path('check.json').write_text(json.dumps(cfg))
 shutil.copyfile('joined.npz',cfg['sources'][1]['input'])
 check=c.check;process=c.process;log=c.log
 cells=[]
 def certify(v,k,j,stats,record):
  ok,mode=check(v,k,j,stats,record)
  cells.append((j,k,cfg['ppm'][mode] if ok else 0))
  return ok,mode
 def sweep(section,left,right):
  # The four fork workers cover disjoint contiguous blocks of length 15.
  first=60*sector+15*section
  process(section,first,first+15)
  assert len(cells)==15*102
  Path('cells-%d.json'%section).write_text(json.dumps(cells))
 def shortlog(tag,**kw):
  if tag=='CHORD_CLOCK':
   kw.pop('examples',None);kw.pop('ranges',None)
  log(tag,**kw)
 c.check=certify;c.process=sweep;c.log=shortlog
 sys.argv=[reference,'check.json','result']
 c.main()
 data=sorted(row for j in range(4) for row in json.loads(Path('cells-%d.json'%j).read_text()))
 assert [(j,k) for j,k,_ in data]==[(j,k) for j in range(60*sector,60*(sector+1)) for k in range(102)]
 bad=[(j,k) for j,k,e in data if not e]
 output=json.dumps(data,separators=(',',':')).encode()
 Path('bounds-%d.json'%sector).write_bytes(output)
 log('CERTIFIED',sector=sector,count=len(data)-len(bad),pending=len(bad),
     sha256=hashlib.sha256(output).hexdigest())
 for j,k in bad[:25]:log('UNRESOLVED',angle=j,radial=k)
if __name__=='__main__':main()
