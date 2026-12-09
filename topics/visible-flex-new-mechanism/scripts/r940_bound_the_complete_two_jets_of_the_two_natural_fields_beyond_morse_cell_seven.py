"""Directed checks for new derivative bounds. All previously certified ODE inputs are reused."""
import json
import sys
from pathlib import Path
from flint import arb,ctx


def main():
    cfg_path,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfg_path.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['precision']
    A=arb(10)**(-20)
    rows={}
    def test(label, lhs, rhs):
        if not lhs<rhs:
            raise ArithmeticError((label,lhs,rhs))
        rows[label]=[str(lhs.upper()),str(rhs.lower())]

    # Relative Volterra control, including the far-right t -> 0.
    M0=arb(33)/16
    err=9*A*M0/(1-9*A*M0)
    test('relative derivative ratio for all m <= 9',(1+7*err)/(1-7*err),arb(2))
    test('u_i reciprocal',1/(1-err-A**3),arb('1.001'))
    # Bound A*|f_X/V| after converting the terminal normalization to |f_n|.
    ratio=arb('1.001')*(2*9*A+2*9*3*100*A+300*100)
    test('inner normal derivative scaled by A',ratio,arb(31000))
    test('ramp value scaled',3/(1-arb('.00045')*A),arb('3.01'))
    test('ramp derivative scaled by A^-4',200+arb('3.01')*9*arb('.01')*A,arb(201))
    test('ramp derivative divided by V scaled by A',arb('1.001')*201*100,arb(21000))
    test('absolute cell second derivative scaled by A^6',
         12*100*(31000+9*4*A/arb('.99')),arb(10)**8)
    # |r^m| and |r^-m| on [.99,1.01].
    test('upper radius power',arb('1.01')**9,arb('1.1'))
    test('inverse radius power',arb('.99')**(-9),arb('1.1'))
    test('normalized join flux divided by w scaled by A',
         arb('1.1')**2*(1+3*A)/(1-arb(10)**(-24))*arb('.35')*2000/arb('.009'),arb(300000))
    test('wide ratio lambda_old*A_next/lambda_next',
         arb('1.001')*(-64+arb('2.5')*(arb(8).sqrt()**3)).exp(),arb('.001'))
    test('wide physical slope in lambda_next/A_next units',
         12*arb('.001')+12*A+arb('2.1'),arb(100))
    test('wide second derivative coefficient',arb(300000)*100/arb('.009'),arb(10)**10)
    test('deep middle log slope coefficient',4*5/arb('.0099'),arb(2100))
    test('deep left germ coefficient',arb('1.02')/arb('.01')**2,arb(11000))
    test('deep right germ coefficient',arb('1.5')*arb('1.01')/arb('.18')**2,arb(100))
    test('deep second derivative coefficient',arb(300000)*2100,arb(10)**10)
    # Powers of the exact A_n, including the .999 multiplicative enclosure.
    cell_constant=(arb(10)**8/arb('.999')**6).log()
    wide_constant=(arb(10)**10/arb('.999')**7).log()
    deep_constant=(arb(10)**10/arb('.999')**13).log()
    peaks=[(-1.,0),(-1.,0)]
    for n in range(7,36):
        k=arb(n)
        f=-2*k**3/3+3*k**2-k/3+84+k**2*k.sqrt()-arb(7)**2*arb(7).sqrt()+(k-7)*(2000/(arb('.99')*12)).log()
        for j,val in enumerate([f+cell_constant+6*k**2,f+wide_constant+(k+1)**2+6*k**2]):
            test(f'finite {j} cell {n}',val,arb(920))
            if float(val.upper())>peaks[j][0]:
                peaks[j]=(float(val.upper()),n)
    test('large wide polynomial at 36',-arb(36)**3/2+10*arb(36)**2+7*arb(36)+26,arb(0))
    test('large deep polynomial at 200',-arb(200)**3/2+16*arb(200)**2+30*arb(200)+37,arb(0))
    test('large deep constant',deep_constant,arb('24.1'))
    test('full Cartesian conversion reserve',arb(920)+arb(10**5).log(),arb(1100))
    rec=dict(checks=len(rows),max_finite_log_rounded=peaks,individual_bounds=rows,precision=ctx.prec)
    (out/'directed-two-jet-bounds.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('DIRECTED_COMPLETE_MORSE_TWO_JETS',len(rows),peaks,'natural_log_world_bound',1100,flush=True)


if __name__=='__main__':
    main()
