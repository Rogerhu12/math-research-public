# Short positive turns in the curvature coordinate

This floating calculation starts with the physical seven-harmonic donor in R454. The [material port generator](2026-12-06-e68bc6c3-amplitude-seven-harmonic-shoulder-port.mjs) follows its $\kappa=.18$ negative shoulder to $w=1.67$ and then $\kappa=.9$ to $w=1.701165713$. The latter new continuation and subsequent change to $k>0$ are candidate computations. A smooth transition and error bounds on the resulting annulus are still required.

In the conformal time and notation of [R459](../results/R459-a-full-circle-curvature-budget-for-an-ordinary-reflecting-waist.md) put $q=\langle Q\rangle_\theta$. For $k>0,\ Q>0$ use $y=q^{-1}\int_0^\theta Q\,d\theta'$, $A=(P+i\sqrt k)/Q$, and the odd primitive $J_y=|A|^2-\langle|A|^2\rangle_y,\ J(0)=0$. The symmetric origin gives $P(0)=0$. One obtains
$$
 y_\tau|_\theta=P/q+uJ,\quad q_\tau=u q\langle|A|^2\rangle_y,\qquad
 A_\tau|_y+(uJ+i\sqrt k/q)A_y=
 -u(\operatorname{Re}A+A|A|^2)+(k'/4k)(A-\overline A).
$$
Indeed $S=Q|A|^2$ and $S_\theta-A P_\theta=Q\overline A A_\theta$. These identities and the two Codazzi equations give the displayed system, while $\theta_y=\operatorname{Im}A/\langle\operatorname{Im}A\rangle_y$ recovers the material angle. The imaginary transport speed is constant in angle. Positive elliptic Cauchy evolution still amplifies angular modes in one Fourier direction.

Starting in the topic notes directory, use the following commands to regenerate an ordinary JSON port in the companion program's format.

~~~sh
node --input-type=module <<'JS'
import {physicalPort,continuePort} from './2026-12-06-e68bc6c3-amplitude-seven-harmonic-shoulder-port.mjs';
import {writeFileSync} from 'node:fs';
const a=physicalPort(1.67,.18,undefined,1024,1024,48);
const b=continuePort(a,1.701165713,.9,1024,1024,48);
writeFileSync('/tmp/whole-turn-input.json',JSON.stringify(b));
JS
python 2026-12-06-e68bc6c3-positive-curvature-label-turn.py /tmp/whole-turn-input.json /tmp/whole-turn-output.json --modes 120 --time .0075 --k .7 --ramp 0
~~~

The [numerical source](2026-12-06-e68bc6c3-positive-curvature-label-turn.py) propagates the full sampled material frame radially and checks it against the integral of the angular frame equations. The output includes 1024 material $Q,P,S,\partial_\theta P,\partial_\theta^{-1}P$ values and 257 complete $(F,U,V,N)$ frames on the fundamental eighth. The table records the endpoint quantities using 120 Fourier modes of $4y$. The shape maximum is sampled along the full positive strip. The support difference is for the terminal parallel alone, with unit tilt proportional to $(1,0,-.4)$ and its $\pi/4$ turn.

| $k(\tau)$ | End time | $Q_{\min}$ | Full-strip shape peak | Admissible switch $k$ at $L=5.553$ | Unit support difference | Radial/angular frame discrepancy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $.7$ | .0075 | .11688 | 4.6048 | 1.1090 | .31546 | .0000147 |
| $.7$ | .012 | .13056 | 4.6053 | 1.2419 | .31594 | .0000756 |
| $.7+26\tau$ | .012 | .13851 | 4.6305 | 1.3171 | .31604 | .000104 |

The allowable switch is the minimum of $wL[Q-P^2/(wL-Q)]$, with $wL>Q$ on the tested circle. The 64, 86, 120 mode calculations for the first row give respective $Q_{\min}$ of .116963, .116918, .116884. At longer times the high modes start to disagree. Direct propagation to .03 on this input is unreliable.

The smaller-amplitude inlets in R459 use $E=3.4,\ f=.022d,\ b=.121d$, a fresh physical period root $a$ at the inner cut, and zero additional boundary harmonics. For $d=.86,.80$ the floating roots are $1.5669113906699488,\ 1.5644427036665325$; the two negative shoulders end at the same radii as above. At the resulting inlets, the quantities $(A,B)$ in (1) of R459 are approximately $(.097168,2.26396)$ and $(.062210,1.76810)$. The corresponding switch limits are 1.35534 and 1.58308. The original donor gives $(.290770,4.28831)$ and limit .83772. Each changed inner metric needs its own exact cap and global geometry check.

