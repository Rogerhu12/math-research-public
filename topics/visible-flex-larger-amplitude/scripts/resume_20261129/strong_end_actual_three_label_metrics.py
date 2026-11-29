"""Three physical Gram rows on the R987 shell; all material labels and slope covectors are retained."""
import numpy as np
import curved_dwell_three_label_metrics as previous
import strong_end_affine_shoulder_torus as field

banks=previous.banks
addressed=previous.addressed
summarize=previous.summarize


def model(w,side,q,t,z):
    shell=field.Shell(w,side,float(t))
    return field.Model(w,side,shell.collar,q,field.Words(w,q,t).values(z),t)


class SelectedTriples(previous.SelectedTriples):
    def __init__(self,w,side,q,t,z,selected,scales):
        super().__init__(w,side,q,t,z,selected,scales)
        self.current_jets=np.concatenate([a[2] for a in selected])
        self.initial_jets=np.concatenate([a[3] for a in selected])

    def tiles(self):
        if self.cur is None:
            self.cur=field.Tile(self.w,self.side,self.angles,self.v,self.t,None)
            self.base=self.cur if self.t==0 else field.Tile(self.w,self.side,self.angles,self.v,0.,None)
            self.cur.words(self.z)
            if self.base is not self.cur:self.base.words(self.z)
