# One fixed auxiliary CM fiber realizes the exact original length with uniformly bounded digits and separates every auxiliary label

Keep the fixed curve $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathcal O_K$. Use the [fixed genuine table](2026-12-13-prescribing-arbitrary-fixed-entries-of-the-true-tame-table-independently-of-its-formal-jet.md) $U_a$ on its positive-density ray with $U_1=1$, fixed denominator $b$, and unit linear coefficient of the dual function. Take $q=\rho\bar\rho$ one fixed good split auxiliary prime, away from the old denominators, with $q\ge7$. All assertions below hold at every sufficiently large study mark on the ray. There is no density-zero exclusion from a geometry-of-numbers estimate.

For every $m\ge1$, the least nonzero Eisenstein integer $H_m$ in the marked row residue is an actual full sum over the primitive labels of the single cyclic CM kernel $A[\pi\rho]$, using one fixed auxiliary function and one polynomial of degree $O(\log p)$. Its coefficients, including all the original lifts, have absolute value $O(p^{m/2})$; the polynomial correcting the sum after division by $\pi^m$ has all coefficients in a fixed finite subset of $\mathcal O$. Every auxiliary trace used in the sum is an Eisenstein integer. All $q-1$ actual auxiliary readings of the correction can be required to be pairwise distinct modulo every prime above $p$ in the fixed auxiliary field. These statements hold in **both** exact length cases,
$$
 \begin{cases}
 0<|H_m|\le p^{m/2}/\sqrt3,&v_\pi C_p(p)<m,\\
 |H_m|=p^{m/2},&v_\pi C_p(p)\ge m .
 \end{cases}                                                        \tag{1}
$$
Here $C_p$ is the original series of the [usual-primary comparison](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md). The bound on coefficients is in the displayed polynomial representation. Combining its powers by evaluation at an individual torsion label can increase the absolute value of that label's effective coefficient.

## A fixed integral auxiliary trace

Let $\mathcal T=A[\rho]\setminus\{O\}$, of size $g=q-1$. There is a fixed $h\in K(A)$ regular at $\mathcal T$ for which the values $h(T)$ are distinct algebraic integers divisible by $g$, with a unique value of greatest complex modulus $R>1$ in the chosen embedding. Indeed take a linear combination of $x,y$ separating this finite set, avoiding finitely many forbidden coefficients. Clear all its values by a fixed integer. Translate by a large Eisenstein integer in a direction exposing a unique one of the finitely many distinct values: choose a direction giving distinct real projections, which makes the squared norms after translation distinct for a sufficiently long translation. Finally multiply by $g$. The nonempty Galois-stable set $\mathcal T$ lies in the fixed field $L=K(A[\rho])$.

Define
$$
            V_j=\frac1g\sum_{T\in\mathcal T} h(T)^j,\qquad V_0=1.
$$
Every $V_j$ is in $\mathcal O$, by Galois stability and the divisibility by $g$ for $j\ge1$. Since exactly one value has modulus $R$, there are positive fixed constants bounding $|V_j|/R^j$ above and below for all sufficiently large $j$. This applies equally when the largest value is not real. For each $z\in\mathcal O$ there is consequently a polynomial $P_z$ with
$$
 \frac1g\sum_{T\in\mathcal T}P_z(h(T))=z,\qquad
 \deg P_z\le \frac{\log^+|z|}{\log R}+O(1),\qquad
                      \max_j |[X^j]P_z|\ll 1 .                       \tag{2}
$$
To see this start at a sufficiently large index $J$ with $|z|\ll |V_J|$, then round the complex quotient by $V_J$ to a nearest Eisenstein integer. The remainder has modulus at most $|V_J|/\sqrt3$. Consecutive ratios of absolute values are bounded past a fixed starting index, so iterating down to that index only requires bounded Eisenstein coefficients. The final remainder has bounded modulus and is itself an Eisenstein integer; use $V_0=1$. This also covers bounded $z$. The implied constants throughout depend only on the fixed auxiliary data.

