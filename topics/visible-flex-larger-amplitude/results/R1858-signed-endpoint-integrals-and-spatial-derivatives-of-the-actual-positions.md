# R1858. Signed physical endpoint totals and the spatial derivatives of the angularly normalized positions

## Differentiate the same maps

The two inputs are the saved 38-step and 48-step positions of R1824. They are the starting controls in R1854, before its new Gauss–Newton steps. The two separate physical matrices, parent hashes and fixed angular definitions are recorded in [R1854](R1854-continued-angular-inverse-gauss-newton-on-two-actual-spheres.md). Neither input is the R1808 polynomial sphere. No fitting step is performed in this audit.

Let $P,U,V,A,B,C$ be the true endpoint position and its derivatives in the order $1,\partial_x,\partial_q,\partial_{xx},\partial_{xq},\partial_{qq}$. For $W=-U\times V$, $E=U^2,f=U\cdot V,G=V^2$, integrate
$$
 \frac{W\cdot(GA-2fB+EC)}{2|W|^2},\qquad
 |W|,\qquad P\cdot W/3 .
$$
The mean curvature uses the signed second-form convention shown. Both signs of the meridional variable are evaluated explicitly. The angular grid has shift .419. The positive breakpoints are .07, .17, .33, .55, .84, 1.2, 1.8, 2.5, 3.4, 4.6, 6, 8, 11, 15, 20, 24. The Gauss order and angular count are increased together. Each difference below integrates the second density minus the first before summation.

| Word | Order | Angles | H difference | Area difference | Volume difference |
|---|---|---|---|---|---|
| 0 | 11 | 192 | 7.697140199938541e-16 | -9.397277133400443e-19 | 1.2711567658725633e-7 |
| 0 | 17 | 256 | -1.9991578245573018e-16 | -3.398677509163948e-17 | 1.271156769871924e-7 |
| 0 | 23 | 384 | -5.773196250660847e-16 | -2.714148552753698e-17 | 1.2711567721095417e-7 |
| 2 | 11 | 192 | 5.071989243830675e-16 | -5.0471181027707656e-17 | 1.2671792677586167e-7 |
| 2 | 17 | 256 | -2.8651051946360594e-16 | 4.50652410772874e-17 | 1.2671792719992874e-7 |
| 2 | 23 | 384 | -7.09291597725602e-16 | 2.9092024402048613e-18 | 1.2671792740196066e-7 |

The final first-end triples are respectively $(-19.324316145615324,26.855888508262137,10.848559678189114)$ and $(-19.33016378498097,26.87003048091459,10.857662017620207)$. The second volumes are 10.84855980530479 and 10.857662144338136. The absolute normalized Gram differences of the true endpoint pairs were below $1.5\cdot10^{-15}$ on these nodes. This is a consistency test of the two endpoint data sets.

At order 23 with 256 angles, the two-sided slabs $11<|x|<15$, $15<|x|<20$, $20<|x|<24$ give signed total-mean-curvature differences of $5.53839\cdot10^{-11},5.81770\cdot10^{-13},1.92501\cdot10^{-15}$ for word 0 and $5.52454\cdot10^{-11},5.80316\cdot10^{-13},1.92020\cdot10^{-15}$ for word 2. The small differences in the table depend on cancellation across the full integration range. The slabs are finite calculations. They supply no interval estimate beyond $|x|=24$ and do not prove exact equality of total mean curvature for the stored matrices.

## Independent check of the spatial jets

For each shifted latitude we rebuild only the raw positions and the target angular metric used in the position integral. Fourier reconstruction, the two speed primitives and the inverse defining the physical angle are evaluated at the shifted arguments. The fixed raw angular counts are 97 and 129, with primitive quadrature counts 293 and 389. The position evaluation does not use the supplied meridional derivatives. The comparison calculation does use those derivatives from the original base and endpoint jets.

The grid contains the six times $0,.1464466094067262,.2643016315870011,.5,.8535533905932737,1$, the 15 latitudes $0,\pm.31,\pm.44,\pm.46,\pm1.1,\pm2.7,\pm4.7,\pm5.4$, and 24 angles shifted by .317 of a grid step. For each of three increments the five-point first and second formulas have coefficients $(1,-8,0,8,-1)/(12h)$ and $(-1,16,-30,16,-1)/(12h^2)$. The mixed derivative uses the tensor product of the two first formulas. One five-by-five array of actual positions supplies all these derivatives.

