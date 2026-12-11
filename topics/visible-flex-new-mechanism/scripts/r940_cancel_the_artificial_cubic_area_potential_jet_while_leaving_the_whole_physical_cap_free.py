"""Remove the artificial cubic scalar jet without changing either prescribed end two-jet."""
import numpy as np
import r940_tie_the_exact_pole_gaussian_jet_to_the_common_area_profile_in_the_actual_full_cap as joined
p=joined.p
initial=p.Patch.__init__
def corrected(self,cfg,t,y,idx,seed):
    initial(self,cfg,t,y,idx,seed)
    P=np.array([0.,0.,0.,1.,-3.,3.,-1.])
    C=self.z;L=cfg["scale"]
    for pos,j in [(0,0),(2,1),(5,2)]:
        v=np.repeat(np.polynomial.polynomial.polyval(y,np.polynomial.polynomial.polyder(P,j)),len(idx))
        self.unit[pos]+=10*v
        self.base[pos]-=(4*C*L+1.5*L*L)*v
p.Patch.__init__=corrected
if __name__=="__main__":joined.main()