For all sufficiently large $p$ the distinct values $h(T)$ stay distinct modulo all primes of $L$ above $p$, by the finitely many nonzero differences. Adding $\lambda(X-V_1)$ in (2) preserves the full auxiliary trace. A particular pair $T\ne T'$ at a particular place above $p$ excludes at most one rational residue $\lambda\bmod p$ if the two corrected values are to remain distinct. Thus a fixed interval of more than $[L:\mathbf Q]\binom{g}{2}$ integers contains a simultaneous choice at all large $p$. This preserves the uniform coefficient bound. In particular the actual auxiliary reading after this adjustment has trivial stabilizer under translations of the multiplicative label group. No inference that its prescribed full trace avoids a residue follows from this separation.

## The original angle on one mixed primitive kernel

From the [additive Fourier width and the balancing before the three-column step](2026-12-13-exact-eisenstein-lengths-for-the-original-first-derivative-with-simultaneous-short-teichmuller-lifts-on-a-positive-density-ray.md), take initial lifts $\beta_a^{(0)}\equiv\omega(a)\bmod\pi^m$ with
$$
 |\beta_a^{(0)}|\ll p^{m/2},\qquad H^{(0)}=\sum_a\beta_a^{(0)}U_a\in\mathcal O,
 \qquad |H^{(0)}|\ll p^{m/2}\sqrt p(1+\log p)^4 .
$$
The fixed old clearing is incorporated in those lifts at the uncontrolled entries. This preliminary balancing holds throughout the ray. Choose $H_m$ the least nonzero representative of $H^{(0)}\bmod\pi^m$ and set $z=(H_m-H^{(0)})/\pi^m$. The original valuation identity and the covering radius of the Eisenstein lattice give (1), and $|z|\ll\sqrt p(1+\log p)^4$. Formula (2) gives the actual sum
$$
 H_m=\frac1g\sum_{T\in\mathcal T}\sum_a
       \left(\beta_a^{(0)}+\mathbf1_{a=1}\pi^m P_z(h(T))\right)U_a.   \tag{3}
$$
The term involving $P_z$ is multiplied by $U_1=1$. Each coefficient evaluated at any auxiliary label remains congruent to its individual original $\omega(a)$ modulo $\pi^m$. All polynomial coefficients in the parentheses have size $O(p^{m/2})$. The auxiliary polynomial takes algebraic integer values. Its full trace divided by $g$ is the true integral correction $z$; $g$ and all auxiliary fields are fixed as $p,m$ vary.

The product $A[\pi]\setminus\{O\}$ times $\mathcal T$ is the entire exact-annihilator locus in $A[\pi\rho]$ under addition. The inverse maps are its two integral Chinese-remainder endomorphism projections. Thus expanding the old $U_a$ realizes (3) on a single primitive mixed kernel, without any assumption on the intersection of division fields. The preserved marked coefficient is the original first-derivative row. The auxiliary powers separate actual labels while their trace can be prescribed on either side of (1). No claim is made that these powers constitute a primitive auxiliary character quotient.

## Fixed pole order in exchange for the auxiliary conductor

A different realization keeps a fixed pole order as $p$ varies. Fix $d\ge2$. Choose a nonzero torsion point $P$ at which $\partial^{d-2}x(-P)\ne0$ and is finite, possible since the function is nonzero and has only finitely many zeros and poles. Average the translates
$$
       \frac{\partial^{d-2}x(Z-P')}{\partial^{d-2}x(-P')}
$$
over its Galois orbit over $K$, obtaining $F\in K(A)$ with $F(O)=1$. Its poles are the fixed orbit points, of order $d$. Choose one fixed good split auxiliary generator $\rho$ congruent to one modulo their common order, prime to that order and the old data. The complex multiplication trace identity gives
$$
                   \sum_{[\rho]T=Z} F(T)=\rho^d F(Z).
$$
For $x=\wp$ this follows by differentiating the completed zeta distribution, and further derivatives contribute one factor of $\rho$ apiece. The pole translations are fixed by $[\rho]$. Put $B=\rho^{d-1}$. For $\mathcal T_s=A[\rho^s]\setminus A[\rho^{s-1}]$ and $1\le j\le s$, the full sum of
$$
             F_{s,j}(T)=q^{j-s}\rho^{-j}(1-\rho^{-d})^{-1}
                                F([\rho^{s-j}]T)
