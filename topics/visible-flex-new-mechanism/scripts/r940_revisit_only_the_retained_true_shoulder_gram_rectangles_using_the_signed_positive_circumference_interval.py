"""Preserve signs under physical circumference normalization and revisit only the 6,316 retained shoulder Gram boxes."""
from pathlib import Path
import numpy as np
import r940_enclose_all_three_gram_entries_on_the_whole_true_gamma20_shoulder_against_its_prescribed_radial_metric as original

ENTRY=r'''
int grade_main(){
    isSleeve=true;ifstream errors("gamma-bounds.bin",ios::binary);double eb[3][3];readbin(eb,sizeof(eb),errors);
    for(int k=0;k<3;k++)for(int j=0;j<3;j++)gerr[k][j]=I(eb[k][j]);ifstream f("sleeve.bin",ios::binary);
    make_table();weights();input(f);metric_weights();
    ifstream target("radial-circumference.bin",ios::binary);vector<array<I,11>> C(na-1);vector<I> radii(na-1);
    for(int i=0;i<na-1;i++){
        double z[12][2];readbin(z,sizeof(z),target);for(int j=0;j<11;j++)C[i][j]=I(z[j][0],z[j][1]);radii[i]=I(z[11][0],z[11][1]);if(radii[i].l<=0)throw 20;
    }
    missing.open("remaining-signed-normalization-gram-boxes.txt");missing<<setprecision(17);
    ofstream byrow("retained-shoulder-Gram-radial-ledger.txt");ifstream src("only-parent-addresses.txt");
    int i0=-1,j0=-1;long long count=0;P rootP;Grid10 rootD;Rem er;Address q;
    vector<long long> oldn(na),newn(na);while(src>>q.i>>q.j>>q.a>>q.b>>q.ai>>q.bi){
        count++;oldn[q.i]++;if(q.i!=i0||q.j!=j0){i0=q.i;j0=q.j;er={};rootP=patch(i0,j0,er);
            rootD=make_defect(rootP,I(sr[i0+1])-I(sr[i0]),2*PI/I(nu),C[i0]);delta_table.clear();}
        P pos=rootP;Grid10 d=rootD;
        for(int dim=0;dim<2;dim++){
            int depth=dim?q.b:q.a,index=dim?q.bi:q.ai;
            for(int bit=depth-1;bit>=0;bit--){
                P l,h;Grid10 ll,hh;divideP(pos,l,h,dim);split_grid(d,ll,hh,dim);
                pos=((index>>bit)&1)?h:l;d=((index>>bit)&1)?hh:ll;
            }
        }
        long long nleft=ledger.left;gap_test(pos,d,er,q,radii[q.i]);newn[q.i]+=ledger.left-nleft;
    }
    if(count!=6316)throw runtime_error("incomplete original unresolved set");
    cout<<"SIGNED SHOULDER PER RING";
    for(int i=0;i<na-1;i++)if(oldn[i]){cout<<" "<<i<<":"<<oldn[i]<<","<<newn[i];byrow<<i<<" "<<oldn[i]<<" "<<newn[i]<<"\n";}
    cout<<endl;ofstream report("signed-normalization-true-shoulder-gram-receipt.txt");
    report<<count<<" "<<ledger.eval<<" "<<ledger.ok<<" "<<ledger.left<<endl;cout<<"SAME 6316 SHOULDER BOXES "<<count<<" "<<ledger.eval<<" "<<ledger.ok<<" "<<ledger.left<<endl;
    return 0;
}
int main(){return grade_main();}
'''
def main():
    [f]=list(Path("retained").rglob("retained-one-ppm-true-shoulder-boxes.txt"));x=np.loadtxt(f)
    if x.shape!=(6316,12):raise ValueError("invalid prior residual table")
    np.savetxt("only-parent-addresses.txt",x[:,:6].astype(int),fmt="%d")
    src=original.CPP.split("int grade_main(){",1)[0]
    line="range[1]=hull(0,range[1]);range[2]=hull(0,range[2]);"
    if src.count(line)!=1:raise ValueError("unknown comparison normalization")
    original.CPP=src.replace(line,"").replace("q.a+q.b>=12","q.a+q.b>=19").replace("ledger.eval>1250000","ledger.eval>420000")+ENTRY
    original.main()
if __name__=="__main__":main()
