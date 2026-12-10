"""Resolve which *physical harmonics* dominate the old H060 pose-row envelope.

Run with python3 in the engineering directory. The inputs are the three
historical whole summaries, not the new metric. A normalized coefficient
uncertainty and a residual component have different units.
"""
import json
import math
from hashlib import sha256
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCES=[
  {
    "ref": "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "path": "results/runs/47168598134/extension-1-contact-F15-outgoing80-K24-M16-to-M20/output/ritz_summary.json",
    "bytes": 66427,
    "sha256": "ff58c37d91220d087774ccbbf33eaf40bc4322a0f38ad3c45c31566f637034fe"
  },
  {
    "ref": "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "path": "results/runs/47200813531/extension-1-contact-H060-fixed-free-80-K24-M20-to-M24/output/ritz_summary.json",
    "bytes": 69239,
    "sha256": "3539ebf525833918e04798f3d8e84bccb50ebb340b0209e8c044d652b4602af1"
  },
  {
    "ref": "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "path": "results/runs/47213375578/extension-1-contact-H060-fixed-free-80-K24-M24-to-M28/output/ritz_summary.json",
    "bytes": 72515,
    "sha256": "d3835f8e6703f3e4db3ab60a1b1fd89f6f401de5b96d2726f66a61dbaa1bd36e"
  },
  {
    "ref": "1a56cf0545afca01fd2bad98d07e6977a55263b1",
    "path": "results/runs/48486598256/extension-1-read-H060-F51-610-committed-paired-material-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",
    "bytes": 35187,
    "sha256": "05df23c10be0af3a4dbaf32df9e86e6772b8a4899c0e081e215ae6009e237f01"
  },
  {
    "ref": "cc84bde8e30a629bb4267df50911cce4019f7568",
    "path": "scripts/H060_pose_row_evidence_and_reference_blocks_4f20805d.py",
    "bytes": 12035,
    "sha256": "0c6d65d451dd46a1600e2b3290ff3d7bb832dc717eb7b2754c5fe60ef1645978"
  },
  {
    "ref": "7c4c1360fe5800b57f072cd615f4410c2ccdc658",
    "path": "scripts/contact_F15_M24_M28_order_map_4f20805d.py",
    "bytes": 4773,
    "sha256": "f06e79933f1fca514da5ff01cf6f3e5cc4d41dd4c0761026ddae0ba473ceda0f"
  }
]


def signed(index):
    row=SOURCES[index]
    data=(ROOT/row['path']).read_bytes()
    if len(data)!=row['bytes'] or sha256(data).hexdigest()!=row['sha256']:
        raise ValueError('Use the complete file from the registered commit: '+row['ref'])
    return data


def cap_norm(lo,hi,angle):
    # Same real +/-m convention, 24 radial orders and positive normalized
    # polar weights as the signed H060_pose_row_evidence calculation.
    def c(l,m):
        return math.exp(.5*(math.log((2*l+1)/(4*math.pi))+math.lgamma(l+m+1)-math.lgamma(l-m+1))
                        -m*math.log(2)-math.lgamma(m+1))
    return math.sqrt(math.fsum((c(l,m)*math.sin(angle)**m)**2
                               for m in range(lo,hi+1) for l in range(m,m+24)))*(1+1.e-11)**2


def observe():
    previous=None
    actual=json.loads(signed(3))['angular_pose_evidence']['observed']
    signed(4); signed(5)
    angle=actual['cap_angle_upper']
    if not math.isclose(cap_norm(21,28,angle),actual['universal_translation_high_norm'],rel_tol=1.e-10):
        raise ValueError('Inconsistent original harmonic normalization')
    rows=[]
    for i,target in enumerate((20,24,28)):
        m=json.loads(signed(i))
        q=m['inclusion']
        if not (m['stage']=='complete' and (m['coarse_M'],m['target_M'])==(target-4,target)
                and q['old_columns_retained_exact'] and q['added']==576
                and q['new_metric_floor_count']==0 and q['new_metric_min']>q['new_metric_floor']
                and m['target_frame_identity']['W_sha256']==q['fine_W_sha256']
                and (i==0 or (q['old_W_sha256']==previous and
                              m['parent']['summary_sha256']==SOURCES[i-1]['sha256']))):
            raise ValueError('Different registered embedding')
        previous=q['fine_W_sha256']
        rows.append(dict(M=target,new_metric_min=q['new_metric_min'],
                         inverse_sqrt_min=1/math.sqrt(q['new_metric_min']),
                         high_translation_norm=(None if not i else cap_norm(target-3,target,angle))))
    return dict(cap_angle_upper=angle,rows=rows,stored_bulk_force_upper=None,
                old_4113_columns_recovered=False,stationarity_decision=None)


if __name__=='__main__':
    print(json.dumps(observe(),indent=2,allow_nan=False))
