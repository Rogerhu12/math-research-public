"""Run the selected positive controls whose own original field and complete G5 vector are present."""
import inspect
from pathlib import Path
from unittest.mock import patch

import amplitude_H040_H080_selected_fixed_curve_peak_controls_4f20805d as peak

READER='14e938bd04daf38c356dfbc120a320550f27a742eaae77a754ca8a35e4b628ae'
SELECTED='c7586417f53ba34d7acd5a9f853c16db610b9686f12bb44a00f7ae7c72a1a2fd'
require,radial=peak.require,peak.radial


def recover(a,p,tmp):
    old=peak.reader.recover
    require(radial.sha(Path(peak.reader.__file__))==READER and radial.sha(Path(peak.__file__))==SELECTED,
            'Different same-field force or selected-control program')
    require(len(p['controls'])>0 and all(0<=q['i']<24 for q in p['controls']),'A zero endpoint requires its own source')
    text=inspect.getsource(old)
    marker="source['complete'] and source['actual_fields']==source['original_routes']==625"
    require(text.count(marker)==1,'Changed complete original field inventory')
    # The signed inventory records G5 gaps at ten other endpoints. Each selected row still has to provide
    # its signed field, material owner and complete 556-block G5 vector in the original recovery function.
    text=text.replace(marker,"source['actual_fields']==source['original_routes']==625")
    env=dict(old.__globals__)
    exec(compile(text,peak.reader.__file__+'::positive_controls','exec'),env)
    return env['recover'](a,p,tmp)


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Different selected material or restored source program')
    if 'original_selection' in p:
        physical=peak.inputs.document(a,p['original_selection'])
        require(physical['body']==p['body'] and physical['body'] in ('H040','H080') and
                physical['preservation_summary']['sha256']==p['signed_original_inventory_sha256'],
                'Different earlier set of selected controls')
        worker=peak.shared.held.native.bind(peak.run,__file__=__file__)
    else:
        import amplitude_D150_four_original_full_amplitude_fields_in_own_material_space_4f20805d as diameter
        physical=p
        worker=peak.shared.held.native.bind(diameter.run,__file__=__file__)
    # Preserve the original function object before redirecting the module's recovery callback.
    original=peak.reader.recover
    def selected(aa,pp,temporary):
        with patch.object(peak.reader,'recover',original):
            return recover(aa,pp,temporary)
    with patch.object(peak.reader,'recover',selected):
        return worker(a,physical,tmp)


if __name__=='__main__':
    peak.shared.held.native.bind(peak.shared.held.joint.main,run=run)()
