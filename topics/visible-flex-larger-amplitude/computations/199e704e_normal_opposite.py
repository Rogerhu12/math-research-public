"""Build the R1328 directed kernels for the opposite transverse roll using their exact archived sources."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


DESIGN = dict(core='da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab',
              metric='8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a',
              material='36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4',
              physical_gate=['199/200','9971/10000'],metric_gate=['1993/2000','499/500'],
              primary_curvature='29/50',transverse_curvature='-1/8',
              transverse_threshold='sqrt(R(499/500)^2-primary_eta^2)')
BASE = '0d5fc71022a1e80a8c4fbebc80cc045741ab40e4700d65f7d6a9f0b258112041'
EARLY = '9994a7483d36be0d6482a94a24ecb7b87aaea44020a08fe29cf2ced49c5e8b0a'


def signed_sources(path):
    items = []
    for name, expected in [('199e704e_construction_bound.cpp',BASE),('199e704e_normal_developed.cpp',EARLY)]:
        data = (path/name).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError('different certified positive-roll source: '+name)
        items.append(data.decode('utf-8'))
    old = 'out.Y={J(pose)+cy[0]+cz[0],negative(y+cy[1]),z+cz[1]}'
    new = 'out.Y={J(pose)+negative(cy[0])+cz[0],negative(y+cy[1]),z+cz[1]}'
    if items[0].count(old)!=1:
        raise ValueError('ambiguous roll component')
    # The interval roll's signed Taylor remainders assume positive curvature.
    # Reflecting its axial displacement reverses curvature with all jets,
    # while keeping the longitudinal displacement and the original remainder bounds.
    items[0] = items[0].replace(old,new)
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--cxx',default='c++')
    a=parser.parse_args()
    directory=Path(__file__).resolve().parent
    base,early=signed_sources(directory)
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        (folder/'199e704e_construction_bound.cpp').write_text(base)
        source=folder/'199e704e_normal_developed.cpp'
        source.write_text(early)
        subprocess.run([a.cxx,'-std=c++17','-O2','-ffp-contract=off','-I',str(directory),
                        str(source),'-o',str(a.output.resolve())],check=True)
    encoded=json.dumps(DESIGN,sort_keys=True,separators=(',',':')).encode()
    print(json.dumps(dict(stage='opposite_transverse_world',spec=DESIGN,sha256=hashlib.sha256(encoded).hexdigest(),
                          signed_kernel_sha256=hashlib.sha256(base.encode()).hexdigest())))


if __name__=='__main__':
    main()
