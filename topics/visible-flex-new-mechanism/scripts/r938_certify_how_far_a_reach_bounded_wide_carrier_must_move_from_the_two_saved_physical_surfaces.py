"""Check short chains in the saved physical worlds using exact hard Fourier endpoints and directed Euclidean balls."""
import argparse,hashlib,json,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
import r938_bound_registered_distances_of_any_thick_world_through_finitely_many_spatial_neighborhoods as cert

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='starting',states=[],new_shortest_path_networks=0,previous_spatial_programs_repeated=0,previous_path_searches_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def load(group,key):
        pin=cfg[group][key];p=a.input/group/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Input file identity changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def labeled(side,u):return dict(side=side,phase_index=int(u))
    def f64(vals):return np.array([float(v.mid()) for v in vals])
    save()
    try:
        cert.ctx.prec=120
        H=load('prior','physical');previous=load('paths','summary');parent=load('compact','summary')
        if previous['counts']['new_physical_LPs']!=2 or previous['retained_material_fields'][1]!=cfg['paths']['held'] or parent['whole_fields'][1]!=cfg['compact']['held']:raise ValueError('Wrong spatial inputs')
        G=o['endpoint_nodes'];ofs=o['index_offsets'];rate=Q(o['reach_floor']);r=cert.aq(rate);eps=cert.aq(Q(1,10**6))
        if not 2*Q(14299,10000)/10>=rate:raise ValueError('Invalid protected pole radius budget')
        cm=cert.Mouths(H['rim'],G)
        # The original physical controls contain the two full hard Fourier curves at the displaced upper pose.
        ang=2*np.pi*np.arange(G)/G
        c=H['rim'];ex=np.exp(1j*ang[:,None]*np.arange(c.shape[2]))
        ends=np.concatenate([(ex@v[0]).real for v in c]);normal=[]
        for co in c:
            T=(ex@co[1]).real;U=((ex*(1j*np.arange(co.shape[1])))@co[0]).real
            N=np.cross(U,T);normal.append(N/np.linalg.norm(N,axis=1)[:,None])
        N0,N1=normal;J=np.arange(G);lower=[];lower_info=[]
        for offset in ofs:
            ii=(J+offset)%G;D=ends[G+ii]-ends[:G];d=np.linalg.norm(D,axis=1);axis=D/d[:,None];fl=d.copy()
            for nn in (N0,N1[ii]):
                side=np.arcsin(np.clip(abs(np.sum(nn*axis,axis=1)),0,1));a0=np.minimum(d/2,float(rate)*side)
                fl+=a0-float(rate)*(np.sin(side)-np.sin(side-a0/float(rate)))
            ix=int(np.argmax(fl));lo=cm.lower(ix,offset,r)
            lower.append(lo);lower_info.append(dict(offset=offset,phase=ix,bound=cert.outward(lo,False)))
        doc.update(registered_grid=G,source=cfg['prior']['physical'],necessary_radius=str(rate),hard_bounds=lower_info,
            endpoint_model='The angular coordinates are exact rational multiples of 2 pi in the saved one-sided Fourier conventions. The protected poles have separation greater than 2.8598.')
        doc['same_label_endpoint_cones']=[dict(phase=j,read=cert.heading_budget(cm,j,lower[ofs.index(0)],eps)) for j in (0,G//4,G//2,3*G//4)]
        save()
        for name in ('compact','paths'):
            a0=load(name,'held');F=a0['six'][0];xx=a0['fraction']
            ids=np.unique([int(np.argmin(abs(xx-v))) for v in np.linspace(.025,.975,o['held_rings'])])
            nodes=[[int(i),int(j)] for i in ids for j in range(0,F.shape[1],o['angle_stride'])]
            world=np.vstack((ends,np.array([F[i,j] for i,j in nodes])))
            network=cert.Network(world,nodes,G,float(rate),o['max_edge'],o['phase_stride'])
            item=dict(input=cfg[name]['held'],vertices=len(world),undirected_edges=len(network.i),results=[])
            doc['states'].append(item);save()
            for margin in o['displacement_search']:
                cand=network.read(float(Q(margin)),ofs);doc['new_shortest_path_networks']+=1
                for j,k in enumerate(ofs):
                    if cand[j] is None:continue
                    s=cand[j];maps,upper=network.certify(s,cm,cert.aq(Q(margin)),r)
                    val=upper(cert.aq(Q(margin)))
                    if val is None:continue
                    L=lower[j];rat=(L**2-val**2)/(L**2+val**2)
                    record=dict(offset=k,lower_phase=lower_info[j]['phase'],upper_phase=s['phase'],tested_radius=margin,
                        lower=cert.outward(L,False),upper=cert.outward(val,True),minimum_metric_error=cert.outward(rat,False),
                        excludes_one_part_per_million=bool(L**2*(1-eps)>val**2*(1+eps)),chain_edges=len(maps)-1)
                    if record['excludes_one_part_per_million']:
                        lo=Q(margin);hi=rate
                        for _ in range(21):
                            mid=(lo+hi)/2;z=upper(cert.aq(mid))
                            if z is not None and L**2*(1-eps)>z**2*(1+eps):lo=mid
                            else:hi=mid
                        record['certified_displacement']=str(lo)
                        detail=dict(chain=maps,registered_bounds=record.copy())
                        fn=out/('wide-spatial-chain-'+name+'-'+str(k)+'-'+str(len(item['results']))+'.json')
                        buf=(json.dumps(detail)+'\n').encode();fn.write_bytes(buf)
                        record['witness']=dict(name=fn.name,bytes=len(buf),sha256=hashlib.sha256(buf).hexdigest())
                    item['results'].append(record)
                save()
        doc['status']='complete'
        doc['scope']='Each recorded interior point is the exact dyadic center from the identified Cartesian archive. Assuming the reach floor and the prescribed two hard rims, containment of a point within each specified closed spatial ball gives the upper distance by the short-chord theorem on the complete surface. The certified displacement means every admissible world misses at least one ball in this witness. No identification of material labels of the intermediate points is needed. Exact evaluation error of a different analytic or reconstructed physical surface requires an independent transfer. A shortest chain is used only for discovery and need not be a shortest geodesic.'
        save()
    except BaseException as e:doc.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()
