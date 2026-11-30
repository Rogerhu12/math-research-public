"""Compare the single exact-Codazzi field on the same complete R924 shell using analytic whole-field columns."""
import argparse
import hashlib
import sys
from pathlib import Path
from unittest.mock import patch
import numpy as np
from r851_native_paid_book import save_json
import r938_periodic_codazzi_and_pose_costs_on_the_complete_closed_shell as driver
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_integrated_polar_codazzi_with_two_endpoint_moments import Atlas,measure,Candidate,VERSION
from r938_registered_darboux_shooting_and_true_enneper_frames import L


def derivative_check():
    q=np.zeros(36);q[:6]=[.15,.32,-.16,.20,-.12,.15]
    a=Atlas(q);v=np.cos(.37+np.arange(36));v/=np.linalg.norm(v);h=2.e-5
    p=np.array([.13,1.57,3.18,5.24]);s=L*np.array([.00016,.014,.21,.53,.81,.9989,.99986])
    expected=a.derivative(v).six(s,p)
    observed=(Atlas(q+h*v).six(s,p)-Atlas(q-h*v).six(s,p))/(2*h)
    peak=np.max(abs(expected-observed),axis=(1,2,3));norm=np.max(abs(expected),axis=(1,2,3))
    rel=peak/np.maximum(1.e-8,norm)
    result=dict(absolute_by_jet=peak.tolist(),relative_by_jet=rel.tolist(),original_terminal=a.info)
    save_json(driver.OUT/'analytic-physical-direction.json',result)
    if not np.isfinite(rel).all() or np.any((rel>.0015)&(peak>3.e-6)):
        raise ArithmeticError('analytic registered variation failed independent centered physical check')


def main():
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    for k in ('request','config'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();req=driver.read(a.request)
    if hashlib.sha256(a.config.read_bytes()).hexdigest()!=req['source_sha256'][str(a.config)]:raise ValueError('different shell schedule')
    out=Path('r938-integrated-shell');out.mkdir(exist_ok=True);receipts=[]
    try:
        with patch.object(driver,'OUT',out),patch.object(driver,'VERSION',VERSION),patch.object(driver,'Atlas',Atlas), \
             patch.object(driver,'measure',measure),patch.object(driver,'Candidate',Candidate),same_input_observers(receipts):
            derivative_check();driver.solve(req,driver.read(a.config))
    finally:save_json(out/'actual-full-insertion-identities.json',receipts)


if __name__=='__main__':main()
