# Full metric, free waist: whole-sphere development and trace solves

## Directed physical constants for [R1601](../results/R1601-the-full-connection-residual-controls-a-closed-fourfold-movie-and-its-tube.md)

[Transfer verifier](../scripts/r1601/transfer.py), Python 3.12 and python-flint 0.8.0 at 128 bits. Its propagation through the function cap_fields uses the R1600 formulas, now on a separate $1/384$ mesh from 0 to 12 for the integrands below. No previous geometry certificate or numerical terminal value is an input. Use the notation of [R1597](../results/R1597-the-diagonal-mirror-obstruction-on-a-full-fourfold-metric.md); $A=ds/dx$ and $r$ refer to the unpolarized meridian. The exact functions $D,H,T,W$ in this section have their R1597 meaning.

Set $d_1=e^2\eta^2$, $d_2=e^2[(3h/2)^2+4b^2/r^2]$, $d_3=d_1/(4V^2)$, $D_*=1+\max(d_1,d_2)$. The envelopes $a,b$ of R1601 (distinct from the two displacement profiles) can be taken as $\sqrt{1+d_1},\sqrt{1+d_2}$ by the explicit first derivatives. Since $\omega/r=\sqrt{DH}$, take $w=\sqrt{D_*(1+d_3)}$ and $\alpha=D_*-1+d_3$ by differentiating the squared sine and cosine. To compare the connections, take the Hessian of $F$ with the **base** connection. As in the cofactor calculation for R1597 this is
$$
 (N+eU\times N)II_0+eN\mathcal B .
$$
Here the tangential projection in the actual immersion measures the connection difference in the actual metric. Hence take
$$
 z_0=W\max(|Q|/A^2,1/r^2),\quad
 z_1=WT[\max(|Q|/A^2,1/r^2)+|P|/(Ar)],
 \qquad Z=\sqrt{D_*}z_0+e z_1 .
$$

**Length conversion.** The code accumulates an auxiliary $C_q^{(0)}=1+r(Z+3.1ab)$. It is the **triple** of this number that suffices as the true $C_q$ in the proof. Indeed the base mixed derivative is $r_s\partial_q/r$; its actual norm is at most $b$, not necessarily one. To bound $b$, note that the derivative of $t^3P_4(t^2)$ with respect to $t$ is $t^2$ times the Bernstein polynomial of degree four with coefficients $3p_i+2i(p_i-p_{i-1})$ (omit the second term at zero). Only index one is negative, $-.145$; the first three terms at argument $y$ sum to
$$
 (1-y)^2[4.3125(1-y)^2-.58 y(1-y)+7.98 y^2]\ge0 .
$$
Thus $0\le P\le B$, $P'\ge0$ on $x\ge0$. For $u=G'/G$, where $G$ is the inverse radius, $(u-P)'=-(u+P)(u-P)-3P'/2$ gives $u\le P$. Also $(u+P/2)'=3P^2/4+P(u+P/2)-(u+P/2)^2$ gives $u\ge-P/2$. Hence $hG^2\le1$, $hG\le1$, and the true envelope
$$
 b\le\sqrt{1+e^2(2.25+9 B^2/L^2)}<3.
$$
The actual mixed derivative in the bundle has norm at most $b+rZ+3.04rab$. Therefore use $3C_q^{(0)}$. Only the term $C_q i$ in $o$ is increased. All summands are nonnegative, so using **three times the entire reported H0**, leaving the other columns as reported, is safe. The displayed H0 bounds in R1601 include this factor.

### Tail, overlap and enclosure

For $x\ge12$ the terminal box and the scalar Riccati trap give
$.5<u<.6$, $r<.05$, $.56<P\le B$, $0\le P'<.001$ and $hG^2\le2$. Indeed the vector field points inward at the endpoints for $u$, and the last inequality follows also from the preceding argument. Thus $r(x+v)\le r(x)e^{-v/2}$ for $v\ge0$. Here
$$
 .5r\le A\le .61r,\quad |\eta|\le15r,\quad |b_{\rm profile}|/r\le8r,
 \quad T\le38,\quad W\le.5r^2 .
$$
In particular $a,b,w\le2$, $\alpha\le2$, $Z\le26$ and $C_q^{(0)}\le4$ by the displayed formulas, using $|Q|\le.34$. Direct integration gives
$$
 (i,l,j,o^{(0)},k)\le(2r^2,4r^2,2r^3,10r^3,5r^5).
$$
For instance the integrand for $o^{(0)}$ in $x$ is at most $16r^2(.61r)$. Here $o^{(0)}$ uses the auxiliary mixed bound. On the tail alone $j/r,j/r^2,2k/r^2$ are below 1 and the auxiliary first multiplier of (3) is below 2, safely within every tabulated upper bound (the cutoff is constant there).

