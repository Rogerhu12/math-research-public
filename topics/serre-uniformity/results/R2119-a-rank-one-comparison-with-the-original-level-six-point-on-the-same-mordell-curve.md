# A rank-one comparison with the actual level-six point on the same Mordell curve

Let $E/\mathbf Q$ be non-CM with $J=j(E)$. Suppose $p>37$ is an actual exceptional prime with rotation field $K_p=M=\mathbf Q(\sqrt{-3})$, so $p=2\bmod3$. Write $H=h(J)$, $D_J=\operatorname{den}J>0$. Choose one of the following width-$6p$ rows from the [rational Mordell targets](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md):

$$
\begin{array}{c|ccc}
p\bmod9&2&5&8\\ \hline
s&2p^2&2p&p\ \text{or }p^2 .
\end{array}

$$
Suppose that $[J]_3=[s^2]_3$ in $\mathbf Q^\times/\mathbf Q^{\times3}$. Set $a=s^2$, let $D$ be the signed squarefree representative of $J-1728$, and form the rational curve

$$
 C:\quad Y^2=X^3-1728a^2D^3.

$$
Here $J\notin\{0,1728\}$. Put $L(p)=\frac12p(p-1)\log(p(p+1)/(p-1))$. We prove

$$
 {\rm rank}\, C(\mathbf Q)\le1
       \quad\Longrightarrow\quad H\le\tfrac12L(p)+O(p^2).       \tag{1}

$$
The constant is absolute. At every sufficiently large such $p$, under the same rank hypothesis, the single positive integer ${\cal N}_p=|N_{\mathbf Q(\zeta_p)^+/\mathbf Q}T_1|$ of the untwisted cubic cuspidal line satisfies

$$
               D_J^2\mid{\cal N}_p^{\,p},\qquad
 q\mid D_J\ \Longrightarrow\
 3p\mid -v_qJ,\quad
                v_q({\cal N}_p)\ \ge\ 2(-v_qJ)/p\ \ge 6 .       \tag{2}

$$
The two actual inputs to the comparison are the selected level-$6p$ modular homomorphisms and the level-six point on $C$. The argument compares the images of each honest CM-linear homomorphism separately before introducing any external $\zeta_p$ weights. In particular it treats a non-torsion level-six point and rank one on the target.

## The two points and the integral rank-one coefficients

Take rational $x,y$ with $J=ax^3,\ J-1728=Dy^2$. Then

$$
 R=(aDx,aD^2y)\in C(\mathbf Q).

$$
All comparisons can be made on $C_*:Y^2=X^3-1728$ over a finite extension by dividing by a scaling parameter whose sixth power is $a^2D^3$. On that curve $R_*=(J^{1/3},(J-1728)^{1/2})$, for compatible roots. Consequently

$$
                 \widehat h(R)=H/6+O(1),                        \tag{3}

$$
with an absolute constant, by the canonical versus $x$-height inequality on the one fixed elliptic curve. If $R$ is torsion, then $H=O(1)$; for large $p$, an actual pole would already contribute $p\log(2p-1)$, so both conclusions follow.

The width-$6p$ physical target is $A_{s/J}^{(-3D)}$, where $A_b:Y^2=X^3+b^2$. Since $s/J=s^{-1}x^{-3}$ is $a=s^2$ times a rational cube and $1728=27\cdot2^6$, this target is rationally isomorphic to $C$. Over $M$ all the Eisenstein integers $\mathcal O=\mathbf Z[\zeta_3]$ act on $C$. Its rational 3-isogeny to $C^{(-3)}$ gives $\operatorname{rank}_{\mathcal O} C(M)=\operatorname{rank}_{\mathbf Z} C(\mathbf Q)$. Thus in the remaining case $C(M)/{\rm tors}$ is a free $\mathcal O$-module of rank one. Choose its basis $G$ and write $R=[u]G$ modulo torsion. Uniformly over $a,D$, each nontorsion $G$ has height at least an absolute positive constant: on $C_*$ it is defined over an extension of degree at most 12 over $\mathbf Q$, so bounded-height Northcott finiteness on this fixed curve and positivity away from torsion give the assertion. Consequently

