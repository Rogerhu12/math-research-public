"""Re-use the certified 100 ppm partition. Test every lower ceiling
failure and every newly changed cell, independently of the sampled
fit. First-vertex time weights are allowed. Same actual middle.
"""
from r940_verify_frozen_material_ceilings_after_each_accumulated_physical_update import first,summary,supports
import r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links as q
from r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links import (
 c,sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start)
def indices(plan):
 active={}
 total=zero
 for request in plan:
  times=request['time']
  a,b,d,e=times;assert (0<=a or a==-1 and b==0) and a<b<=d<e<=43
  for item in request['terms']:
   kind,nodes,col,axis,amp=item
   assert len(col)==5 and 0<col[0]<col[-1]<240
   assert all(x<y for x,y in zip(col,col[1:]))
   assert all(x<y for x,y in zip(nodes,nodes[1:]))
   assert 0<=nodes[0]<=nodes[-1]<102
   assert axis in [0,1,2]
   if kind=='odd':
    assert len(nodes)==1 and nodes[-1]>0 and axis==2
   elif kind=='flat':
    assert len(nodes)==2 and axis<2
   else:
    assert kind=='bump' and len(nodes)==5 and nodes[0]>0
   total+=abs(A(str(amp)))*A('1e-9')*(4 if kind=='odd' else 1)
   for j in range(col[0],col[-1]):
    for k in range(nodes[0] if kind=='bump' else 0,nodes[-1]):
     active.setdefault((j,k),[]).append((times,item))
 assert total<A('.000107')
 report('WINDOW',sum_bound=str(total),cells=len(active))
 return active


original_fields=q.fields
def fields(X,k):
 if k!=101:return original_fields(X,k)
 # The additional compact terms never affect the polar cell.
 # At the pole only the Gram test of the unaltered immersion is needed.
 J,G,B=original_fields(X,k)
 h=c.cfg['mesh'][-1]-c.cfg['mesh'][-2]
 J[6:9]=[c.down(v,h) for v in J[6:9]]
 return J,c.metric(J),B

def worker(j):
 raw=q.panel(j)
 stats=Counter();bad=[];out=[]
 for k in todo[j]:
  requests=active.get((j,k),[])
  assert k!=101 or not requests
  data,blocks=q.trajectory(raw,k,j,requests)
  ok,mode=c.check(data,k,j,stats,bad)
  for i,control in blocks:
   stats['links']+=1
   if not q.guard(control,stats):
    bad.append([j,k,'focal',i]);ok=False
  out.append([j,k,levels[mode] if ok else 0])
 return j,out,stats,bad
def main():
 global active,todo,levels
 sector=int(sys.argv[4]);assert 0<=sector<4
 paths=sys.argv[5:]
 assert paths[0]=='compact-pulses.json' and len(paths)>1
 A0=first()
 plan=[]
 for path in paths:
  raw=Path(path).read_bytes()
  report('SOURCE',file=path,sha=hashlib.sha256(raw).hexdigest())
  plan.extend(json.loads(raw,parse_float=str))
 active=indices(plan)
 assert set(active)==supports(paths)
 changed=supports(paths[1:])
 todo={}
 count=0
 # Regroup by residue modulo four to distribute difficult patches.
 for j in range(sector,240,4):
  cells=[k for k in range(102) if A0[j,k]>95 or (j,k) in changed]
  if cells:todo[j]=cells;count+=len(cells)
 report('TASK',sector=sector,cells=count,angles=len(todo),changed=len(changed))
 q.initialize(json.loads(Path(sys.argv[2]).read_text()))
 q.fields=fields
 q.FOCAL=q.FOCAL.replace('d>=11','d>=14').replace('t>=9','t>=12')
 q.prepare()
 levels=[95,96,97,98,100]
 c.cfg.update(refine=5,depth_max=11)
 c.bounds=[c.native_data([A(p)/1000000,zero]) for p in levels]
 bad=[];stats=Counter();out=[]
 with mp.get_context('fork').Pool(4) as pool:
  for j,rows,s,trouble in pool.imap_unordered(worker,sorted(todo,key=lambda p:-len(todo[p]))):
   for key in ('angular','radial','temporal','focal_angle','focal_radial','focal_time'):
    stats[key]=max(stats[key],s.pop(key,0))
   stats.update(s);out+=rows;bad+=trouble
   report('PART',j=j,done=len(out),failed=len(bad),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,e in out)==[(j,k) for j in sorted(todo) for k in todo[j]]
 assert len(out)==count
 for j,k,e in out:A0[j,k]=e
 result={p:e for p,e in A0.items() if p[0]%4==sector}
 assert len(result)==6120
 data=json.dumps(sorted((j,k,e) for (j,k),e in result.items()),separators=(',',':')).encode()
 Path('checked-%d.json'%sector).write_bytes(data)
 report('RESULT',sector=sector,summary=summary(result),counts=stats,
        top=sum(e>95 or not e for e in result.values()),bad=len(bad),elapsed=time.monotonic()-start)
 for row in bad[:20]:report('UNRESOLVED',record=row)
 for j,k,e in sorted(out,key=lambda r:-r[2])[:15]:
  if e>95:report('HIGH',j=j,k=k,ceiling=e)
if __name__=='__main__':main()
