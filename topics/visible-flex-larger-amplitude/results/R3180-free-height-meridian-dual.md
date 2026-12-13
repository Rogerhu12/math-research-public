# R3180. A finite directional dual with free normal heights and arbitrary angular dependence

Take the original R3116 movie $P$ with $X=F_0$ fixed. At knot 19 write the R3176 price in ppb and the R3092 tangent field in units of $10^{-9}$. Allow a different real height at each point, with no bound or relation between them. The following lower bounds then apply a fortiori to the R3172 and R3176 programs, including arbitrarily high polynomial degrees in time.

## What is restricted on a meridian

Use shoulder coordinates $x,q$. Put
$$
 e_1=X_x/|X_x|,\qquad
 e_2=\frac{X_q-(e_1\cdot X_q)e_1}{|X_q-(e_1\cdot X_q)e_1|}.
$$
Write $V=u e_1+v e_2$ in the chosen units. On the indicated open radial interval require that at each longitude near the specified one the two scalar functions of $x$ are polynomials of degree at most $D$. Their coefficients are arbitrary $C^1$ functions of longitude. The test only uses that $u,v,u_q,v_q$ are polynomials of that degree on the given meridian, so it also applies to one-sided limits at angular subdivision lines. The norm bounds are $|V|\le20$, $\|dV\|\le100$. Outside the indicated region there is no polynomial restriction.

Write $A=1/|X_x|$, $C=1/|X_q-(e_1\cdot X_q)e_1|$, $B=-AC(e_1\cdot X_q)$ locally. The initial orthonormal frame in parameter space is $E_1=A\partial_x$, $E_2=B\partial_x+C\partial_q$. The connection form is
$$
 \omega_\alpha=e_2\cdot X_{x\alpha}/|X_x|,\qquad w_j=\omega(E_j).
$$
The tangent components of $dV$ in a direction $E$ are $(E u-\omega(E)v,E v+\omega(E)u)$. Thus in the order $11,12,22$ the symmetric contribution $-D(V)$ is
$$
 \begin{pmatrix}
 -2Au_x+2w_1 v\\
 -w_1u+w_2v-Bu_x-Av_x-Cu_q\\
 -2w_2 u-2Bv_x-2Cv_q
 \end{pmatrix}.
$$
At each chosen radial interpolation node both scalar values have modulus at most 20 and both angular derivatives have modulus at most
$$
 H(x)=100|X_q|+20|\omega_q|.
$$
These bounds follow just from the tangent budgets.

## Pointwise elimination by trace duality

Identify a symmetric matrix $Z$ with
$$
 \Phi(Z)=((Z_{11}+Z_{22})/2,(Z_{11}-Z_{22})/2,Z_{12}).
$$
The spectral norm is the absolute first component plus the Euclidean norm of the last two. Compute the unnormalized triple product $T$ in the same frame from the actual two-jet of $P$. Put $(m,s,t)=\Phi(T)$ here. For any $a=(a_0,a_1,a_2)$ with
$$
 |a_0|\le1,\qquad a_1^2+a_2^2\le1,\qquad a\cdot(m,s,t)=0
$$
the absolute scalar $|a\cdot\Phi(G-D(V))|$ is a lower bound on the directional price, even with an arbitrary free normal height. The same annihilation holds for the normalized second form. The program uses $( -s\cos\theta-t\sin\theta,m\cos\theta,m\sin\theta)$ divided by its dual norm at six angles, when nondegenerate. It also uses $(0,-t,s)/\sqrt{s^2+t^2}$, and where $s^2+t^2>m^2$ the two exact rows having first component one and the other components
$$
 \frac{-m(s,t)\ \pm\sqrt{s^2+t^2-m^2}\,(-t,s)}{s^2+t^2}.
$$
Omit degenerate choices. An extra common division by $1+10^{-16}$ permits strict checks on the row norms. Orthogonality holds symbolically by construction. A finite collection of these rows suffices for lower bounds regardless of its angular resolution.

## The integer certificate

Choose $D+1$ distinct binary64 radial nodes from the list of labels on one meridian. Use the values of each of $u,v,u_q,v_q$ at the nodes as the $4(D+1)$ unknowns $y_k$. Use the polynomial cardinal functions to evaluate the four quantities and use the differentiated functions for $u_x,v_x$ at any test point. These are exact formulas in the indicated space. For each dual row this gives a scalar $r_j+\sum_k J_{jk}y_k$.

For any signed integer weights $z_j$, with $S=\sum_j|z_j|>0$, a lower bound on the whole price is
$$
 \frac{\sum_j z_j r_j-\sum_k M_k|\sum_j z_j J_{jk}|}{S}, \tag{1}
$$
where $M_k$ equals 20 or the corresponding node bound $H$. Indeed sum the signed tests and bound each remaining coefficient using its own size limit. This charges the actual dual residuals. It requires neither optimality nor exact equilibrium of the proposed weights.

The program uses a floating point linear program only for proposing the $z_j$. It then evaluates (1) using 320-bit Arb on the raw arrays of the [R2300 contact calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48995238459/job/150698750186). In addition to the first derivatives, the old quintic and every spectral word are differentiated twice. In the correction it differentiates both cutoff factors, the exact cubic basis and each trigonometric mode. At the knot the degree-six background equals $F$, so this computes the actual second form on $P$. The same frame also occurs on $P_0$. No spatial interpolation of the metric or of the second form is involved. The output gives the ordered radial nodes, the exact input longitude and radial support, and triples of test-label index, row index and signed weight for every nonzero mass.


## Reproduction and radial resolution

[Source](https://github.com/Rogerhu12/math-research-public/commit/6028939a04ed1ae44b3157ca50bd490a08a6db82) for [run 49077364527](https://github.com/Rogerhu12/math-research-public/actions/runs/49077364527/job/150964342076) takes the three binary64 longitudes
$$
 .2610577919340639,\quad .31812581186426714,\quad .742334294570137 .
$$
For the whole shoulder from 0 to 3.2 the certified lower bounds in ppb are

Degree | First | Second | Third
---:|---:|---:|---:
3 | .72264 | .75315 | 1.27661
5 | .64309 | .47112 | 1.23850
15 | .29854 | .31173 | .43255
31 | .23886 | .23742 | .22831
63 | .17007 | .15130 | .08853
95 | .11989 | .10162 | .07503

The first meridian also gives $.06255$ ppb already on $[0,.18313427544607022]$ at degree 31 and $.06546$ on $[0,.05513427544607022]$ at degree 15. On the third meridian $[1.6100566316172364,1.9300566316172363]$ gives $.01071$ at degree 31. For instance that last certificate uses 69 signed masses, with constant term above $.0124686$ and residual charge below $.00175006$. All displayed interval endpoints denote the stated binary64 inputs.

These bounds locate regions requiring fine radial resolution even when arbitrary heights are free. In particular a single polynomial of degree at most 95 on the entire shoulder in this frame cannot meet the reduced $.01$ ppb price. The argument does not bound finer piecewise spaces, or a general nonlinear change of position. Artifact 16663295404 contains `fullstep-meridian-duals.json` with SHA-256 `328465712cfe3e59fab8326bfff334d4a8294e16e67d463ad20704cf83dfd2c5`.
