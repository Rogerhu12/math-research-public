"""Compare the measured outgoing controls in two material displacement spaces."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

NAME='H060_measured_early_phase_spaces_4f20805d'
KEYS={'C_mm':'C_mm', 'total_J':'total_J', 'membrane_J':'membrane_J', 'bending_J':'bending_J',
      'torque_Nm':'torque_Nm','membrane_peak_abs':'quadrature_mid_abs',
      'exterior_peak_abs':'quadrature_exterior_abs','interior_peak_abs':'quadrature_interior_abs',
      'maximum_surface_abs':'maximum_surface_abs'}

def read_sources(base,plan):
    registered={}
    for item in plan['sources']:
        data=(base/item['path']).read_bytes()
        if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
            raise ValueError('Changed physical source '+item['path'])
        registered[item['path']]=data
    old=plan['legacy_case']; route=json.loads(registered[old+'path_segment_summary.json'])
    at=route['routes']['phase-forward-from-actual-natural-A']
    if at['initial']!='natural0' or not at['complete']:
        raise ValueError('Incomplete outgoing legacy segment')
    table={int(r['degree']):r for r in csv.DictReader(io.StringIO(registered[plan['legacy_complete']].decode())) if r['direction']=='outgoing'}
    original=[]
    for i,degree in enumerate((0,5,10,15)):
        r=table[degree]
        row={key:float(r[source]) for key,source in KEYS.items()}
        row.update(degree=degree,x_sha256=r['x_sha256'])
        if not i and row['x_sha256']!=hashlib.sha256(bytes(2985*8)).hexdigest(): raise ValueError('Different original natural A')
        if i:
            info=route['points'][at['points'][i-1]]
            data=registered[old+info['result']]
            point=json.loads(data)
            if not (hashlib.sha256(data).hexdigest()==info['sha256'] and point['L2_source_qualified']
                and point['target_mm'] is None and point['h_mm']==.6 and point['degree']==degree
                and point['field']['x_sha256']==row['x_sha256']==info['state']['x_sha256']
                and point['actual_previous_parent']['x_sha256']==original[-1]['x_sha256']):
                raise ValueError('Changed legacy control or incoming displacement')
            for key,source in KEYS.items():
                observed=point['G5'].get(source)
                if source=='maximum_surface_abs': observed=max(point['G5']['quadrature_exterior_abs'],point['G5']['quadrature_interior_abs'])
                if row[key]!=observed:raise ValueError('Different original G5 reading '+source)
        original.append(row)
    source=json.loads(registered[plan['canonical_received']])
    def history(step):
        h=next(h for h in source['histories'] if h['producer']['phase_step_degrees']==step)
        rows=h['accepted_rows']
        if [r['degree'] for r in rows]!=[step*i for i in range(4)] or h['full_cycle_complete']:
            raise ValueError('Unexpected measured prefix')
        for edge in h['exact_parent_edges']:
            i=edge['index']
            prior=rows[i-1].get('field',{}).get('x_sha256', hashlib.sha256(bytes(3009*8)).hexdigest())
            if edge['actual_parent']['field']['x_sha256']!=prior:
                raise ValueError('Changed actual preceding phase field')
        return [{**{key:r[key] for key in KEYS},'degree':r['degree'],'x_sha256':r.get('field',{}).get('x_sha256',hashlib.sha256(bytes(3009*8)).hexdigest())} for r in rows]
    return original,history(5),history(2.5)

def draw(series,target):
    fig,axes=plt.subplots(2,3,figsize=(10.8,6.4))
    fig.subplots_adjust(left=.083,right=.985,top=.79,bottom=.13,hspace=.52,wspace=.31)
    metrics=[('C_mm','Lobe amplitude (mm)',1),('torque_Nm','Drive torque (N m)',1),('maximum_surface_abs','Maximum surface strain (%)',100),
             ('total_J','Total energy (mJ)',1000),('membrane_J','Membrane energy (mJ)',1000),('bending_J','Bending energy (mJ)',1000)]
    for j,(ax,(key,lab,factor)) in enumerate(zip(axes.flat,metrics,strict=True)):
        for points,color,mark,label,style in zip(series,['#9a5534','#12616d','#12616d'],['s','o','o'],
            ['F15, 5° loading steps','F5, 5° loading steps','F5, 2.5° loading steps'],['--','-','none'],strict=True):
            openmark=style=='none'
            ax.plot([r['degree'] for r in points],[factor*r[key] for r in points],linestyle=style,color=color,
                    marker=mark,markerfacecolor='white' if openmark else color,markersize=6.3 if openmark else 4,
                    linewidth=1.7,label=label,zorder=2 if openmark else 3)
        ax.set_title(lab,fontsize=10,loc='left',weight='bold',pad=6)
        ax.set_xticks([0,5,10,15]);ax.set_xlim(-.5,15.5)
        ax.grid(axis='y',color='#d9dfe2',linewidth=.65);ax.spines[['top','right']].set_visible(False)
        ax.tick_params(labelsize=8)
        if j>=3:ax.set_xlabel('Prescribed phase (degrees)',fontsize=9)
        if key!='C_mm':ax.set_ylim(bottom=0)
    fig.text(.082,.943,'Early outgoing response in two material displacement spaces',fontsize=17,weight='bold')
    fig.text(.082,.899,'H150 shell, 0.6 mm wall  ·  natural A at 0°  ·  free lobe amplitude',fontsize=10)
    handles,labels=axes[0,0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='upper left',bbox_to_anchor=(.076,.878),ncol=3,frameon=False,fontsize=9)
    fig.text(.083,.04,'Same-control comparisons use the two 5° paths. Open markers show independent finer-step equilibria.',fontsize=9)
    fig.savefig(target,dpi=165,metadata={'Software':'Matplotlib'});plt.close(fig)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--base',required=True,type=Path);ap.add_argument('--plan',required=True,type=Path)
    ap.add_argument('--out',required=True,type=Path);a=ap.parse_args()
    sources=json.loads(a.plan.read_bytes());series=read_sources(a.base,sources)
    result=[]
    for old,new in zip(series[0],series[1],strict=True):
        if old['degree']!=new['degree']:raise ValueError('Mismatched loading controls')
        vals={}
        for key in KEYS:
            delta=new[key]-old[key]
            vals[key]={'F15':old[key],'F5':new[key],'F5_minus_F15':delta,'absolute_over_abs_F5':abs(delta/new[key]) if new[key] else None}
        result.append(dict(degree=old['degree'],legacy_field=old['x_sha256'],fixed_F5_field=new['x_sha256'],values=vals))
    a.out.mkdir(parents=True,exist_ok=True)
    draw(series,a.out/(NAME+'.png'))
    bundle=dict(accepted_common_controls=result,independent_finer_step=series[2],source_sha256={row['path']:row['sha256'] for row in sources['sources']},
        PNG_sha256=hashlib.sha256((a.out/(NAME+'.png')).read_bytes()).hexdigest(),
        scope='Only measured outgoing controls. A relative difference uses the absolute F5 value. Stable branch continuation beyond these points is unassessed.')
    (a.out/(NAME+'.json')).write_text(json.dumps(bundle,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
