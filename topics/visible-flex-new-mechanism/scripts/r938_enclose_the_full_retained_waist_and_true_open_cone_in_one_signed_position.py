"""Recover or certify the physical position on the complete retained prefix and new collar.

The two old controls are exact binary values. The geometric constants 21/100,
91/100, 1/128 and 1/64 are mathematical rationals. The persisted binary
Hermite knot at the physical cut can differ from (91/100)T by roundoff; the
directed reader splits at both. The straight development of the underlying
flat metric does not replace any part of this actual signed position.
"""
from fractions import Fraction
import io
from pathlib import Path
import zipfile
import numpy as np
from flint import arb
import r938_continue_both_actual_wide_waists_through_one_fixed_shutdown_and_open_cone as collar
import r938_recover_the_six_signed_Cartesian_jets_of_a_frozen_Codazzi_potential as signed
import r938_enclose_the_continuous_curvature_budget_of_one_frozen_Codazzi_potential as bounds


class ExactShutdown:
    def __init__(self,controls):
        self.original=bounds.ExactMeridian(*controls)
        self.A=self.original.T*Fraction(91,100)
        self.width=Fraction(1,128)
        self.B=self.A+self.width
        self.end=self.B+Fraction(1,64)
        # The constant-slope extension is defined beyond the rounded last
        # binary knot. The requested physical read ends at the recorded knot.
        self.T=self.end+Fraction(1,2**45)
        self.joins=[j for j in self.original.joins if j<=self.A]+[self.B,self.T]
        decay=list(map(Fraction,(1,0,0,-10,15,-6)))
        self.polynomial=bounds.poly_mul(decay,decay)
        self.integral=[Fraction(0),*[x/(j+1) for j,x in enumerate(self.polynomial)]]
        self.angle=self.original.peak*self.original.sums[3]/self.original.unit
        self.angular_rate=self.original.peak/(self.original.unit*self.original.T)

    def vdd(self,t0,t1):
        if t1<=self.A:return self.original.vdd(t0,t1)
        if t0<self.A or t0<self.B<t1 or t1>self.T:
            raise ValueError("A physical interval straddles a genuine intrinsic join")
        b=arb(21)/100;theta=bounds.aq(self.angle)
        v0=b*theta.sin();k=b*theta.cos()*bounds.aq(self.angular_rate)
        if not k>0:raise ArithmeticError("Unresolved positive material acceleration at the cut")
        if t0>=self.B:
            return v0+k*bounds.aq(self.width*bounds.at(self.integral,Fraction(1))),arb(0)
        x=(t0-self.A)/self.width;y=(t1-self.A)/self.width
        # (1-S5)^2 decreases on [0,1]. Its primitive increases. All endpoint
        # polynomial evaluations are rational, before conversion to Arb.
        area=bounds.joined(bounds.aq(bounds.at(self.integral,x)),bounds.aq(bounds.at(self.integral,y)))
        law=bounds.joined(bounds.aq(bounds.at(self.polynomial,y)),bounds.aq(bounds.at(self.polynomial,x)))
        return v0+k*bounds.aq(self.width)*area,k*law


def freeze(parent,record,original_prefix):
    """Lock F on the physical waist, all old rings and every new stored ring.

    original_prefix is the verified ORIGINAL parent archive for this native
    angular level. Check the 0..68 NPZ member bytes against the original and
    the new meridian fields at all subsequently returned stations.
    """
    before=Path(original_prefix)
    if signed.bal.metadata(before)!=record["old_ref"]:raise ValueError("Different physical prefix archive")
    file=Path(parent)/record["checkpoint"]["name"]
    with zipfile.ZipFile(file) as appended,zipfile.ZipFile(before) as old:
        for i in range(69):
            name=f"ring-{i:04d}.npz"
            if appended.read(name)!=old.read(name):raise ValueError("Changed retained physical circle")
    definition=signed.freeze(parent,record)
    t=definition["t"]
    if (len(t)<=69 or float(t[68])!=.91*definition["controls"][0]
            or record["old_unchanged_rings"]!=69 or record["new_material"]["width"]!=1/128
            or record["new_material"]["flat_length"]!=1/64):
        raise ValueError("Missing newly returned circle or different intrinsic cutoff")
    order=record["settings"]["waist_order"]
    profile=collar.Shutdown(signed.old.NegativeMaterial(definition["controls"],order=order))
    with zipfile.ZipFile(file) as z:
        for i in range(69,len(t)):
            with np.load(io.BytesIO(z.read(f"ring-{i:04d}.npz")),allow_pickle=False) as native:
                if (not np.array_equal(native["cut_width_flat"],[profile.A,1/128,1/64])
                        or np.max(abs(native["p"]-profile.at(t[i])))>2e-13):
                    raise ValueError("Stored new radial position belongs to another metric")
    definition.update(metric_name=np.array("physical-shutdown-after-original-ring-68"),
                      exact_join_numerators=np.array([91,1,1]),exact_join_denominators=np.array([100,128,64]),
                      unchanged_prefix_count=np.array(69))
    return definition


def check(definition):
    if (str(definition.get("metric_name"))!="physical-shutdown-after-original-ring-68"
            or int(definition["unchanged_prefix_count"])!=69
            or not np.array_equal(definition["exact_join_numerators"],[91,1,1])
            or not np.array_equal(definition["exact_join_denominators"],[100,128,64])):
        raise ValueError("The frozen position lacks its complete meridian definition")


def recover(definition,size,waist_order,substeps,on_ring=None):
    check(definition)
    meridian=collar.Shutdown(signed.old.NegativeMaterial(definition["controls"],order=waist_order))
    return signed.recover(definition,size,waist_order,substeps,on_ring=on_ring,profile=meridian)


def certify(definition,**settings):
    check(definition)
    return bounds.certify(definition,meridian=ExactShutdown(definition["controls"]),signed_history=True,**settings)
