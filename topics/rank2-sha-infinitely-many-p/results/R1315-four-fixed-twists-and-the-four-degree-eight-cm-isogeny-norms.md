# R1315. Four fixed quadratic twists and the four complete degree-eight isogeny norms

Put $K=\mathbf Q(\delta)$ with $\delta=\sqrt{-7}$ and let $E_d$ be the rational curve $y^2=X(X^2+21dX+112d^2)$. Use its own invariant differential when reading its arithmetic coefficient. We examine four fixed twists, $d=253,-253,506,-506$. The two large-conductor rows are the usual-Selmer sources of [R1260](../results/R1260-two-fixed-reciprocal-cm-units-and-the-entire-normal-local-digit.md) and [R1264](../results/R1264-one-original-coefficient-at-all-large-primes-and-two-fixed-precision-series.md).

For every sufficiently large rational $p$, four individual isogeny norms described below have nonzero coefficient of degree $p-1$ modulo $p$. Two specified sums of these very norms recover the full usual-Selmer tests at depths four and five. We prove the lower-rank contribution to each individual norm explicitly. Its coefficient cancels from both sums. Infinitude for either sum is open.

## The four ranks and the complete arithmetic sources

For $d=506,-506$, the roots signs are $+,-$ and the rational ranks are at least two and three respectively. On the displayed model the two positive points have $(X,y)=(7406,1096088),(5566/81,32772608/729)$. The three negative points have $(X,y)=(801504,712804224),(5819,64009),(15939,1344189)$. The rational $2$-descent coordinate $X\bmod\mathbf Q^{\times2}$ gives $14,46$ and $46,11,1771$ respectively. In each case the only nonzero rational point of order two has descent image $7$. The displayed classes together with $7$ are independent by valuations at $2,7,11,23$. The nontrivial torsion image excludes rational order four, and odd torsion has trivial image. This gives the asserted independent nontorsion points.

For $d=253,-253$, the fundamental discriminants are $253,-1012$, relatively prime to $49$. The primitive levels are $49|\Delta|^2$, with root numbers $\chi_\Delta(-49)=+1,-1$. The [integer certificate](../scripts/check_odd_conductor_rows_at_253.py) proves
$$
 .972 < L(E_{253},1)<.973,\qquad
 11.925<L'(E_{-253},1)<13.765.
$$
For completeness the Fourier coefficients of the conductor-$49$ form follow from its primitive Hecke character. With $\pi=(1+\delta)/2$, its value at $(x+y\pi)$ is $(\frac{x+4y}{7})(x+y\pi)$. Therefore
$$
 a_n=\frac14\sum_{x^2+xy+2y^2=n}(2x+y)\left(\frac{x+4y}{7}\right).
$$
Both generators of an ideal and both conjugates are accounted for. The twisted coefficients are $a_n\chi_\Delta(n)$. Split the Mellin integral at the Fricke fixed point and differentiate in the negative-sign case. The central kernels are $2e^{-cn}/n$ and $2E_1(cn)/n$, with $c=2\pi/(7|\Delta|)$, $E_1(q)=\int_1^\infty e^{-qt}\,dt/t$. For the second integral the program uses $185$ intervals with successive endpoints $(17/16)^j$. The error replacing the integral before the last endpoint with its left-endpoint sum is bounded by $\log(17/16)e^{-cn}$ termwise by telescoping monotonicity. The remaining integral is at most $e^{-cn(17/16)^{185}}/(cn(17/16)^{185})$. The bound $|a_n|\le d(n)\sqrt n\le2n$ controls each discarded tail geometrically; $cn>1$ in the omitted derivative tail. The exponential and logarithm bounds in the script use alternating rational series and outward-rounded products. These estimates prove the two strict signs without a rank conjecture. The Gross–Zagier and Kolyvagin rank-zero and rank-one theorems then give ranks zero and one.

Write $\mathfrak f_o=(253\delta)$. In compatible homotheties all four complex lattices become the same curve $C=E_{506}$ with fixed invariant parameter $z$. We may choose the generator of every primitive odd mark to be the same on $C[\mathfrak f_o]$ by the Chinese remainder theorem. Changing such a generator by a unit only multiplies its entire character row by a known quadratic sign; we use the compatible choices throughout. For a curve with dyadic conductor $e=1,4,8$, choose the primitive $e$-mark compatibly as well: in each ordered split component the $4$-generator is twice the $8$-generator. Together these are actual primitive marks of the full conductor $e\mathfrak f_o$. Any such choice differs from a period generator divided by the conductor by multiplication by an invertible label. The logarithmic sources, their coefficients and signs are transformed accordingly.

On each twist the old sign is
$$
 \nu_d(b)=\left(\frac{b\bmod\delta}{7}\right)\chi_{\Delta_d}(Nb).