$$
                1\le |u|^2=N_{M/\mathbf Q}(u)\ll 1+H.          \tag{4}

$$

We recall concretely which evaluations are integral. On $Y=X_0((6p)^2)$ take the optimal map associated to the normalized newform $f=f_s$, followed by a rational cyclic isogeny of degree at most 163 to $A_s$, sending infinity to the origin. A rational isogeny becomes cyclic after dividing out its full scalar-torsion kernel; use the rational cyclic isogeny degree bound. Pull back as in the [archimedean period proof](R2119-the-full-height-at-either-specified-rational-mordell-target.md) to the split marking, apply an individual marking translate, the width-six projections at 2 and 3, and finally $e_C$ at the actual $p$-Cartan. Here and below $e_C$ denotes an averaging operator; the letter $C$ in $e_C$ refers to the Cartan. Clear the factors $3$ and $p+1$ in these last projections, implementing the cubic coefficients by actual CM endomorphisms. This uses $A_s$, which has the full order $\mathcal O$. Use any of the individual translates occurring before an external unipotent Fourier projection, as well as their further $p$-marking translates occurring before the final Cartan projection. Denote by $P_g$ their honest evaluations at $[x_E]-[\mathfrak c]$, with $x_E$ the actual full marking and $\mathfrak c$ the cusp of the chosen frame. In writing $P_g$ transport the elliptic point by the twists to $C$, and when using local coordinates transport further to $C_*$.

The descent in the rational Mordell theorem gives invariance modulo torsion over $M$ after the twists. Indeed the cusp divisor $h[x_E]-\sum_{\mathfrak c'}[\mathfrak c']$, with $h$ the number of cusps of its component, descends in the rational tensor by the original three-character, dyadic sign and normalizer sign; changing it to $h([x_E]-[\mathfrak c])$ adds torsion by Manin–Drinfeld. The three-character projector was already realized by the single chosen CM action, so its descent after tensoring brings no additional scalar field on the actual point. Take a finite Galois extension $L/\mathbf Q$ containing the full marking, cusps, $M$, and the finitely many cube, square and sixth roots implementing these isomorphisms. It has degree $p^{O(1)}$ with all prime divisors of $[L:\mathbf Q]$ dividing $6p(p-1)(p+1)$: the actual $p$-image lies in the nonsplit normalizer and the small marking and radical degrees have support in $2,3$. For $k_0=[L:M]$, the trace to $M$ on the twisted curve gives integral $v_g\in\mathcal O$ with

$$
        [k_0]P_g=[v_g]G \pmod{\rm tors},\qquad
        [u k_0]P_g=[v_g] R \pmod{\rm tors}.                     \tag{5}

$$
One may enlarge $L$ by a fixed-power-of-six degree to put $C_*$ and all three maps in common coordinates. The torsion exponent needed in (5) is $p^{O(1)}$. In fact the torsion on $C_*(L)$ is stable under $\mathcal O$ and complex conjugation. An element of order $b$ then supplies full $b/\gcd(b,3)$-torsion prime by prime, by conjugating the split factors and using the inert and ramified rank-one modules. Weil pairing and $\varphi(v)\gg\sqrt v$ finish the bound. This torsion exponent is used only at the complex place.

