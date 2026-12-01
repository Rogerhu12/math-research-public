"""Run the closed replay and the new complete bearing responses on the same runner."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

def main(sci,out):
    tmp=out/'replay';tmp.mkdir();alt=out/'second-bearing'
    def go(cmd):
        subprocess.run([str(v) for v in cmd],check=True)
    go([sys.executable,'-u',sci/'3f95_strong_waist_two_bearing_rims_normal.py',out/'parents.json',tmp])
    current=sorted(tmp.glob('physical-1-*.npz'))
    if not current:raise RuntimeError('second-level replay produced no physical field')
    path=current[-1];shutil.copyfile(path,out/path.name);summary=json.loads((tmp/'layer-1-terminal.json').read_text())
    (out/'layer-accepted-replay-parent.json').write_text(json.dumps(dict(terminal=summary,archive=hashlib.sha256(path.read_bytes()).hexdigest()))+'\n')
    go(['node',sci/'3f95_strong_waist_bearing_response_traces.cjs',alt,'.016','0'])
    (out/'layer-second-bearing.json').write_text((alt/'parents.json').read_text())
    go([sys.executable,'-u',sci/'3f95_strong_waist_bearing_joint_contact.py',out/'parents.json',alt/'parents.json',out])
    terminal=out/'layer-response-terminal.json'
    raw=subprocess.run(['node',str(sci/'3f95_strong_waist_joint_bearing_motion.cjs'),str(out),str(alt),str(terminal)],
                       check=True,stdout=subprocess.PIPE,text=True)
    (out/'layer-final-motion.json').write_text(raw.stdout)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
