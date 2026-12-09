"""Verify three simultaneous right inverses against the certified physical cap rows."""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np


# Each entry gives physical row indices, positive row scalings, and a sparse
# midpoint trial. Strings denote exact decimal rationals. Column 2j is unit
# midpoint height, column 2j+1 is unit increasing-time pressure in mode j.
WITNESSES = [[[0,1,2,3,4],["2.7085012799971","9.0276516531667","7.2877732241369","5.839827790012","4.649545658073"],[[0,0,"-0.67457257205863"],[0,3,"0.0096405351622612"],[0,4,"0.0045058683116583"],[1,0,"-0.055679424778101"],[2,1,"-0.012267095811169"],[2,2,"0.0032652967842383"],[3,0,"0.10956969704325"],[3,1,"-0.062476355375589"],[3,2,"-0.046470817388893"],[3,3,"-0.0045071059681689"],[3,4,"-0.0061847124578134"],[4,0,"-0.0065062548836874"],[4,1,"0.018421187082816"],[4,2,"-0.0028444344651685"],[4,3,"-0.042208950985845"],[4,4,"-0.019059317421373"],[5,0,"0.037357710159143"],[5,1,"-0.04368991293102"],[5,2,"0.068376642725676"],[5,3,"-0.019298538401432"],[5,4,"-0.045315659781382"],[7,0,"0.013146790724591"],[7,1,"-0.022142104533154"],[7,2,"0.031553814838928"],[7,4,"0.10781160755597"],[11,3,"0.081377107919573"]]],[[5,6,7,8,9],["2.8354330056737","4.9208277834914","3.5534419159736","2.6114669208108","2.2829661030856"],[[0,0,"-0.40302539543076"],[0,2,"0.00010698169194519"],[0,3,"-0.0092932177975233"],[0,4,"-0.013661779952434"],[1,1,"-0.0049595875623935"],[3,0,"-0.014319537678284"],[3,1,"0.084819201443766"],[3,2,"-0.028757603252443"],[3,4,"-0.010296672569906"],[4,3,"0.041757771520503"],[5,0,"-0.0051133453527219"],[5,1,"0.032457729164273"],[5,2,"0.059195776051"],[5,3,"-0.067627612991295"],[5,4,"-0.013641969635442"],[6,0,"-4.6418999509883e-05"],[6,1,"-0.00027884613066389"],[6,2,"0.0018049389560054"],[6,4,"0.11006716229904"],[7,0,"-0.007415308599586"],[7,1,"0.063316448088403"],[7,2,"0.14229671671438"],[9,3,"0.085229737575057"],[10,4,"-0.020816303310756"],[11,3,"0.27914550750243"],[13,4,"0.23898421509249"]]],[[2,4,5,6,7,8,9],["3.2828063351819","2.7500088399","3.3876661507386","6.3281176730594","4.9291245627991","3.7474276656615","3.3015672310065"],[[0,1,"-0.00060989024503658"],[0,2,"-0.32230463093685"],[0,4,"-0.0029480308703292"],[0,5,"-0.0064066736371548"],[1,3,"-0.0011572991201686"],[2,0,"0.029405547000022"],[2,2,"-0.042447206856632"],[2,6,"0.0050974035108376"],[3,0,"-0.00017302331333132"],[3,1,"0.0024157773331691"],[3,2,"-0.00806983815815"],[3,3,"0.066755194961216"],[3,4,"-0.020747847794963"],[3,5,"-0.0048410060098354"],[3,6,"0.00083030126186878"],[4,5,"0.045785419483901"],[4,6,"-0.019318421563999"],[5,0,"0.052646169179394"],[5,1,"-0.048680546610086"],[5,3,"0.043415640353712"],[5,4,"0.018350302213288"],[5,5,"-0.0093028227898794"],[6,0,"-0.041054802061826"],[6,1,"0.0028078930974523"],[6,2,"0.0057286722244393"],[6,3,"-0.0025359265566257"],[6,6,"0.051183683181806"],[7,1,"0.12890500796781"],[7,3,"0.019727618177473"],[7,4,"0.11619256756658"],[8,0,"-0.026661802449194"],[8,2,"0.0041088640859788"],[8,3,"-0.0083836274561175"],[8,4,"0.037440853220809"],[8,5,"-0.033832237244245"],[8,6,"-0.0085514962623558"],[9,0,"-0.20103305235771"],[9,2,"0.023594511325466"],[9,4,"0.049994721872227"],[9,6,"-0.0055464068153545"],[10,0,"-0.072011154422848"],[10,2,"0.0089325580819968"],[10,3,"-0.0085499785766155"],[10,4,"0.0015474893775122"],[10,5,"-0.017916829660596"],[10,6,"-0.073797078859591"],[11,1,"-0.148086708292"],[11,5,"0.12945910427198"],[12,1,"0.0068991750199843"],[17,1,"0.013228615259439"]]]]
PINS = {
    "south": "2010a7c15a8fe2c67f6c233671dc322060abdb6378c4723a81ca35650e556cde",
    "north": "c92a583e6964a0f604fa478582f9cfcbc1b6f31bf23e00dee7622a51c589b24a",
}
GATES = [(".982422", "353.69"), (".376954", "3.36525"), (".786134", "9.83149")]


def read_rows(directory):
    centers, radii = [], []
    for side, pin in PINS.items():
        path = directory / (side + "-five-complete-wave-cap-rows.npz")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == pin
        with np.load(path, allow_pickle=False) as data:
            assert tuple(data["shapeFull"]) == (5, 130)
            for source, target in [("centers", centers), ("radii", radii)]:
                array = data[source]
                assert array.shape == (5, 66) and np.isfinite(array).all()
                if source == "radii":
                    assert (array >= 0).all()
                target.extend([[Fraction.from_float(float(x)) for x in row] for row in array])
    return centers, radii


def verify(centers, radii, witness, limits):
    indices, scales, sparse = witness
    d = list(map(Fraction, scales))
    h = len(d)
    assert h == len(indices) == len(set(indices)) and min(d) > 0
    columns = [[] for _ in indices]
    input_row_sums = [Fraction(0)] * 66
    used = set()
    for k, j, text in sparse:
        assert 0 <= k < 66 and 0 <= j < h and (k, j) not in used
        used.add((k, j))
        x = Fraction(text)
        columns[j].append((k, x))
        input_row_sums[k] += abs(x)
    error = Fraction(0)
    for i, row in enumerate(indices):
        bound = Fraction(0)
        for j, column in enumerate(columns):
            center = sum(centers[row][k] * x for k, x in column)
            radius = sum(radii[row][k] * abs(x) for k, x in column)
            bound += abs(int(i == j) - d[i] * center) + d[i] * radius
        error = max(error, bound)
    assert error < Fraction(limits[0]) < 1
    gain = max(input_row_sums) * max(d) / (1 - error)
    assert gain < Fraction(limits[1])
    return dict(rows=indices, support=[k for k, x in enumerate(input_row_sums) if x],
                errorUpper=limits[0], rightInverseInfinityUpper=limits[1])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path, help="extracted artifact 16336155492")
    args = parser.parse_args()
    c, r = read_rows(args.directory)
    print(json.dumps([verify(c, r, w, g) for w, g in zip(WITNESSES, GATES)]))


if __name__ == "__main__":
    main()
