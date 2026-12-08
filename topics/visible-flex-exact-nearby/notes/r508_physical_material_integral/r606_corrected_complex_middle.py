"""Correct the complex first-gradient hypothesis in the saved R603 consumer.
The original physical coefficient and curvature arrays are consumed unchanged.
"""
import hashlib,json,sys
from pathlib import Path

ORIGINAL_SHA256="0ba4a68b6823d1ad605c61a5a02f3c30264181e09db4b5a06271ec0e90d87f9d"
def main(root,out):
    p=Path(__file__).with_name("r603_middle_joint_velocity.py")
    raw=p.read_text()
    assert hashlib.sha256(raw.encode()).hexdigest()==ORIGINAL_SHA256
    old="pw=b(1.514);aw=b(.515)"
    new="pw=b(1.520);aw=b(.531)"
    assert raw.count(old)==1
    payload=raw.replace(old,new)
    payload=payload.replace("print('R603_MIDDLE_JOINT_VELOCITY',json.dumps(summary),flush=True)",
        "summary['baseComplexGradientBounds']=[1.520,.531]; summary['previousConsumerSHA256']=ORIGINAL_SHA256; summary['correction']='The earlier 1.514/.515 inputs were real-angle bounds; complex physical X=.0027 is now independently paid.'; (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\\n'); print('R606_CORRECTED_COMPLEX_MIDDLE',json.dumps(summary),flush=True)")
    scope={"__name__":"corrected_complex_middle","__file__":__file__,"ORIGINAL_SHA256":ORIGINAL_SHA256}
    exec(compile(payload,str(p),"exec"),scope)
    scope["run"](root,out)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]))