On the finite tube the same Taylor recurrence for the inverse radius as in R1600 uses full-cell remainders. The monotone backward quadrature takes the newly enlarged $i,l$ even for the entire current cell before advancing $j,o^{(0)},k$. The opposite side of the waist reuses reflected coefficient envelopes and continues those same primitives. For $c=k_c/8$, set $c_1=.9375/c$, $c_2=1.45/c^2$, bounding the first two $x$ derivatives of the quintic by differentiation. The gradient bound is $c_1/A$, and the Hessian bound is
$$
 c_2/A^2+c_1(|A'/A|/A^2+1/(rA)+Z/A).
$$
All rounded integer upper bounds are rechecked by direct ball comparisons.

## Finite-amplitude correction on the same full nonrotational metric

[Trace solver](../scripts/r1601/trace.py), Python 3.12, numpy 2.2.6 and scipy 1.15.3, CODAZZI_CELL 0–2. Use the exact average $S_0$ and half-difference $S_1$ of the two common-metric endpoint second forms in R1597, with unit normals. Both tensors solve the actual linear Codazzi equations. At phase $\phi$ use
$$
 S_0+\cos(\phi)S_1+\text{correction}.
$$
The correction in the base orthonormal frame has components $\ell=H+\Re h$, $m=\Im h$, $n=H-\Re h$. This $H$ is half the **base** trace, not the physical mean curvature. Put $\partial_\tau=r\partial_s$, $p=r_s$, and $C_{ij}^k=r(\nabla^g-\nabla^0)^k_{ij}$ in that frame, indices 0 and 1. Codazzi reads
$$
 (\partial_\tau-i\partial_q+2p)h=(\partial_\tau+i\partial_q)H-C_1+iC_0 ,
$$
$$
 C_1=C_{01}^0 m+C_{01}^1 n-C_{11}^0\ell-C_{11}^1m,\qquad
 C_0=C_{00}^0m+C_{00}^1n-C_{01}^0\ell-C_{01}^1m.
$$
The connection difference is obtained by the same tangential projection as above. Only the last two terms couple the angular frequencies of the correction. Cosines and sines in $2j(q+\pi/4)$ separate the terminal mirror sectors. On the full northern half use polynomials in $v=\tanh(Bx/2)$ and collocate the first-order system on Chebyshev points excluding the pole. Nonpositive harmonics use all the differential rows; positive harmonics use the mixed waist constraint in place of the first row. In the sine sector eliminate the mean mixed waist row and fix the sine-two correction of the waist trace to zero to set the phase. At $\phi=\pi/2$ solve in just the mirror-even sector. This is a numerical approximation: pole regularity, the equations off grid, and continuous time are not consequences of the imposed rows.

Each of the three designs has three prescribed allocations with four nonzero phases at each allocation. The first two start at the receiver, the third starts near the initial end. Word 0 does not penalize the shape norm, the other two do. The held check is on a separate denser radial and shifted angular grid. Below are its last-allocation maximum absolute Gauss errors, complex first-order equation errors (in the displayed base scaling, **not** the invariant connection norm of R1601) and maximum absolute physical principal curvatures. These are finite samples only.

|word|radial degree|$J$|$\phi$|Gauss|Codazzi|curvature|
|---|---|---|---|---|---|---|
|0|36|8|4 pi/8|0.0756489|0.00804173|2.53288|
|0|36|8|3 pi/8|0.0812615|0.220867|2.54513|
|0|36|8|2 pi/8|0.0489858|0.379014|2.92387|
|0|36|8|1 pi/8|0.0140959|0.103410|2.91965|
|1|40|9|4 pi/8|0.0773432|0.00715168|2.53206|
|1|40|9|3 pi/8|0.0802788|0.206091|2.59964|
|1|40|9|2 pi/8|0.0427944|0.430323|2.90084|
|1|40|9|1 pi/8|0.0128165|0.119387|2.90306|
|2|42|10|1 pi/8|0.0118343|0.136018|2.91044|
|2|42|10|2 pi/8|0.0382222|0.471656|2.91170|
|2|42|10|3 pi/8|0.0726313|0.483124|3.19556|
|2|42|10|4 pi/8|0.0770601|0.0161314|2.63046|

No allocation gives a usable movie. In particular on the outgoing word the pi/4 Gauss error falls from .0704 to .0382 while the separate first-order defect rises from .216 to .472. This is not evidence of uniform convergence or a proof of nonexistence. The original word 2 stopped at the first derivative preflight because the seed had only the 109 even coordinates instead of the required 197. In the original source the first two lines under the branch testing whether prev is None in Cell.init were replaced by the single return of the even starter times sin(phase). The linked source appends zeros for the missing sector; the two completed words start with only the even sector and used those same initial values. The corrected run covered word 2 only.

## External data

Run 48569332368; words in increasing order.

bounds.json (SHA-256):

- 0: 73376b86b914b99b8fa4136080049fd0fb52eb29cdba64b1afb2720f8945ddcb

Run 48566867352; words in increasing order.

cells.json (SHA-256):

- 0: 1263e978103aa1a3d1bf1a08ef93f6944335f2b2374376572ed9b938442e4968
- 1: 4135e70287e29a1e0e30cd1bcc3bffb3cc1e0e93a41e0877567f4c621c5f10bb
- 2: no output

trace.npz (SHA-256):

- 0: b342b78a1e310f12a51ec37e5c4b0fecabea263e541ad76c59bb1e496f041c18
- 1: ed15b3c669c5baf3402e22504f688857c3e3ad4b2d90bfca44094d6e3008f675
- 2: no output

Run 48567274889; words in increasing order.

cells.json (SHA-256):

- 2: 28609d75da5c61f5a942aba9252df24b028ad4d7d0310306d937d09bd8663518

trace.npz (SHA-256):

- 2: f935362527acf2342254f3e61243042a2ef119123c7b866bf44a6e47372d38fa