$$
on $\mathcal T_s$ equals $B^j$. Indeed the exact level $j$ sum before normalization is $\rho^{dj}(1-\rho^{-d})$ and each label has $q^{s-j}$ preimages. Put $F_{s,0}$ equal to the constant $1/\#\mathcal T_s$, of sum one. These normalized functions have only fixed prime support in their external scalar denominators. At the study places they are integral for large $p$: the fixed poles of order prime to $q$ stay distinct from the $q$-power labels on good reduction away from that torsion order, and fixed model denominators suffice.

Successive Euclidean division by $B$ expresses every $z\in\mathcal O$ as $\sum_{j=0}^s d_j B^j$ with bounded digits $d_j$ and $s\le\log^+|z|/\log|B|+O_d(1)$. Choose one extra final position, so its initial digit is zero, and add the identity $B^s-BB^{s-1}=0$. Then $d_s=1$ and the digits remain bounded. For bounded $z$ a fixed sufficiently large $s$ can be used. Substituting $\sum_jd_jF_{s,j}(T)$ for the auxiliary correction (using sums, not averages, and the background $F_{s,0}$) gives another exact realization on the entire primitive locus in $A[\pi\rho^s]$. The auxiliary degree satisfies
$$
                 q^s\ll_d\bigl(p(1+\log p)^8\bigr)^{1/(d-1)}.         \tag{4}
$$
Consequently any prescribed positive power of $p$ bounds the auxiliary degree for large $p$ once the fixed pole order is chosen sufficiently large.

The added function $F_{s,s}-B F_{s,s-1}$ has zero sum on **each** fiber of $[\rho]$ for $s\ge2$, by the trace identity. For a fixed nonzero $S\in A[\rho]$ the difference of its readings at $T+S,T$ is the fixed unit scalar $\rho^{-s}(1-\rho^{-d})^{-1}$ at the study place times $F(T+S)-F(T)$. All lower terms in the correction have zero difference there. The latter fixed rational function is nonzero: translation by $S$ does not preserve the old pole set, whose points have order prime to $q$. At every sufficiently large study prime it has nonzero reduction of bounded degree. The primitive $q$-power labels remain distinct and avoid the poles under reduction for $p\ne q$. Hence all but $O_d(1)$ of the labels give a study-adic unit difference, with a constant independent of $p,s$. For $s$ growing, this is an asymptotically full proportion. The choice of the extra position may also always be increased to the cutoff coming from the uniform upper bound on $|z|$, so that $s$ grows even for bounded $z$ while (4) persists.

## A bounded number of actual auxiliary row tables

Alternatively take a fixed integer $l\ge1$ and choose $l$ distinct auxiliary marked primes from the same fixed ray as the study prime, all with norm comparable to $(p(1+\log p)^8)^{1/(l+1)}$. Such choices exist for every sufficiently large $p$ by the prime number theorem for the fixed ray. At each use its actual original-row columns $U_1(q_i)=1,U_2(q_i)=\rho_i$. Divide $z$ successively by $\rho_1,\ldots,\rho_l$ in $\mathcal O$, with nearest representatives for the remainders. This gives
$$
               z=\sum_{j=0}^l d_j\prod_{i=1}^j\rho_i,\qquad
       |d_j|\ll_l p^{1/(2(l+1))}(1+\log p)^{4/(l+1)} .
$$
For $j<l$ this is the ordinary remainder bound; for the final quotient divide the starting bound on $|z|$ by the first $l$ moduli and sum the bounded geometric errors. Every displayed product is a selected entry of the tensor of these $l$ original auxiliary tables. All are integral without further clearing. The primitive mixed kernel is now squarefree and the additional degree is $O_l((p(1+\log p)^8)^{l/(l+1)})$. This last construction uses original-row factors only, and distinguishes their bounded number from the growing pole degree of the fixed-fiber polynomial in (3).
