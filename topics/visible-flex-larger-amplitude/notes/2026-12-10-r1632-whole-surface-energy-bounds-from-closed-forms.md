# Two complete torus metrics and three energy bounds

All scripts use Python 3.12, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. The geometric data are precisely the broad R1607 binary inputs. Both integrals run over the entire torus.

## Choosing the tests

Use [forms.py](../scripts/r1632/forms.py), NumPy 2.2.6 and SciPy 1.15.3. Set DUAL_FORM to each selector from 0 through 7. On a $96\times128$ angular and meridian grid with 18 frame substeps, form the physical energy matrix on the indicated one-form and gradients of periodic functions. Solve the finite quadratic problem with leading coefficient fixed at one. Round all other coefficients to multiples of $2^{-26}$. Evaluate again on $180\times256$ with 32 frame substeps. The following four columns are sampled energies in order $dy,dx$ on the initial and then the terminal surfaces, with their own rounded corrections. The proof uses only word 2.

|word|K|J|initial y|initial x|terminal y|terminal x|
|---|---|---|---|---|---|---|
|0|1|1|3.71341784|0.27712562|3.47169559|0.30495147|
|1|2|1|3.68309340|0.27617449|3.45268670|0.30401636|
|2|2|2|3.66760816|0.27340562|3.44481433|0.29316766|
|3|3|2|3.66705997|0.27334168|3.44439153|0.29307096|
|4|3|3|3.66063408|0.27326018|3.41501731|0.29302954|
|5|4|4|3.66025446|0.27321652|3.41398421|0.29294618|
|6|6|5|3.66018583|0.27321607|3.41391794|0.29292937|
|7|8|6|3.66015117|0.27321519|3.41385342|0.29292715|

The trigonometric functions in the order of the integer coefficients in trial.json are
$$
 \cos(k\pi r-o\pi/2)\cos(2j q-p\pi/2).
$$
Use increasing $j=0,\ldots,J$, then $k=0,\ldots,K$, then $p=0,\mathbf1_{j>0}$ (only one value when $j=0$). For the $dx$ test $o=j\bmod 2$ and for $dy$ take $o=(1+j)\bmod 2$. Omit $k=j=0$ and all terms with $k=0,o=1$. The potentials transform by $+1$ and $-1$, respectively, under the quarter action $(q,r)\mapsto(q+\pi/2,-r)$. The forms have the same respective signs, making their energy densities quarter-invariant. No accuracy of the preliminary minimization is required.

## Integral enclosures

Run [integrals.py](../scripts/r1632/integrals.py) with NumPy 2.2.6 and python-flint 0.8.0, 128 bits. Use PERIOD_TEST from 0 to 27 and original.zip containing word 2 trial.json directly at its root. The original numerical artifact was 16438512799. The exact byte check identifies the used coefficients. The selected polynomials are entries 1 and 2 of the zero-based dyadic list. The third form has no correction.

For word $14h+i$ take endpoint $h=0,1$ and all angular panels with index congruent to $i$ modulo 14 among the 2520 equal panels of $[0,\pi/2]$. Enclose the actual closure parameters by $[1.53086,1.53099]$ and $[1.1121,1.1172]$ from the [R1628 walls](2026-12-10-r1628-physical-areas-and-directed-variation.md). Use its five normalized segments with panel counts $3,180,2160,180,3$ for each half. Both the prefix and suffix sums enclose $U,U_q$ by integrated interval rectangles with the intermediate primitive enclosed between the endpoint boxes. The second half reverses the sign of the velocity. With $t$ the local segment variable, write $r=(l+wt)/L_c$ for segment start $l$, width $w$ and total pre-density length $L_c$, adding one on the second half. Pull back a form $f_r\,dr+f_q\,dq$ to $a\,dt+b\,dq$ by
$$
 a=f_r w/L_c,\qquad b=f_q+f_r\,\partial_q r .
$$
For actual partials $V=X_t,W=X_q$ in the moving frame, set $p=(W\cdot V)/|V|^2$ and $H=|W-pV|/|V|$. Inverting the two-by-two Gram matrix gives the precise energy density
$$
 Ha^2+(b-pa)^2/H .
$$
The script checks both denominators throughout. It separately integrates $1/(4\pi^2 H)$ for the bare angular form. Every upper endpoint is printed with an enclosing radius. The [sum script](../scripts/r1632/combine.py) reads the original archives with gh api, checks all indices and dimensions, parses the upper endpoint enclosures back into Arb, and sums each of the two files of 14 contributions. Local reproduction can substitute the generated files in word order for these archive reads. The resulting upper bounds in script order (initial corrected, initial bare angular, terminal corrected, terminal bare angular) are $.274430684,.283162796,3.461240810,.309284673$. In particular the terminal corrected bound is the larger terminal bound.