$$
Thus the odd coordinates $11,23,\delta$ and their signs are the same for all four. At the two primes over $2$ the weights are respectively absent, $\chi_{-4}\otimes\chi_{-4}$, $\chi_8\otimes\chi_8$, and $\chi_{-8}\otimes\chi_{-8}$. On each native curve take the complete signed divisor, with multiplicity $\nu_d(b)$ at $bT$. It has degree zero and group sum zero: in each coordinate a separate primitive odd factor has sum zero. The corresponding rational function $\Phi_d$, normalized to $1$ at $O$, is unique. CM reciprocity on this twisted curve acts via $b\mapsto \nu_d(v)vb$. Its action preserves multiplicities because $\nu_d(-1)=-1$. Hence the function is defined over $K$ on its own model. This also verifies that these are the native quadratic Hecke signs before the common geometric comparison. If desired, pairing opposite terms in the norm of Kato's $5$-smoothed theta gives the same original factor $-(25+\omega_p(5))/2$ as in R1260, since $\nu_d(-5)=1$. Only the two high-rank sources require the all-prime usual-Selmer result.

If the chosen isomorphism from $C$ to the particular twist pulls its differential back to $c_d\omega_C$, and $f_{d,m}$ is the coefficient in its own formal logarithm, the coefficient after this transport is $a_{d,m}=c_d^{m+1}f_{d,m}$. This follows by differentiating $\log\Phi_d(c_dz)$. The four nonzero algebraic $c_d$ are fixed, so their valuations vanish at every place outside a fixed finite set. No splitting of the fields of the homotheties is needed.

## Fourier calculation on the actual kernels

Use $C[8]=(\mathbf Z/8)^2$ with the two split CM axes in the chosen order. Write $w_1=\mathbf1_0-\mathbf1_4$, write $w_4(2v)=\chi_{-4}(v)$ for $v$ odd modulo four with other values zero, and extend $w_{\pm8}=\chi_{\pm8}$ by zero on the even residues. Let $V_1,V_4,V_8,V_{-8}$ be the products of these one-coordinate weights on the two axes, times the entire unchanged odd signed divisor. Use the same symbols for normalized functions in additive divisor notation and for their logarithmic coefficients when an index is specified. $V_4,V_8,V_{-8}$ are exactly the native $-253,506,-506$ divisors. Let $T_1,T_2$ be the two dyadic-axis points of order two. Then
$$
 V_1=(1-\tau_{T_1})(1-\tau_{T_2})\operatorname{div}\Phi_{253}.
$$
For $\lambda=\pi,\bar\pi$ the endomorphism $[\lambda]$ has kernel one of these order-two subgroups. At every primitive odd mark the divisor of the fiber product is unchanged up to the odd character $\nu_{253}(\lambda)$. Explicitly,
$$
 \prod_{S\in C[\lambda]}\Phi_{253}(P+S)
       =c_\lambda\,\Phi_{253}([\lambda]P)^{\nu_{253}(\lambda)},\qquad c_\lambda\ne0,
$$
where all functions here are pulled to $C$. Indeed if $[\lambda]P=bT$ the unique point above it with odd order has label $\lambda^{-1}b$, of multiplicity $\nu_{253}(\lambda)\nu_{253}(b)$. The other preimages are obtained by the kernel; constants disappear in the logarithmic derivative. Consequently the coefficient of $V_1$ is
$$
 v_{1,m}=\prod_{\lambda=\pi,\bar\pi}
              (2-\nu_{253}(\lambda)\lambda^{m+1})\,a_{253,m}.       \tag{1}
$$
At $m=p-1$ both factors are units at all odd good primes: modulo any place over $p$ the $p$th power of $\lambda$ is $\lambda$ or $\bar\lambda$, and $N(2\pm\pi)=4,8$. Set $v_{4,m}=a_{-253,m}$, $v_{8,m}=a_{506,m}$ and $v_{-8,m}=a_{-506,m}$.

For $t=1,3,5,7$, put $C_t=\langle(1,t)\rangle$, take the actual isogeny norm from $C$ to $C/C_t$ of $\Phi_{506}$ and pull it back. Its logarithm in the common differential has coefficients $k_{t,m}$. Its divisor on $C$ is the convolution of $V_8$ with $\mathbf1_{C_t}$. These four kernels have quotient endomorphism order of conductor eight: their local stabilizer in $\mathbf Z_2\times\mathbf Z_2$ comprises the pairs equal modulo eight; an integral multiplier away from $2$ remains unrestricted. Equivalently the four resulting CM ideal classes form the quotient $(\mathcal O_K/8)^\times/(\mathbf Z/8)^\times$, of order four since $K$ has class number one and units $\{\pm1\}$.