For later use write $\eta_g$ for the normalized differential before the common integral clearing of the individual map. In fixed coordinates on $C_*$ its actual differential is $c_g\eta_g$, where the $c_g$ are a common scalar up to sixth roots of unity (and a common polynomial clearing). This follows directly by composing the isomorphisms of the actual target $A_s$ with the physical twists and the chosen isomorphism to $C_*$. Their total is a geometric isomorphism $A_s\to C_*$, and any two such isomorphisms differ by a CM unit. In particular the $a,D,J$ scalings cancel in this total, both locally and at infinity. Apart from the Manin factor, the differential change has size $p^{O(1)}$ in either direction and is a unit at every $q>2p-2$, since $s$ is supported on $2,p$. A minimal-model differential differs from the displayed short-model differential by a rational factor supported in $2,3,p$ of size $p^{O(1)}$ in both directions (use the displayed discriminant $ -432s^4$). For $q>163,\ q\nmid 6p$ the Manin factor is a $q$-unit: for the optimal quotient this is the good-reduction assertion for its Manin constant; the subsequent cyclic isogeny is étale at $q$. See [Česnavičius–Neururer–Saha, introduction, pp. 1–3](https://arxiv.org/pdf/1911.09446#page=2). Thus at all our poles if $p>83$ every $c_g$ and $k_0$ is a unit. We give the estimates for this range. The finitely many smaller $p$ allow a fixed contribution to the finite inequality below from the fixed nonunit factors at their finitely many bad primes, as made explicit there.

## The same integer at every pole

Fix a true pole $q$ and put $n_q=-v_qJ$, $l_q=n_q/(6p)$. As $q\equiv\pm1\bmod p$, $q\ge2p-1$; moreover $p\mid n_q$. In fact $3\mid n_q$ by the square-cube input, since $a$ is supported at $2,p$. Use the same orientation of the width-$6p$ parameter at this pole as in the [squared trace norm](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md). In $C_*$ the actual $R_*$ is formal of depth $n_q/6$ by its coordinates. Its elliptic logarithm has exactly this valuation: the model is good at $q$ and the depth is greater than $1/(q-1)$, where the logarithm has unit linear term. In contrast, the width-$6p$ parameter $X$ has depth $l_q$. Write $I_g(X)=\int_0^X\eta_g$ in the specializing disk. Formula (5) gives

$$
 v_q I_g(X)\ \ge\ p l_q-v_q(u)-v_q(k_0c_g)

$$
for all the individual maps. This is unaffected by torsion or by the choice of the path constant at a cusp, since the finite-place abelian logarithm kills torsion. The radial integral in the disk computes that logarithm: equality holds on a sufficiently small disk by the pullback differential and hence throughout this open disk by convergence of the termwise antiderivative and the local analytic group logarithm (equivalently multiply a disk point by a power of $q$ before using the local logarithm). The actual maps extend to the good models at $q$ by the Néron mapping property, with the split modular curve smooth there. The group logarithm composed with its formal map then is the termwise integral. External Fourier coefficients are $q$-integral and their denominators are $q$-units.

For $p>83$ put $d_q=v_q(u)$ for this chosen place of $M$; for a bounded $p$ add $\max_g(0,v_q(k_0c_g))$. If $d_q\le (p-7)l_q$, every such integral has valuation at least $7 l_q$, including each external Fourier combination. In the expansion $\varphi_gX+\cdots$ of the latter, the remaining exponents start at 7 and are $1\bmod6$. Their integrated valuations are at least $7 l_q$, by the same inequality $v_q(1+6j)\le j-1\le6(j-1)l_q$ for $j\ge2$, with $7$ a unit. Thus $v_q(\varphi_g)\ge6l_q=n_q/p$ for all $g$. This is precisely the coefficient premise of the squared trace norm proof; Schur orthogonality applied to all the individual translates on this same line gives

$$
                    2n_q\le p\,v_q({\cal N}_p).                 \tag{6}

$$
No assumption on the ranks of any other projected lines has entered. At the remaining poles $n_q<6p\,d_q/(p-7)$. Since the minimum residue degree of a prime of $M$ is one, the sum of the selected valuations $v_q(u)\log q$ over distinct rational $q$ is at most $\log N_{M/\mathbf Q}(u)$; all these $q$ are unramified in $M$. The additional finite sum for the bounded $p$'s is absolute, since their maps and their differentials are fixed up to the CM units, independently of $E$ and $D$. Multiplying (6) only on the good subset yields

$$
          \log D_J\le (p/2)\log{\cal N}_p+O(\log(2+H)).          \tag{7}

$$
The same integer will be used at infinity.

## An upper bound for the coefficients of the Mordell relations

We give details that control the size of the integers $v_g$ in (5). An unquantified relative height bound for a map of curves would have an implicit constant depending on $p$. In the following estimates all the exponential bounds are $\exp(O(p))$, not $\exp(O(p\log p))$.

Let $m=6p$, let $\phi:Y=X_0(m^2)\to A_s$ be the above map and take $x_s$ in the displayed model for $A_s$. Write $\phi^*(dx_s/(2y_s))=\gamma\,2\pi i f(z)\,dz$. For the lattice $\Lambda_f$ of $f$-periods the sharp archimedean result gives $\min_{\lambda\ne0}|\lambda|\ge \exp(-Cp)$. The lattice $\gamma\Lambda_f$ has index at most 163 in the period lattice of $A_s$, by passage from the connected optimal quotient to the cyclic isogeny. The latter has a basis with lengths $p^{O(1)}$ in the displayed model, by scaling from $A_1$. Hence $|\gamma|\le\exp(C'p)$. The lower bound $|\gamma|\ge p^{-C}$ follows from integrality of the Néron-normalized Manin factor and the minimal-model adjustment above. Also $\gamma\in\mathbf Q^\times$ has denominator $p^{O(1)}$ in this model. This proves the claimed corresponding archimedean bounds on each $c_g$.

Both degrees $\deg(x_s\circ\phi)$ and $\deg(j_0:Y\to\mathbf P^1)$ are at most $\exp(Cp)$, with $\deg j_0\ll m^{O(1)}$. For the first assertion use the area of the pulled-back elliptic differential. In this normalization $\deg\phi$ is $|\gamma|^2$ times the Petersson area of $f$, divided by the period area on $A_s$, up to absolute normalization. The two areas here are respectively $O(m^{O(1)})$ and $\gg m^{-O(1)}$. For the first one take coset representatives for $\Gamma_0(m^2)\backslash{\rm SL}_2(\mathbf Z)$ of polynomial height. They exist by choosing a primitive bottom row lifting a projective residue mod $m^2$: for a fixed nonzero lift of its first entry of polynomial size, vary the second entry by multiples of $m^2$ to make it $1$ at every prime of the first entry not dividing $m$, using the product of these primes as modulus. Primes dividing $m$ already satisfy primitivity by the given pair. Bezout then completes the matrix with polynomial height. On a fundamental domain truncated at height $2m^2$, Deligne's bound $|a_n|\le2n$, the formula for ${\rm Im}(\sigma z)$, and these representatives bound all the transformed differentials polynomially (the lower portion has ${\rm Im}\,z\ge\sqrt3/2$). At each cusp of width $w\le m^2$, beyond $2m^2$ use the zero constant and the maximum principle from the horizontal at ${\rm Im}\,z=m^2$ to gain $e^{-2\pi({\rm Im}\,z-m^2)/w}$. There are only polynomially many translates. This proves the area assertion.

We next record an elementary uniform bound for the coefficients of an equation of $j_0$ and $x_s\circ\phi$. This avoids any estimate for the heights of a choice of generators of a changing modular Jacobian. Choose the irreducible relation $P(j_0,x_s\circ\phi)=0$ over $\mathbf Q$, with primitive integral coefficients. It has partial degrees at most the two degrees just bounded (in the opposite functions). Then

$$
                          \log\|P\|_\infty\le \exp(Cp).           \tag{8}

$$
Indeed take monomials in the rectangle with the *true* two partial degrees of $P$; within that rectangle the relation space is a line since the ideal of the image in $\mathbf A^2$ is principal and prime. The total pole degree of any linear combination is at most the width of the rectangle times $\deg j_0$ plus its height times $\deg(x_s\circ\phi)$, by bounding its pole divisor by their sum. Thus its first $L=\exp(O(p))$ Laurent coefficients at the rational infinity cusp suffice, including all possible negative powers and all nonnegative indices through that upper bound. A uniform positive constant in this $O(p)$ gives enough extra coefficients for forming all the products.

Here $Q=e^{2\pi iz}$, $j_0(Q)=Q^{-1}+744+\cdots$, and $x_s(\phi(Q))=\wp(\gamma\sum_{n\ge1}a_nQ^n/n)$, where $(\wp')^2=4\wp^3+4s^2$, since $\phi(\infty)=O$ and $dx_s/(2y_s)$ is the logarithmic differential. Up to order $L$ the logarithms of the numerators and a common denominator of all monomial coefficients are polynomial in $L,p,\log(2+|\gamma|)$, after increasing $L$ by a fixed polynomial for the pole orders if necessary. To see the denominator bound explicitly, the $a_n/n$ have common denominator $L!$. In the series $\wp(t)=t^{-2}+\sum_{j\ge1}b_j t^{6j-2}$, $b_1=-s^2/7$ and $\wp''=6\wp^2$ recursively gives for $j\ge2$ the quadratic convolution divided by $(6j-2)(6j-3)-12$. Each expression for $b_j$ is a sum indexed by binary trees with $j$ leaves; every denominator occurring is a product of $O(j)$ integers, each at most $(6L+6)^2$. Hence $(((6L+6)^2)!)^{O(L)}$ is a common multiple of these denominators. In composing series the leading factor $\gamma Q$ is divided out first. Inversion of a series with constant one and multiplication of the resulting truncated series, also for every monomial in the rectangle, create only a further polynomial power of that common denominator, $L!$, and the numerator and denominator of $\gamma$. The $j$-series is integral. For the numerators use Cauchy's bound on a circle of radius $(C(1+s+|\gamma|+|\gamma|^{-1}))^{-C'}$: the sum $\sum a_nQ^n/n=Q+O(Q^2)$ is between constant multiples of $|Q|$ there, and the Laurent expansion of the equianharmonic $\wp$ converges uniformly there after scaling by $s^{1/3}$. The pole order of each monomial has already been bounded. This gives the asserted polynomial bound on the logarithms. The dimensions of the linear system and the logarithms of its integral entries are all $\exp(O(p))$. Hadamard's inequality on maximal minors of a full-rank subsystem gives (8).

At a finite algebraic value $j_0$ the specialized $P$ is not the zero polynomial, as otherwise the coefficients in the other variable would have a common nonconstant rational polynomial factor. The elementary root-height inequality applied at all places gives

$$
              h(x_s(\phi(y_0)))\le \exp(Cp)(1+h(j_0(y_0)))

$$
whenever its value is finite; a pole of the elliptic $x$-coordinate contributes the zero point instead. For example this inequality follows by bounding the projective height of the specialized coefficient vector by the coefficient heights in (8) plus the first partial degree times $h(j_0)$, then applying the multiplicative Mahler-measure bound to any root. Specialization with lowered polynomial degree is allowed. For the split images of the marked point, $j_0$ is the invariant of the original elliptic curve or of a cyclic neighbor of degree at most $m^{O(1)}$. Its height is $O(1+H+\log m)$: use the isogeny inequality for the stable Faltings height and the standard uniform comparison $|h(j)-12h_F|\ll\log(2+h(j))$. Equivalently the classical modular polynomial height bound, even polynomial in $m$ times $1+H$, suffices here. Thus each individual evaluation of $\phi$ has canonical height $\ll \exp(Cp)(1+H)$, by scaling $A_s$ to the fixed curve $C_*$, which changes the naive $x$-height by $O(\log p)$. Cusp translates differ by torsion. Multiplication by each CM projector numerator or trace, and the polynomially many sums of these maps, preserve this estimate by the triangle inequality for the square root of the canonical height. Because $\widehat h(G)\gg1$, (5) proves

$$
                   |v_g|\ \le\ \exp(Cp)\sqrt{1+H}               \tag{9}

$$
for every individual map. The proof bounds one fixed modular parametrization and its indicated translates; it does not require a uniform basis for the full Mordell group of the varying curve.

## The single archimedean embedding and removal of the index loss

At the complex cusp write $X$ for the width-$6p$ parameter. When $|J|$ is large, $\log|J|=-6p\log|X|+O(1)$. In the fixed $C_*$ model a radial elliptic logarithm $I_R$ of $R_*$, based at the origin, has $|I_R|\ll |X|^p$ on $|X|\le1/4$: its local parameter is $-J^{1/3}/\sqrt{J-1728}$, of size $O(|J|^{-1/6})$, and the fixed formal logarithm has unit first derivative. The ambiguity of sixth roots is a CM unit, which is harmless. The individual normalized differentials are bounded by $p^{O(1)}|dX|$ on $|X|\le1/2$ uniformly in the cusp and in all the constituent marking translates by the short-matrix disk estimate in the archimedean period proof. Thus $|I_g(X)|\ll p^{O(1)} |X|$ on the smaller disk.

Fix a sufficiently large absolute $C_1$ and take the deep region $|X|<e^{-C_1p}/(2+H)$. By (5), a positive integer of size $p^{O(1)}$, killing its torsion, times the difference

$$
                    u k_0 c_g I_g(X)-v_g I_R

$$
is a period of $C_*$ in its fixed differential. This uses the actual endomorphism embedding on both terms; if necessary apply the same conjugate embedding to all endomorphisms. By (4), (9) and the archimedean upper bounds for the $c_g$, this period has absolute value smaller than the shortest nonzero period of the fixed curve, so is zero. It follows using $|u|\ge1$ and $|c_g|^{-1}\ll p^{O(1)}$ that

$$
                         |I_g(X)|\ll e^{Cp}\sqrt{1+H}\,|X|^p
                              \ll |X|^7.

$$
The final estimate holds on increasing $C_1$, since $p>37$. These are estimates for each *individual* integral along the same path. An external Fourier average, having total complex coefficient magnitude at most one, inherits the estimate. Its first coefficient is $\varphi_g=\operatorname{tr}(e_a e_C\rho(g))$ up to unit phase, and the next terms have indices $7,13,\ldots$. The uniform Cauchy bound therefore gives $|\varphi_g|\ll p^{O(1)}|X|^6$. Complex matrix coefficient orthogonality, in exactly the order of projections of the [quarter-leading height theorem](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md), now gives $T_a\ll p^{O(1)}|X|^{12}$. In fact $\sum_g|\varphi_g|^2=|G_p|T_a/(\dim(\rho)p(p+1))$ with $G_p=\mathrm{PGL}_2(\mathbf F_p)$. Thus $\log^+|J|\le -(p/2)\log T_a+O(p\log p)$.

Combine the latter inequality with (7). Removing exactly this one embedding from ${\cal N}_p$, with $r=(p-1)/2,\ S=p(p+1)/2$, the product of the other $r-1$ positive conjugates is at most $(S/(r-1))^{r-1}$ by the sum bound and AM–GM. Since $pr\log(S/r)=L(p)$, we obtain $H\le L(p)/2+O(p\log p)+O(\log(2+H))$ in the deep region. In the complementary region $\log^+|J|\le O(p^2)+6p\log(2+H)$, also covering bounded $|J|$. Adding (7) and using $\log{\cal N}_p\le L(p)/p$ shows that globally

$$
                 H\le\tfrac12 L(p)+O(p^2+p\log(2+H)).

$$
The elementary inequality $p\log(2+H)\le \varepsilon H+O_\varepsilon(p\log(2p))$ first gives $H\ll p^2\log(2p)$. Substituting this into the logarithm proves (1).

For sufficiently large $p$, (4) and (1) imply that $v_q(u)\le3$ for every $q\ge2p-1$. At the same time $(p-7)l_q\ge(p-7)/6$. Thus every actual pole satisfies the condition for (6), including any that divide $N(u)$. This recovers the full divisibility (2). In particular every actual pole prime lies among the primes $q\ge2p-1$ of the fixed integer $\mathcal N_p$ whose exponent is at least six. The test may have an empty set of such $q$; it relies only on the actual order-three cuspidal line and its nonnegative trace norm. It does not require a conjectural closed-form expression for that norm.

## Consequences at the actual large-prime levels

The valuation $v_pJ=2v_p(s)\bmod3$ is nonzero modulo 3. Potential good reduction at the attained coefficient prime makes it positive, so (1) applies to the same original height occurring in the sharp coefficient-prime lower bound. From (6) of the quarter-leading theorem, for the full set of genuine attained powers with product $N=\prod r^{h_r}$, and $t$ distinct primes in this product, it follows for sufficiently large $p$ that

$$
 h_p=1,\qquad r\ne p\ \Longrightarrow\ r\le(1/\sqrt2+o(1))p,
 \qquad
 {N\over 2^{t-1}}\le (1/(2\sqrt2)+o(1))p^2 .

$$
Indeed use the simultaneous cubic lower bound with the prime $p$ in its active set (or just the set $\{p,r\}$ for the middle bound). This applies equally when $J$ is integral. If $J$ is nonintegral, then actually $3N\mid -v_qJ$ for every true pole. Thus $N< p(p-1)/12$ by (2) and $\log q\ge\log(2p-1)>\log(p(p+1)/(p-1))$. Contrapositively, on this moving nontrivial cubic-class branch, a sufficiently large true $p$ with attained depth at least two or accompanied by an attained $r\ge p$ forces ${\rm rank}\,C(\mathbf Q)\ge2$. At a single attained first layer, a pole failing the stated exponent-six test also forces this rank bound. The earlier zero-rank implication by itself does not compare two non-torsion points in this one rational curve; the level-six point (3) already forces positive rank once $H$ is large. These conditions do not exclude all isolated $p$.

## The size of the true integer index and an explicit rank-one branch

Still assuming the rank condition and taking $R$ nontorsion, choose a generator $G_0$ of the rational free group and write

$$
                         R=[n]G_0+T,\quad T\in C(\mathbf Q)_{\rm tors}.

$$
Since $p>3$ and $v_pJ>0$, $p\nmid D$. On $C_*$, the $x$-coordinate of $G_0$ is $x(G_0)/(a^2 D^3)^{1/3}$. The numerator is a nonzero rational number: $x(G_0)=0$, when rational, gives 3-torsion. The valuation of this coordinate at every place above $p$, normalized by $v_p(p)=1$, is the same rational number with denominator exactly 3, since $3\nmid 2v_p a$. Taking either this coordinate or its reciprocal gives the height lower bound $(\log p)/3$. Comparison on the fixed $C_*$ now gives $\widehat h(G_0)\ge(\log p)/6-O(1)$. Thus (1) and (3) imply the actual rational index bound

$$
                             1\le |n|\le(1/2+o(1))p .           \tag{10}

$$
This argument does not identify $G_0$ with the $\mathcal O$-generator used to construct the simultaneous relations (5).

Suppose in particular that the original curve satisfies

$$
 K_p=\mathbf Q(\sqrt{J-1728})=M,\qquad p=8\bmod9,\qquad
                             [J]_3\in\{[p]_3,[p^2]_3\}.         \tag{11}

$$
There is no Mordell–Weil or class-number hypothesis in this case. Choose $s=p^2$ for $[J]_3=[p]_3$ or $s=p$ for $[J]_3=[p^2]_3$. Write $P=p$ or $p^2$ for the corresponding cubefree representative of $a=s^2$, and $J=P x_0^3,\ J-1728=-3y_0^2$ with rational $x_0,y_0$. The rationally isomorphic model of $C$ is $A_P:Y^2=X^3+P^2$, and the actual point is

$$
  R'=(X,Y)=(-P x_0/12,P y_0/24),\qquad
       J=-1728X^3/P^2,\quad J-1728=-1728Y^2/P^2.              \tag{12}

$$
Here the coefficient of $C$ for $D=-3$ is $6^6a^2$, and $a/P$ is a rational cube. Equivalently the already registered [three-isogeny Selmer calculation](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md), §§1–4, gives 3-Selmer rank one in both untwisted rows. For completeness, Jha, Majumdar and Shingavekar compute the $\phi$-Selmer group over $M$ for these exact two models, where $\phi$ is the CM degree-three endomorphism associated to $1-\zeta_3$. For $p=8\bmod9$ its $\mathbf F_3$-dimension is two for each model. On the finitely generated $\mathcal O$-module $A_P(M)$, the quotient by $\phi$ contributes its free $\mathcal O$-rank and one additional dimension from torsion: the kernel on the finite torsion contains $(0,\pm P)$ and has exactly three elements. Kummer injection thus bounds the free $\mathcal O$-rank by one. By the rational 3-isogeny this is also the rational rank over $\mathbf Q$. This use of their result requires no conjecture on the Tate–Shafarevich group. [Jha–Majumdar–Shingavekar, Theorems 4.1 and 4.2, arXiv:2207.12487v2 (2025), PDF pp. 14–15](https://arxiv.org/pdf/2207.12487#page=14).

In fact $A_P(\mathbf Q)_{\rm tors}$ consists of the origin and these two 3-points. At the distinct good primes 5 and 11, cubing permutes the residue field, so the two group orders are 6 and 12. Prime-to-residue-characteristic reduction, including the cross-check of the two residue characteristics, bounds the rational torsion order by 6. Rational 2-torsion would require $P^2$ to be a rational cube. As $X\ne0$, the original $R'$ is therefore nontorsion and the rational rank is exactly one under (11). This proves (1), (2) and (10) without assuming either of the displayed cube-sum curves has rank one in advance.

There is a simultaneous denominator condition on this actual point of small index. All true pole orders of $J$ are divisible by $6N$: at a pole away from $2,3,p$ use both identities in (12) and the full attained-level Tate condition. If $B(R')$ is the positive denominator of the $x$-coordinate written as a square, then

$$
  B(R')=2^e b^{\,N},\quad e\in\{0,1\},\ (b,6p)=1,\qquad
              D_J=b^{6N}.                                      \tag{13}

$$
Indeed any negative valuation of $X$ is an even negative integer, by the integral equation. At 2, $v_2J=6+3v_2X\ge0$, at 3 one has $v_3J=3+3v_3X\ge0$, and $X$ is integral at $p$ by $v_pJ>0$. Only the single possible denominator 2 survives there. At every prime of $b$, $A_P$ has good reduction and $R'=[n]G'_0+T'$ specializes to the origin, with the same $T'$ of order dividing three at every such prime. In particular $[n]\overline{G'_0}=-\overline{T'}$, and its order as a multiple is read with this torsion translate retained. If $3\nmid n$, change $G'_0$ by rational 3-torsion to absorb the translate simultaneously; if $3\mid n$, (13) concerns the translated point itself. Every $q\mid b$ satisfies $v_q(\mathcal N_p)\ge12N/p$ for large $p$. If $b>1$, (2) now gives $N<p(p-1)/24$. In particular a sole first layer in (11) requires each pole prime to occur in the same fixed norm with multiplicity at least twelve and to satisfy the return relation of the same rational point of index (10).

The branch (11) has the literal potentially supersingular local invariant $v_pJ>0$, and $[-3]$ agrees with $[J-1728]$ at $p$, since $J-1728\equiv-1728\bmod p$. It uses the simultaneous original cubic class and both actual quadratic fields. The calculation makes no claim of existence of a non-CM curve with exceptional prime $p$ in that branch.


## External sources used

Kęstutis Česnavičius, Michael Neururer and Abhishek Saha, *The Manin constant and the modular degree*, arXiv:1911.09446v3 (2022), Introduction, PDF pp. 2–3: integrality of the Néron-normalized Manin constant and its good-reduction prime support. The argument above needs only this established good-prime assertion, not the conjecture that the constant is one.

Somnath Jha, Dipramit Majumdar and Pratiksha Shingavekar, *3-Selmer groups, ideal class groups and the cube sum problem*, arXiv:2207.12487v2 (2025), Theorems 4.1–4.2, PDF pp. 14–15. Their notation is $E_a:y^2=x^3+a$, so our $A_p,A_{p^2}$ are their $E_{p^2},E_{p^4}$. Both displayed Selmer dimensions at $p\equiv8\pmod9$ are two. The separately registered three-isogeny calculation gives the same rational rank upper bound, so this external comparison does not supply an unproved finiteness assertion for the Tate–Shafarevich group.


## The other mother row on the explicit branch

In the special branch (11), with $P\in\{p,p^2\}$ the cube class of $J$, the *other* width-six mother parameter is $s=P$. Its untwisted target is
$A_{P/J}^{(d_2K_p)}\simeq_{\mathbf Q}A_1$, because $d_2=K_p=M$. This target already has rank zero. Thus the quarter-leading height and squared trace-norm inequalities on that special branch also follow from the earlier rank-zero mother theorem. They are not separately new height consumers there.

The general rank-one comparison (1) retains arbitrary $D$ and compares the actual nontorsion level-six point with the individual modular outputs on the same curve. In particular for $p\equiv8\pmod9$ but varying $d_2$, the other row is $A_1^{(d_2M)}$, whose rank zero has not been assumed. The explicit branch (11) supplies a definite rational rank-one group and the actual small index (10); further use of that group's specified local images or of independent rational points is additional arithmetic information, beyond merely reusing its previously available height bound.
