"""Restore the two measured 3975-coordinate H150 fields and their own 0.1-mm natural reference."""
from pathlib import Path

import numpy as np

import amplitude_H010_two_measured_inserted_shoulder_differences_4f20805d as paired
import amplitude_measured_wide_parent_fields_4f20805d as prior
import amplitude_H010_distal_shoulder_subspace_4f20805d as refinement

orbits,paths,radial,nested=prior.orbits,prior.paths,prior.radial,prior.nested
wide,signed,require=prior.wide,prior.signed,prior.require


def prepare(a,p,tmp):
    survey=signed(a.base,*p['locator_plan'])
    survey_result=signed(a.base,*p['locator_result'])
    require(set(survey['labels'])==set(p['fields'])==set(survey_result['cases']) and
            survey_result['new_equilibria']==0 and survey_result['new_natural_or_deformed_matrices']==0 and
            survey_result['material_panels']['total_source_blocks']==1112 and
            survey_result['source_archive']==survey['source'], 'Different two-pair material survey')
    old,(even,_),pairs=paired.paired(a,survey,tmp)
    root,members=paired.data.manifest(a,survey['source'])
    def doc(n):return signed(root,n,members[n]['sha256'])
    source,summary,metric=(doc(n) for n in ('source.json','summary.json','physical_metric.json'))
    require(members['physical_metric.json']['sha256']==p['metric_document_sha256'] and
            summary['all_requested_returned'] and source['contract']==summary['contract'] and
            old.size==3975,
            'Different last equilibrium space or signed natural components')
    rules=[radial.RadialRule(old._geom,*args) for args in radial.RULES]
    require([r.meta for r in rules]==source['radial_rules'] and even.meta==rules[1].meta and
            old.grid.q[old.rings].tolist()==source['material_rings'],
            'Different meridional/azimuthal quadrature or material ring')
    new,basis=refinement.build(old,p['target_positive_band_knots'],p['maximum_knot_offset'])
    items={}
    for name,tgt in p['fields'].items():
        pair=pairs[name];loc=survey_result['cases'][name];info=summary['final'][name]
        actual=doc(info['result'])
        f=actual['actual_field']
        x=pair['xs'][1]
        require(actual['h_mm']==pair['h']==loc['h_mm']==.1 and actual['control']==pair['row']==loc['control'] and
                tgt==survey['actual_fields'][name] and info['sha256']==tgt['result_sha256'] and
                f['x_sha256']==tgt['x_sha256']==pair['source'][1]==loc['states'][1]==radial.digest(x) and
                loc['spaces']==['wide_3711','inserted_3975'] and info['source_stationarity'] and
                all(actual['complete_and_retained_stationarity'].values()),'Different measured parent '+name)
        obs=actual['source_G5_256']
        expect=[obs[k] for k in ('membrane_J','bending_J','quadrature_mid_abs','maximum_surface_abs',
                                 'quadrature_exterior_abs','quadrature_interior_abs')]
        require(expect==loc['signed_readback']['inserted_3975']['combined']['signed'],
                'The measured shoulder survey did not replay this actual parent')
        y,transfer=wide.original.local.mer.embed(new,x,pair['row']['degree'])
        items[name]=dict(x=y,h=.1,row=pair['row'],document=actual,point=info['sha256'],transfer=transfer)
    basedir='reference_matrices/'+metric['reference']+'/'
    files=sorted(n for n in members if n.startswith(basedir))
    require(files and metric['extended']['old_dimension']==3711 and metric['extended']['new_columns']==264 and
            metric['extended']['source_rule']==rules[0].meta,'Incomplete old natural reference')
    arrays,proof=paired.data.archives.fetch_members(a,survey['source']['producer'],files,tmp)
    require(all(proof['members'][n]==members[n]['sha256'] for n in files),'Changed natural block archive')
    physical,audit=paths.sweeps.take_metric(arrays,metric['reference'],old.size)
    require(audit==metric['extended'] and set(physical)=={'membrane','bending'} and
            all(radial.digest(v)==audit['component_sha256'][k]==p['parent_component_sha256'][k] for k,v in physical.items()),
            'Wrong physical natural components')
    current=nested.signature(dict(contract=source['contract'],source_rule=rules[0].meta,
        geometry=paths.sweeps.bank.layout(old),old=audit['exact_old_matrix_sha256']))
    H=.1*physical['membrane']+.1**3*physical['bending']
    new=paths.shared.geo.material(new,.1)
    return new,rules,basis,items,{'direct':H},source,current==metric['reference']
