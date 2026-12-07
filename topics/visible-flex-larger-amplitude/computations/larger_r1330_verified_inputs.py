"""Authenticate every runtime parent used by the R1330 diagnostic continuation.

Existing published research states are inputs here. Their ZIP and member hashes
are verified before use. This restores those inputs; it does not claim to derive
the original construction from independent scalar seeds.
"""
from pathlib import Path
import argparse,hashlib,json,subprocess,tempfile,time,zipfile

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--computations',type=Path,default=Path(__file__).resolve().parent)
    args=p.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    repo='repos/Rogerhu12/math-research-public'
    sources=[
      (47206025779,144610298046,15776480436,'b78181b442c1a05abd01cff243126df806e3c4ea1d2309b1956f5deefe1174cd','step3.json','2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d'),
      (47233290736,144705685635,15788110867,'02b922f82ea5255ce6aa8e46cd144b523a80607f4c52d7a93e908ef537cd6659','shape4.json','2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b')]
    parent=(47441876220,145421407058,15896947387,'ae768af35b1b3dde567f1dff5f242323b971d8bc1b39a41b8d6a3fee08b9d18d')
    sources.extend([(*parent,'guide.json','72206cc453efa3319af6d50e36f9c0928f3ea53037768d6f85e72cf5ac680d3d')])
    sources.extend([
      (47455340038,145467260240,15903418946,'0bc14a8690c06e77ce203243201b4ba1a5e33598e64da4bb702fdbb521e5737f','collar.json','10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f')])
    solved=(47457643972,145475038683,15906213433,'7f90f683191b496537bdc3c4b8e43f1821acd84336a45d8a611fc47cee314ba0')
    sources.extend([(*solved,'refined-final.json','7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243'),
                    (*solved,'frozen-reference.json','58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686'),
                    (*solved,'mixed-guide.json','79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532')])
    transport=(47462135764,145489990687,15908965704,'371e3667e505634bbac64da83bd062443a3529ae55bf5f5c8a7f9a0882239cda')
    sources.extend([(*transport,'material-transport.json','14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7'),
                    (*transport,'state-model.json','3f64e99b4daeb7a21111dbb6e5ee0817c8f65648a9ee190d9790925d33fb0727')])
    sources.append((47467668839,145508392626,15910807668,'1224aebc7c500bf89ccc515ab16fbf524764901399ade03a40b4820f44b0fa35','wide-final.json','2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f'))
    accepted=(47476797397,145538058410,15913589850,'c259756ccfd7e0d98062e027b49af3270f140c2d3dd114aee7d30a2598cf80d5')
    sources.append((*accepted,'axial-local.npz','36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4'))
    xyz=(47479330098,145546267236,15915213652,'209d66a51f255ffab19882ff6dd3596d04e68834b2a8d6db3da74d659765bd34')
    sources.extend([(*xyz,'state-2.npz','0280b060a24e08457ed1b9dcb129e7791fa39b459c2550345577cced77e84c0a'),
                    (*xyz,'physics-2.npz','cd517016b12b48997ade7f3e7f61c99afb2f023669c59b82f5ce536b509a43a3')])
    rebuilt=(47584997377,None,15959977673,'fa518e7fa7449f8d6449fa24a28567fd9dd7660b707732b5a1d911b8d67e01b1')
    sources.extend([
        (*rebuilt,'state-1.npz','5a0b3460266142847bbe9c305cf4dfffd52483106a28aff718c24a4e292646ff'),
        (*rebuilt,'physical.npz','da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab'),
        (47481950080,145554698710,15917215222,'95f435903ba18cf1b4c9cfbcaaa6df273eaa66c0b141b192592447ec6f9c11f2',
         'direction.npz','e13b74b83d58ed2ae11649369daf79a07f874239bd73e5f7eaacdc2b23393dac')
    ])
    receipts=[];cache={}
    with tempfile.TemporaryDirectory(prefix='larger-r1330-inputs-') as temporary:
        for run,job,artifact,zipsha,name,member_sha in sources:
            archive=Path(temporary)/f'{artifact}.zip'
            if artifact not in cache:
                for retry in range(6):
                    with archive.open('wb') as out:
                        result=subprocess.run(['gh','api',f'{repo}/actions/artifacts/{artifact}/zip'],stdout=out)
                    if result.returncode==0 and hashlib.sha256(archive.read_bytes()).hexdigest()==zipsha:
                        break
                    print('retry authenticated artifact',artifact,retry,flush=True)
                    time.sleep(min(3*2**retry,20))
                else:raise ArithmeticError(('Unverified original artifact',artifact))
                cache[artifact]=True
            with zipfile.ZipFile(archive) as z:
                matches=[n for n in z.namelist() if Path(n).name==name]
                if len(matches)!=1:raise ArithmeticError(('Ambiguous input member',name,matches))
                member=matches[0];data=z.read(member)
            if hashlib.sha256(data).hexdigest()!=member_sha:
                raise ArithmeticError(('Unverified original input',name))
            destination=args.output/('normal/model/direction.npz' if name=='direction.npz' else name)
            destination.parent.mkdir(parents=True,exist_ok=True);destination.write_bytes(data)
            receipt=dict(run=run,job=job,artifact=artifact,zip_sha256=zipsha,
                         member=member,destination=str(destination),sha256=member_sha,bytes=len(data))
            receipts.append(receipt);print(json.dumps(receipt),flush=True)
    cap=args.computations/'c9e73f4a_cap_profile.json'
    data=cap.read_bytes()
    expected='49b7f20feb2d6590a7084072ea05f770ce52e5bab3240f3195099c52e906dbb9'
    if hashlib.sha256(data).hexdigest()!=expected:raise ArithmeticError('Changed protected cap input')
    (args.output/'cap-frozen.json').write_bytes(data)
    receipts.append(dict(source=str(cap),sha256=expected,bytes=len(data)))
    (args.output/'inputs.json').write_text(json.dumps(receipts,indent=2)+'\n')

if __name__=='__main__':main()