With transform $\widehat w(i)=\sum_x w(x)e^{-2\pi iix/8}$ all four one-dimensional transforms vanish on even frequencies. At odd $i$ their values in row order $1,4,8,-8$ are $2,-2i_{\mathbf C}\chi_{-4}(i),\sqrt8\chi_8(i),-i_{\mathbf C}\sqrt8\chi_{-8}(i)$. Multiplication by $\widehat{\mathbf1}_{C_t}$ restricts to the odd frequencies $(i,j)$ with $i+tj=0$, with factor eight. At each such frequency the transformed convolution equals $64\chi_8(t)$. Exactly one of the four $t$ matches each odd pair. Inverting, with the common odd divisor carried unchanged, gives the complete identity at every $m\ge0$,
$$
 k_{t,m}=\chi_8(t)
   \big(4v_{1,m}+4\chi_{-4}(t)v_{4,m}
       +2\chi_8(t)v_{8,m}+2\chi_{-8}(t)v_{-8,m}\big).          \tag{2}
$$
Thus
$$
 \sum_t k_{t,m}=8a_{506,m},\quad
 \sum_t\chi_{-4}(t)k_{t,m}=8a_{-506,m},\quad
 k_{t,m}+k_{t+4,m}=4(a_{506,m}+\chi_{-4}(t)a_{-506,m}).       \tag{3}
$$
All denominators from inverting the dyadic transformation are powers of two.

## Uniform first digit and the two higher divisibilities

Write $G_d=D\log\Phi_d$. Its value $G_d(O)$ vanishes exactly when $L(E_d,1)$ does. To check this with the actual divisor, sum $\nu_d(b)E_1^*(z-bT)$ over the primitive labels, using the completed Weierstrass zeta function attached to the actual period lattice. The antiholomorphic and linear terms in $z$ disappear since the signed sum is zero. The resulting elliptic differential and $d\log\Phi_d$ have the same simple poles and residues. Both have periods with zero real part: for the former, twice its real part is the differential of the signed sum of the periodic elliptic Green functions, with sign chosen to give residue $+1$ at a positive mark. For the latter this follows from $d\log|\Phi_d|$. A holomorphic differential with purely imaginary periods on both generators is zero, so the two forms agree. At zero this is the negative of the complete primitive sum of $E_1^*(bT)$. For $\mathrm{Re}(s)>3/2$, split the Hecke series into primitive residue classes modulo $\mathfrak f_d$ in the lattice sum $\sum \bar z/|z|^{2s}$. It differs by a nonzero period and unit-count factor from $L(\bar\psi_d,s)$: writing a lattice argument as $\Omega a/f_d$, one sums $\nu_d(a)\bar a/(Na)^s$ over nonzero $a$ prime to $\mathfrak f_d$. Analytic continuation to $s=1$ is the Eisenstein–Kronecker definition of $E_1^*$. The conjugate character yields the same rational CM newform by conjugation of ideals. This proves the zero criterion. The two certificates and the root signs imply nonzero mass only for $+253$; the positive-sign high-rank row cannot have a nonzero central value by the analytic-rank-zero theorem.

For every good $p$ outside a fixed finite set, the functions and differentials have good reduction along $O$. If $D^p=H D$ in characteristic $p$, conjugating $D$ by multiplication by $\Phi_d$ gives $(D+G_d)^p=D^p+G_d^p+D^{p-1}G_d=D^p+H G_d$. Evaluating at $O$ and using Wilson's theorem yields exactly
$$
 f_{d,p-1}\equiv G_d(O)^p-HG_d(O)\pmod p.                      \tag{4}
$$
Here we use the native rational invariant differential. At an inert place $H=0$. At a split place $G_d(O)\in K$ reduces to $\mathbf F_p$ and $H=a_p(E_d)\pmod p$ by the Hasse invariant formula over $\mathbf F_p$. The rational point of order two gives even $a_p$, so $a_p\equiv1\bmod p$ is impossible for large $p$ by Hasse's bound. A nonzero fixed $G_{253}(O)$ is a unit away from finitely many primes. Combining (1), (2) and (4) thus proves for every large $p$, split or inert, at every place of the common field,
$$
     \chi_8(t) k_{t,p-1}\equiv 4 v_{1,p-1}\not\equiv0\pmod p
                         \qquad (t=1,3,5,7).                    \tag{5}
$$
The two original higher rows satisfy $v_p(f_{d,p-1})\ge\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$ by R1264. If both usual primary groups are infinite, these dimensions are at least four and five, respectively, as proved by the parity and rank argument of R1260. Hence the first sum of (3) belongs to $p^4$ and the second to $p^5$. Infinitely many failures of either of these complete congruences suffice for the original goal by the fixed two-curve pigeonhole principle. Equation (5) accounts for the unit at each separate neighbor, and (3) shows exactly where that unit cancels.
