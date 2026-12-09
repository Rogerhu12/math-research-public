"""Check every pair meeting either changed physical cap of the half-amplitude Gamma20 sphere, including its regular pole."""
from pathlib import Path
import sys
import r940_certify_embedding_and_first_double_normal_contacts_in_the_remaining_world_of_the_genuine_closed_gamma20_sphere as old
ADDITION=r'''
int pole_index;
bool already_paid(const FootBlock& a,const FootBlock& b){
    if(!a.tag&&!b.tag)return true;
    return (a.b<=NS-pole_index&&b.b<=NS-pole_index)||(a.a>=NH+NC+NA+pole_index&&b.a>=NH+NC+NA+pole_index);
}
'''

def main(group):
    source=old.CHECK
    old_head="if(world_tree[x].tag&&world_tree[y].tag){soft++;continue;}"
    old_node="const FootBlock &a=world_tree[p],&b=world_tree[q];V d="
    if source.count(old_head)!=1 or source.count(old_node)!=1:raise RuntimeError("unknown physical pair source")
    source=source.replace("void inspect(int p,int q){",ADDITION+"void inspect(int p,int q){")
    source=source.replace(old_head,"if(already_paid(world_tree[x],world_tree[y])){soft++;continue;}")
    source=source.replace(old_node,"const FootBlock &a=world_tree[p],&b=world_tree[q];if(already_paid(a,b)){ordinary++;return;}V d=")
    source=source.replace('if(argc!=5)throw 14;', 'ifstream pf("translated-flat-index.txt");pf>>pole_index;if(!pf||pole_index<0||pole_index>NS)throw 19;if(argc!=5)throw 14;')
    source=source.replace("TRUE FULL CLOSED GAMMA20 WORLD PAIRS","NEW HALF-WORLD ORDINARY AND OPPOSITE BALL CERTIFICATE")
    [boxes]=list(Path("half").rglob("true-half-physical-eight-step-soft-boxes.bin"));[rim]=list(Path("half").rglob("half-world-diameter-and-actual-planar-pole.txt"))
    row=rim.read_text().split()
    if int(row[3]):raise ArithmeticError("uncertified focal cells of the physical planar continuation")
    Path("translated-flat-index.txt").write_text(row[1])
    # The old pair driver looks for a single actual soft-box table in directed-world.
    [original]=list(Path("directed-world").rglob("true-soft-boxes.bin"));original.rename(original.with_suffix(".parent"))
    original.symlink_to(boxes.resolve());old.CHECK=source;old.main(group,4)
if __name__=="__main__":main(int(sys.argv[1]))