## Original output digests

All digests below are SHA-256 of the raw outputs. The archive sum used run 48620885793, COHOMOLOGY=0, combined.json 375 bytes, db561e0d97aeb088d8a132dd9ef500bb73dfc8f81e27acaf61c183df844fa0cc.

Run 48617530167, trial.json by selector

- 0 db3dced8ee8da083e7d258d6287d675b01d9a611e9308b2c92a786b79c9e19ce
- 1 246c3ae6db0b28baa77074e8a2363de9bb9dc6535e04acb36cd051d4c74d58d1
- 2 66df4c0d05152c4ad2c939d54563d03b9030e3212cf87f39f8f33c4eb59101b2
- 3 c0aec31d262d25e756fa6a234b04cdbf9a05cfc60146b5809e5d7701f6a6fa62
- 4 ed2ad257c25a624e985126ba578181bddda94b6027622db7a7e6839e18cd7410
- 5 ca987e22a770de84b25778ac114e3de9488dfeb31f160d2197eb6fb2385c85c2
- 6 bf3d6d2c2c0ddfd35b058751b47f39564ced65915eceff2f42235f370267a2b4
- 7 fc880fce1f27d30dd2aca61ff88c9b128f28fce765185d020c09b90b1eb84baa

Run 48620216203, integral.json by selector

- 0 2211134febd252c0caff1e4178637e8fea721770093362e8e9ebf946807f425d
- 1 c48458f91b1f1b1465764f90f02a7b949e9df5c3fd42e14f3bcca7740978ee86
- 2 323882638e96e66ee81f854f49048a7e24089041f9955d35be0938a4807118a5
- 3 6b05bfca56e5413f347f962189c4eea3285b8a482af08a44f181cd3a3f28278f
- 4 324bb286dcceab51c0eacdd6ed386cb60e02db49514b12d93f3052e519c0a2f7
- 5 553c00e3bcd38ec3daab8f71f24bc08d3263fc512bca185853e7a744eaf60dca
- 6 2a1cd86948fe7da5c32a13fd46441961ab4837639753b8f2e88601003f71cd35
- 7 62b68b5884673a8007a81cf5fc09c1fd26092703b51370c6342a484cd41117a6
- 8 ae776c4bdf5e2ff07392eb44a677894dc1f40470dad169346b39bd7e6bf48c96
- 9 1f5575b8e9d5fd239cc3251b3e80e4ef3fbce311a5839ccfc7f24009895dc3da
- 10 8dc644579873d705a3acbdb4ad43ef6f6ef146759d0e4a213e26aa7934743901
- 11 c1effe7645988f055f191b37d5a43e062e85024d8a2982c1a1429eb718035f2e
- 12 25870d732c40721c165abf673d3a5b4309190b0433c2a6d31ebe352daa175419
- 13 99deb791ee84bfe68bd93d09c4fbc8d5e1f6277b2b8419578c5365d49a6c45e8
- 14 373c5c1cce0fbf4a20509858b4bef8d0c7e7df4ccf5e39719af245c5c46c38e9
- 15 92679560d81d17ab37b0ff3ce7c8002ba925ba021dc77d84696b6797682a8632
- 16 63ffba28ea2e777d992d275ec7238ba83dbedaec05a7a70f9a19c54b3c9ffe7e
- 17 d6190087ef627d69642c288a39ecb107cc3955d2d0a004380e1ee5be18dd7f5e
- 18 bd0ce80be15772fceb32af3695e942a52bfa193c8606e851a7213e645d092c2e
- 19 c1a8697472f8ce3d26b3895c01a9a293b132f63f00fc9a19c2c540a08d794993
- 20 345044ae266e8a6be72f72939267ca7bbcaea30478c0fc6ae89a117b774d539c
- 21 da5504415b7b83f69327602a82943073fc93f519b36c1ba092007afcec1e1c65
- 22 882086987b8c8f255ba549c11d9492ed3384377e8872b0d1ecc391eb23dbbfa5
- 23 1f3ed284eaff8c14d55a8d611a571bfa9dd48965b23297da9553e172bbb5274d
- 24 1d7636da020ea9ee56543bdc77cb0c8013816010e82a5a6887286efc19217f42
- 25 41071890dc652ce3abc164e945ad01c41bb41fe43b53a57afcd9fdd198b3ff93
- 26 3d75a6a4fe77a524b42be52147aa80fc5c1cf7ec49574abe7c5a6c9a335e5e2d
- 27 c63ef4041f9d778f3e365b0e73fadeb5286797e64b6d50c919e639c103f7dbe6
