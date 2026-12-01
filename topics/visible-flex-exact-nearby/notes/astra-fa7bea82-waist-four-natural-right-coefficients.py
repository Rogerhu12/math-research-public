"""Enclose the four signed phase-kernel moments needed by the propagated physical columns."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canon(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':')) + '\n').encode()


def exact(x):
    x = Fraction(x)
    return arb(x.numerator) / x.denominator


def receive(path, size, digest):
    data = path.read_bytes()
    assert len(data) == size and sha(data) == digest
    return json.loads(gzip.decompress(data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, required=True)
    args = parser.parse_args()
    work = args.work
    ctx.prec = 160
    ctx.cap = 12
    terminal = receive(work/'four-natural/original-terminal-cover.gz', 143466,
                       'd2e9f2479dc677694c8e84945ac1787f6a5366446d4fd30eac5b3c3008ecc1ae')
    kin = receive(work/'source/topics/visible-flex-exact-nearby/notes/phase_small_consumers_ci/run-43586895661-1/consumers/post48.json.gz',
                  20486, 'a44d6a6b2d0bad07d60e323142fd266b8dd91a645afa9d306fe22c8794a84f60')
    phase = terminal['exact_terminal_phase_state'][1]
    sn, cn = [list(map(exact, kin['exact_postcomposition_' + t + '_coefficients']))
              for t in ('sine', 'cosine')]
    assert len(phase) == 129 and len(sn) == len(cn) == 48
    nodes = 8192
    poly = [acb(0)] * nodes
    for j, phase_coefficient in enumerate(phase, -64):
        poly[j % nodes] = acb(*map(exact, phase_coefficient))
    angles = []
    for t, h in enumerate(acb.dft(poly, inverse=True)):
        a = h.real * nodes + arb.pi() * t / (2 * nodes)
        z = acb(0, 4 * a).exp()
        w = z
        y = a
        for s, c in zip(sn, cn, strict=True):
            y += s * w.imag + c * w.real
            w *= z
        angles.append(y)
    modes = list(range(97, 101))
    roots = [acb(0, -2 * arb.pi() * t / nodes).exp() for t in range(nodes)]
    twiddles = [[roots[(t*j) % nodes] for t in range(nodes)] for j in modes]
    rho = (arb(5831714953207175) + arb(5).sqrt()) / 21212218271020390
    beta = exact('18.478324305027005').union(exact('18.478338742519616'))
    rows = {}
    threshold = exact(Fraction(1, 256))
    den = 1 << 85
    def lower(z):
        return int((z.lower() * den).floor().unique_fmpz())
    def upper(z):
        return int((z.upper() * den).ceil().unique_fmpz())
    for k in range(97, 2241):
        d = 2 * abs((arb.pi()*k*rho + (beta/(2*k)).atan() - arb.pi()/4).sin())
        assert d > 0
        g = min((1 / (2*k*d)).upper(), exact('.573').upper())
        if g <= threshold:
            continue
        values = [acb(0, 4*k*y).exp() for y in angles]
        moments = []
        for j, tw in zip(modes, twiddles, strict=True):
            z = sum((v*u for v, u in zip(values, tw, strict=True)), acb(0)) / nodes
            alias = 2*((-nodes+j+exact('1.026')*k)/64).exp()/(1-(-arb(nodes)/64).exp())
            disk = acb(arb(0, alias.upper()), arb(0, alias.upper()))
            z += disk
            moments.append([lower(z.real),upper(z.real),lower(z.imag),upper(z.imag)])
        rows[k] = [upper(g), moments]
    assert len(rows) == 128
    data = canon(dict(source=sha(Path(__file__).read_bytes()), denominator=den, nodes=nodes,
                      modes=modes, dangerous=rows, range=[97,2240]))
    dest = work/'four-natural/right-kernels.json'
    dest.write_bytes(data)
    print(len(data), sha(data), flush=True)


if __name__ == '__main__':
    main()
