"""Apply the selected common propagation amplitude at its original location in both complete root receivers."""
import argparse, hashlib, json
from fractions import Fraction
from pathlib import Path

def whole(path,digest):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    return raw

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--work',required=True,type=Path)
    parser.add_argument('--amplitude',required=True,type=Path)
    args=parser.parse_args()
    original='7ab2c95ae1db14187cf16b99274ed86cfe6f432deb179801a3a2d3cab7bc81d4'
    changed='90b8b48ec22a69fd6a3ba04d1f487e099e9b12e2f0244b243eece24308caefc4'
    selected='21f31b67fbadaa39b3c547d3031ea0dd7e8f51545fd77b0602c81a876c1365b1'
    folder=args.work/'four-natural'
    old=json.loads(whole(folder/'full-right-negative.json',original))['full']
    new=json.loads(whole(folder/'nine-changed-right.json',changed))['outputs']
    text=whole(args.amplitude,selected).decode('ascii')
    amplitude=Fraction(text.splitlines()[-1].split()[-1])
    assert amplitude<Fraction('1.374329')
    ratio=amplitude/Fraction('10.611')
    def bound(x):
        return str(Fraction(-((-Fraction(x)*ratio*(1<<95))//1),1<<95))
    old={k:bound(z) for k,z in old.items()}
    new={k:bound(v['whole'] if isinstance(v,dict) else v) for k,v in new.items()}
    row={'amplitude':selected,'old':original,'changed':changed,'selected':str(amplitude),
         'source':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'original_bounds':old,'changed_bounds':new}
    result=(json.dumps(row,sort_keys=True,separators=(',',':'))+'\n').encode()
    (folder/'selected-root-both-charts.json').write_bytes(result)
    print(len(result),hashlib.sha256(result).hexdigest())
    for d in (old,new):
        print({k:float(Fraction(z)) for k,z in d.items()})

if __name__=='__main__':
    main()