| Word | h | Relative meridian jet discrepancy | Relative angular jet discrepancy | E discrepancy | Mixed discrepancy | G discrepancy | Curvature discrepancy |
|---|---|---|---|---|---|---|---|
| 0 | 0.0015 | 3.686754915914473e-8 | 1.1828941154235087e-9 | 2.083009920106349e-8 | 5.3008066832962326e-9 | 3.9236924820329477e-10 | 0.006898106335764043 |
| 0 | 0.00075 | 3.6945284219788475e-8 | 7.402627260668194e-11 | 2.0830859703835358e-8 | 5.330592087032237e-9 | 2.536082455151245e-11 | 0.0034452118679957344 |
| 0 | 0.000375 | 3.695162140539824e-8 | 5.048059800872762e-12 | 2.0834726055518615e-8 | 5.330406067268582e-9 | 6.9331207441791776e-12 | 0.00171869703608718 |
| 2 | 0.0015 | 2.0328155908968567e-8 | 2.152399076432805e-9 | 1.958349549191496e-8 | 3.97547229432289e-9 | 6.032626620466885e-10 | 0.005106071607253515 |
| 2 | 0.00075 | 2.0350230689773843e-8 | 1.35166126127264e-10 | 1.9582548027585744e-8 | 3.9640801904073915e-9 | 3.7836400679225335e-11 | 0.002547156481451207 |
| 2 | 0.000375 | 2.0347536774940824e-8 | 9.567637220062437e-12 | 1.9589385669149806e-8 | 3.96755002379653e-9 | 7.19801995785474e-12 | 0.0012676660847248389 |

Here the Gram discrepancies use the supplied position-jet metric for scaling. The other comparison, with the original target metric, gives the following maxima at the smallest increment.

| Word | E error | Mixed error | G error | Peak absolute principal curvature |
|---|---|---|---|---|
| 0 | 0.005122796736125035 | 0.0066791984367056126 | 7.210232411125617e-12 | 2.5893065969646076 |
| 2 | 0.005357554394837427 | 0.007999674363914244 | 7.724043626922139e-12 | 2.6086108867504567 |

The meridian discrepancy stays close to $2\cdot10^{-8}$ in the metric, even as the angle derivative discrepancy decreases. This is consistent with the inherited central base difference at .00031 limiting the comparison. The maximum curvature discrepancy approximately halves per halving. Cubic splines can be only $C^2$ across knots, so the formal high order of the stencils need not hold uniformly. These readings do not bound differentiation error on the entire body. They show that simply replacing the reported jets by independent spatial differences at the tested positions leaves large meridian and mixed errors. A precision claim down to $10^{-11}$ needs a different treatment of the base jets.

## Reproduction and full returns

The native trigger is 7556f43d4aea1c0a8c4b2b6c109696ce5dee80f4, workflow .github/workflows/larger-6b811939-actual-endpoint-space-audit.yml, blob 07573a73053064ba8705ad81b7916a4df3857f50. The script [endpoint_invariants.py](../scripts/r1858/endpoint_invariants.py) and the original material_arc_metric.py are pinned together in source package 522c3a94d758dd2ea59d1e19196e4e5a72994c91. Both jobs in [run 48744531685](https://github.com/Rogerhu12/math-research-public/actions/runs/48744531685) checked all three governing texts at 63ef384803b07e07be73be1da63dffcc848b3844.

| Word | Job | Artifact | ZIP bytes | ZIP SHA256 |
|---|---|---|---|---|
| 0 | 149844733856 | 16500482765 | 411786 | 264f61df4a09789558271a31b390016747707a2ab2f8fa6f765ab0c76cbed05a |
| 2 | 149844733352 | 16501001227 | 411507 | c5fe44257039bb9a6f1e83e25feeadbf00bee37b7698e8f130d93c6a18ad3216 |

The files named actual-endpoint-space-audit carry these identities.

| Word | Extension | Bytes | SHA256 |
|---|---|---|---|
| 0 | json | 8650 | b9942232d9134625d35de014c857a5e821846902fd12558c3e07aaff7bd5b2fa |
| 0 | npz | 405927 | 02959446106ef6de5973c7ffccdfe0f81cd4cfe7846aeaca3bb45bdf4d1505ba |
| 2 | json | 8641 | 614959ce3a8c95fe09236e4c5c40ffc4dfca770af43a420157086e35a5e30a6d |
| 2 | npz | 405837 | 1d47a70921d726c94e3efc4222d90e9deb1a2b48b57fa8d6f3448c4a51e9851d |

Each JSON file records the full matrix of its own physical input, all integration levels and slabs, and all six time readings per increment. The NPZ files retain the actual position, Gram and curvature arrays at the three levels and the reference spatial derivatives and curvature. All reported checks are finite and concern the explicitly named positions.
