# A quadratic Hecke character for each of the two pole factors of an original half

For the original negative-square curve with $K=k=\mathbf Q(\sqrt{-3})$, let $p>37$ be a first exceptional prime and take coprime positive $u=a^{2p}$, $v=b^{2p}$ prime to six, with $u\ne v$. Write $M=\mathbf Q(\sqrt{-3})$ and $S=u^2-v^2$. A rational half of $P_-=(-S,2uS)$ on $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$ determines two coprime factors $XY=b$. At the primes of $X$, the order of $(6,12)$ on $y^2=x^3-12x$ is twice the order of its image $(1,2)$ on $y^2=x^3+3x$. At the primes of $Y$ the two orders are equal. Both factors exceed one. Put $d_Z=\prod_{q\mid Z,\ v_qZ\ {\rm odd}}q$ for $Z=X,Y$.

For every $\epsilon>0$ and **each** $Z$ one has
$$
                        d_Z\gg_\epsilon p^{2-\epsilon}.             \tag{1}
$$
The constant may be ineffective. Under GRH for the bounded-degree Dedekind zeta functions used in the Chebotarev comparison one has instead $\log(2d_Z)\gg p$ for all sufficiently large $p$. The same assertions for a rational half of $P_+=(S,2vS)$ use the corresponding two factors of $a$. These conclusions use neither a rank deficiency nor a condition on the half index modulo three. In particular the squarefree part of $b$ is $\gg_\epsilon p^{4-\epsilon}$ if $P_-$ has a rational half.

We prove (1) by finding an ordinary rational prime at which the traces of two specified elliptic curves differ. The two tests use different quadratic fields, and at each test the variable conductor involves only the chosen $d_Z$. The full opposite factor, including its odd valuations, may vary. [Original order identification, (7)–(8)](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md)

## The fixed representations at eight

The [trace calculation, (1)–(5)](2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md) gives $3^j X^{4p}-Y^{4p}=2z^2$, $j=1,5$, and isogenous Frey models
$$
 F:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\qquad
 F':y^2=x^3-8zx^2-8Y^{4p}x .
$$
For $Z=Y$ use $A=F,\ J=\mathbf Q(\sqrt{-2}),\ J'=\mathbf Q(\sqrt6)$; for $Z=X$ use $A=F'$ and exchange $J,J'$. Thus $J$ is the full two-division field of $A$. For $h\in G_J$ write $\eta(h)$ for the additive quadratic character of $J'$ and $e_d(h)$ for that of $\mathbf Q(\sqrt d)$ with $d=d_Z$. Write $\chi_n$ for the cyclotomic character modulo $n$. With the rational two-point first in the basis, the actual homomorphism
$$
           U(g)=\rho_{A,8}(g)(1+4e_{12})^{\,e_d(g)}
$$
is one of a fixed finite list of representations of $G_{\mathbf Q}$ unramified outside $6$, with $\det U=\chi_8$. For $h\in G_J$ put
$$
       t(h)=1+\chi_{16}(h)-4\det((U(h)-1)/2)\pmod {16}.
$$
The entries in this determinant need only be known modulo four. The trace identity is
$$
           \operatorname{tr}\rho_{A,16}(h)=t(h)+8\eta(h)e_d(h)
                   \pmod {16}.                                     \tag{2}
$$
It uses the same full cyclotomic determinant in every comparison. For $d=1$ only finitely many original parameters are possible, by either proof in the trace calculation.

Bennett–Skinner's level lowering in this family has exact level $768$. For all sufficiently large $p$ there is a curve $A_0$ from a fixed finite list of rational newforms of this level, with $A[p]^{\rm ss}\simeq A_0[p]^{\rm ss}$. The fixed exclusion of nonrational systems uses one nonrational coefficient prime per orbit and the nonzero product of its differences from integral Hasse traces, as in the trace calculation. All primes outside $6$ at which $A$ is bad divide $XY$ and satisfy the original Tate congruence $q\equiv(-3/q)\pmod p$, in particular $q\ge2p-1$.

We shall repeatedly exclude a finite collection of fixed reference pairs $(U,A_0)$. Each failure of a stated trace identity on a specified coset of a fixed finite Galois group is witnessed at a fixed good rational prime, by Chebotarev, taking the conjugacy orbit of that coset if necessary. All such primes are eventually smaller than $p$, hence prime to $6pXY$ by choice and the Tate inequality. At a fixed good prime the two integral traces are equal for sufficiently large $p$, by the residual congruence and Hasse. Thus every exclusion below costs only a uniform lower threshold on $p$, independent of both $X,Y$.

## Identifying the first infinitesimal matrices

Put $E=\mathbf Q(i)$ and $D=J(i)$. The rational biquadratic field $D$ does not contain $J'$. Both curves share the following comparisons on $G_D$ for large $p$:
$$
  \det(1-\rho_{A_0}(h))\equiv0\pmod4,\qquad
  \operatorname{tr}\rho_{A_0}(h)\equiv t(h)\pmod8 .
                                                                    \tag{3}
$$
These hold at fixed witness primes by (2), cyclotomic determinants and $A[2]|_{G_D}$ trivial. The expressions in (3) involve only fixed data.

Choose a $G_D$-stable lattice for $A_0$ on which $G_D$ is trivial modulo two. To see its existence, (3) first excludes all elements of order three in the mod-two image. The image is therefore trivial or of order two. In the latter case put its fixed line first: the matrices have the form $\left(\begin{smallmatrix}a&b\\2c&e\end{smallmatrix}\right)$, with $a,e$ odd. Both $b,c$ modulo two are additive characters and (3) gives $bc=0$ on every group element. Since $b$ is nonzero, $c$ vanishes identically. Enlarging the lattice by the half of its first basis vector gives trivial mod-two image. Changing the lattice over $D$ leaves all characteristic polynomials unchanged, including their conjugacy invariance under $G_{\mathbf Q}$.

Define the additive matrix functions on $G_D$
$$
             m=(U-1)/2\bmod2,\qquad m_0=(\rho_{A_0}-1)/2\bmod2 .
$$
Both are valued in $\mathfrak{sl}_2(\mathbf F_2)$ since $\chi_4|_{G_D}=1$. Equation (3) gives $\det m=\det m_0$ pointwise.

The image of $m$ is the full three-dimensional space. Indeed write the roots on $A$ as $0,r_+,r_-$ with $r_\pm\in J$ conjugate. Over $D$ the fourth-division field is obtained by adjoining square roots of $r_+,r_-,r_+-r_-$. This follows by halving the two independent two-points: one may choose the two square roots of the differences from each root, and changing their signs recovers precisely the possible halves. Equivalently their sum and product are recovered from the coordinates of those halves; $i$ is already present. The three classes $[r_+],[r_+r_-],[r_+-r_-]$ are independent. If an element of $J$ is a square in $D=J(i)$, it is a square up to sign in $J$, so its rational norm is a square. In the $F$ case the norms of $r_+$ and $r_+-r_-$ have classes $6,2$. In the $F'$ case they have classes $-2,-6$. They are independent in either case. The remaining class is the defining class of $J'$ in $D$ and is nontrivial. This proves the degree-eight assertion. Finally $U\bmod4$ is unchanged by the correction defining $U$.

For $m=\left(\begin{smallmatrix}a&b\\c&a\end{smallmatrix}\right)$ the determinant is the binary quadratic function $a+bc$ on a three-dimensional space. The radical of its polar form is the scalar line, and its nonzero scalar has determinant one. If $m_0(h)=0$, polarizing the equality of determinants and using surjectivity of $m$ puts $m(h)$ in that radical with zero determinant. Thus $\ker m_0\subset\ker m$, and dimensions force equality and surjectivity for $m_0$. The resulting isometry of the determinant is conjugation by a matrix in $\operatorname{GL}_2(\mathbf F_2)$. Indeed the three nonzero singular matrices form a basis, and conjugation gives their full permutation group through their three distinct kernel lines. After a fixed basis change for $A_0$, we have $m_0=m$ on $G_D$.

Now define $B=(U-\rho_{A_0,8})/4\bmod2$ there. It is additive, as both representations reduce to the identity modulo two and agree modulo four. Equality of their determinants modulo eight gives $\operatorname{tr} B=0$. Put $\alpha=m_{12}$; the isogenous-lattice calculation gives $m_{21}=\eta$. Polarization of the determinant in the definition of $t$, with the same determinant $\chi_{16}$ for the reference trace, yields
$$
       (t-\operatorname{tr}\rho_{A_0})/8
             =\eta B_{12}+\alpha B_{21}\pmod2.                     \tag{4}
$$
On $\ker\eta$ the original variable term in (2) vanishes. Applying the fixed-prime exclusion to (4), $\alpha B_{21}$ vanishes there. The two characters $\alpha,\eta$ are independent by surjectivity of $m$. Consequently $B_{21}$ vanishes on $\ker\eta$: two nonzero linear forms on an $\mathbf F_2$-space cannot have disjoint sets of values one. Thus $B_{21}=c\eta$ with $c=0$ or $1$. With $\beta=B_{12}+c\alpha$, a fixed additive quadratic character on $G_D$, equations (2)–(4) become
$$
    (\operatorname{tr}\rho_A-\operatorname{tr}\rho_{A_0})/8
                       =\eta(e_d+\beta)\pmod2\qquad(h\in G_D).    \tag{5}
$$
Zero of the numerator modulo eight has already been proved. All functions used to define $\beta$ except the separated $e_d$ factor come from the fixed list.

The character $\beta$ is invariant under $G_{\mathbf Q}$. Indeed $t-\operatorname{tr}\rho_{A_0}$ is conjugacy invariant on the normal subgroup $G_D$, and so is $\eta$, a rational quadratic character. Therefore $\beta^g-\beta$ vanishes on $\eta=1$ (additive notation); this coset generates $G_D$. The field cut out by $\beta$ over $D$ is Galois over $\mathbf Q$, and has degree at most four over $E$. Its Galois group over $E$ is abelian. In multiplicative notation $(-1)^\beta$ extends to a finite Hecke character $\omega$ of $E$ of order at most four. Explicitly choose the value on a coset generator $s$ outside $G_D$ to be a square root of $(-1)^{\beta(s^2)}$. Invariance gives the extension relation. If $\eta_1$ cuts out $D/E$, then $\omega^2\in\{1,\eta_1\}$. All conductors of these fixed characters have support above $2,3$.

## The size of a discrepancy prime

Let $\eta_2$ denote the quadratic Hecke character of $EJ'/E$. It and $\eta_1$ are independent. Let $\lambda=\omega(\chi_d\circ N_{E/\mathbf Q})$, where $\chi_d$ is the rational quadratic character for $\mathbf Q(\sqrt d)$. We seek a prime ideal of $E$ outside $6pd$ with
$$
          \eta_1=1,\qquad \eta_2=-1,\qquad \lambda=-1 .            \tag{6}
$$
Such an ideal has rational prime norm $\ell$: at an inert rational prime the norm is a square and $\eta_2$ comes from $\mathbf Q$. We have $\ell\equiv1\bmod4$, and $\ell$ splits in $J$ and is inert in $J'$. The third field in $JJ'$ is $\mathbf Q(\sqrt{-3})$, so $(-3/\ell)=-1$. Equation (5) gives a trace discrepancy modulo sixteen.

If $\ell$ is good for $A$, its two Hasse traces are distinct and congruent modulo $p$, whence $\ell\ge p^2/16$. If $\ell\mid XY$, its Tate sign forces $\ell\equiv-1\bmod p$. At this multiplicative prime the unramified residual semisimplification gives $a_\ell(A_0)\equiv\pm(1+\ell)=0\bmod p$, since the discriminant valuation in (3) of the trace calculation is divisible by $p$. But (3) here gives $a_\ell(A_0)\equiv1+\ell=2\bmod4$, so this is a nonzero multiple of $p$. Hasse now gives $\ell\ge p^2/4$. Thus every witness (6) outside the indicated primes has norm at least $p^2/16$.

For comparison this alone sharpens the conditional bound. In the original trace-field Chebotarev argument choose $h$ splitting $J$ and $\mathbf Q(i)$ but inert in $J'$, and apply the jump by eight at an odd valuation prime $q_0\mid d$. Impose also a residue modulo $5$ different from $p$. These choices for $h$ are compatible by independence of the three rational quadratic classes and by the disjoint ramification of $\mathbf Q(\zeta_5)$ from their compositum. The inertia at $q_0>5$ preserves the choices. Including $\zeta_{120}$ in the bounded-degree comparison field costs a fixed discriminant factor and excludes the primes $2,3,5$. The witness is different from $p$ and the same two Hasse arguments apply, independently of (6). The GRH least-prime bound $O(\log^2(2d))$ thus gives $\log(2d)\gg p$.

## A Gaussian ideal comparison with two varying factors on each side

Assume $d>1$. For arbitrary fixed $\epsilon>0$ we prove existence in (6) with $\ell\ll_\epsilon d^{1+\epsilon}$; the constants below may depend on the fixed character list. At every prime ideal above $q\mid d$ the varying character $\chi_d\circ N$ is ramified with conductor exponent one. This follows from the quadratic Legendre character on each split factor and the surjectivity of the residue norm on the inert factor. Consequently each of $\lambda,\lambda\eta_1,\lambda\eta_2,\lambda\eta_1\eta_2$ is nonprincipal, with conductor norm comparable to $d^2$ up to fixed factors. Delete all Euler factors at $\mathcal T=\{\mathfrak q:\mathfrak q\mid6pd\}$. Here $p\le d$ by the first-layer Tate bound. Use a superscript $*$ for this deletion.

Compare coefficient sums up to $X_0$ in the following two products over $E$:
$$
 \begin{aligned}
  F_+&=\zeta_E^* L^*(\eta_1)L^*(\lambda\eta_2)L^*(\lambda\eta_1\eta_2),\\
  F_-&=L^*(\eta_2)L^*(\eta_1\eta_2)L^*(\lambda)L^*(\lambda\eta_1).
 \end{aligned}                                                     \tag{7}
$$
The difference of their power-sum traces at a prime ideal and its powers is given by evaluation of $(1+\eta_1)(1-\eta_2)(1-\lambda)$. At an even power the middle factor vanishes. At an odd power where the first two factors survive, $\lambda$ is real because $\omega^2\in\{1,\eta_1\}$. Hence in the absence of (6) at a prime its complete local factors agree, including all powers.

Here are details of the estimates, including their use for squarefree composite $d$. The disk estimate and its truncated value at one from the [fixed Eisenstein-lattice proof, §§2–3, (2)–(6)](2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) apply over $\mathbf Z[i]$ to each of the four varying characters. The geometric input there is a fixed planar lattice whose ideals are principal, hence rotated and scaled copies of the whole lattice. The Gaussian norm cuts out the same Euclidean disk; the number of generators is four. Splitting into classes modulo a fixed integer $m_0$ absorbs every fixed Hecke factor and the dyadic part of the quadratic character. In the residue ring modulo $d$ the two factors at a split prime both have nontrivial quadratic characters, and the inert residue field has a nontrivial quadratic character. For the complete $2r$th moment over rational shifts a shift occurring just once forces a Weil square-root bound in each nondegenerate residue field. At a bad $q$ dividing its differences the extra cost is at most $q$ for the two split factors together, or for the single inert factor. Summing these costs over the distinct rational shifts is precisely the squarefree divisor count in §2. Tuples with every shift repeated have at most $r$ distinct entries and use the trivial bound. These arguments allow quadratic shifts of the characters as well as cubic ones: the simple zero or pole at a singleton has multiplicity $1$ or $-1$ and so prevents a square. Thus for $Q=d^2$ the full moment has bound $O_r(Q V^r+Q^{1/2}V^{2r}d^{o(1)})$ for shifts up to $V$. The bounded $m_0$ is chosen coprime to $d$.

For clarity the multiplicative-energy step takes $V=\lceil Q^{1/(2r)}\rceil$ and generators $u$ coprime to $d$ in a disk of squared radius $U=\min(y/(1000 m_0^2 V^2d^{2\kappa}),Q/(1000y))$ for $Q^{1/4}d^\delta\le y<Q^{1/2}d^\kappa$, where $\kappa=\delta/100$ and $r>100/\kappa$. Translation by $m_0uv$ changes $O(y d^{-\kappa})$ lattice points. There are $\gg U d^{-o(1)}$ admissible $u$. Coincidences of $\alpha/u\bmod d$ give $\alpha u'=\alpha'u$ since $4yU<Q$, hence energy $O(yU d^{o(1)})$ by the Gaussian divisor bound. Hölder and the full moment give relative saving $(Q^{1/2}/(yU))^{1/(2r)}d^{o(1)}$, a negative power of $d$. Above $Q^{1/2}d^\kappa$ use $u=1$ and energy $O(y(1+y/Q))$; above $d^8$ a complete-period tiling gives $O(d\sqrt y+d^2)$. Removing additional factors above $p$ by Möbius inversion keeps the same savings on slightly shrinking $\delta$, as in §3. Partial summation to $d^8$ and then the tiling bound to infinity give, for $Y_0=d^{1/2+\delta}$ and $c=c(\delta)>0$,
$$
 \sum_{N\mathfrak a\le y}^{*}\nu(\mathfrak a)\ll_\delta y d^{-c}
 \quad(y\ge Y_0),\qquad
 L^*(1,\nu)=\sum_{N\mathfrak a\le Y_0}^{*}
         \frac{\nu(\mathfrak a)}{N\mathfrak a}+O_\delta(d^{-c}).    \tag{8}
$$
Here and below constants may be enlarged for bounded $d$.

The fixed pair in $F_+$ has sum $c_{\mathcal T} t+O(d^{o(1)}(t^{3/4}+1))$ for norms up to $t$; the fixed pair in $F_-$ has just this error. For each fixed nonprincipal character a complete-period disk count is $O(\sqrt t+1)$, and the Gaussian unit count for the principal character is a constant times $t$ with the same error. Dirichlet's hyperbola method at $\sqrt t$ gives the stated $3/4$ error for their products. Removing the primes in $\mathcal T$ from the fixed pair uses two Möbius sums, with $d^{o(1)}$ terms. The main coefficient is the nonzero $\operatorname{Res}\zeta_E\cdot L(1,\eta_1)$ times the deleted Euler multipliers, so $c_{\mathcal T}\gg_\gamma d^{-\gamma}$ for every $\gamma>0$. Terms whose adjusted norm cutoff is $<1$ are bounded by the $+1$ errors.

Take $X_0=d^{1+4\delta}$. In either product of (7), discard terms with either varying ideal larger than $Y_0$ using (8), splitting into two disjoint cases and fixing the other three ideals before summing the long variable between its two endpoints. Reciprocal ideal sums cost only $O(\log^3(2X_0))$. For the remaining two short variables integrate the fixed pair estimate. Its total error is
$$
       O\big(d^{o(1)}(X_0^{3/4}Y_0^{1/2}+Y_0^2)\big)
             \ll_\delta X_0d^{-c'}
$$
for some $c'>0$. Using (8) twice for the leading coefficient, the difference of the original coefficient sums is therefore
$$
  X_0\, c_{\mathcal T}\,L^*(1,\lambda\eta_2)
                 L^*(1,\lambda\eta_1\eta_2)+O_\delta(X_0 d^{-c''}). \tag{9}
$$
The absolute value of the leading coefficient is $\gg_\gamma d^{-\gamma}$ for every fixed $\gamma>0$, ineffectively. One direct justification uses the compositum over $E$ of the full field of $\beta$ over $D$, $EJ'$, and $\mathbf Q(\sqrt d)$. It is abelian over $E$, Galois over $\mathbf Q$, has bounded degree and discriminant $d^{O(1)}$, and contains the fields of all the characters in (9). By Brauer–Siegel its zeta residue is $\gg_\gamma d^{-\gamma}$. Factoring the residue over $E$ and bounding the other nonprincipal values at one by $d^{o(1)}$ gives the assertion. For these upper bounds the elementary complete-period disk estimate with any polynomial-size integral modulus, truncated at a sufficiently large fixed power of $d$, followed by partial summation suffices. The finitely many removed Euler factors cost $d^{o(1)}$. Choosing $\gamma<c''$ in (9) proves the existence of (6) with $\ell\le X_0$ for $d$ sufficiently large. The remaining bounded $d$ can be absorbed by the fixed-$d$ finiteness theorem or by Chebotarev. [H. Stark, *Some effective cases of the Brauer–Siegel theorem*, *Invent. Math.* 23 (1974), 135–152, introduction](https://doi.org/10.1007/BF01405166)

Taking $4\delta$ arbitrarily small in $p^2/16\le\ell\le d^{1+4\delta}$ proves (1). The two independent runs use the same original half and its same labelled factors. In particular a factor with many large even-exponent primes still fails the test if the product of its odd-exponent primes is too small. The argument leaves open inputs in which both products satisfy (1).

## The smaller EDS term before tripling

The trace argument needs (1) of the preceding trace note and the original Tate labels for primes of $XY$. It therefore also applies at any odd multiple $mG_*$ on the scaled fixed curve for which the denominator is an exact $b_*^p>1$ with $b_*$ supported on the original poles. Formulae (3), (4), (7) and (8) of the fixed-point factorization apply to that multiple. In the fixed-square case one needs only finiteness of $p$ and $b_*$ for this auxiliary multiple, which follows directly from the generalized Fermat equation.

In particular let the actual index be $N=3r$. Write $b_0$ for the full part of $b$ supported at $q$ with $3\nmid\operatorname{ord}_q G$, and $b_1=b/b_0$. Here $3\nmid r$ and the denominator of $rG$ on both fixed scalings is $b_0^p$. It exceeds one. The integer $r$ is odd and prime to three, so $r=\pm2,\pm3$ are unavailable. If $r=\pm1$, then $N=\pm3$, whose denominator on the scaled model is one, contradicting the original nontrivial endpoint. By (5) of the fixed-point factorization there are no other indices with scaled denominator one. For this actual $r$ the two factors both exceed one by its (4): the $x=1$ case gives $y^4<243$ and $(y,6)=1$ forcing $y=1$, and the $y=1$ case is the stated Bumby equation forcing $x=1$. Thus the two order factors at $r$ each have squarefree part $\gg_\epsilon p^{2-\epsilon}$. Combining them and using the **disjoint** tripling block estimate $\operatorname{sf}(b_1)\gg_\epsilon p^{8-\epsilon}$ gives
$$
     \operatorname{sf}(b_0)\gg_\epsilon p^{4-\epsilon},\qquad
     \operatorname{sf}(b)\gg_\epsilon p^{12-\epsilon},\qquad
     \max(a,b)\gg_\epsilon p^{36-\epsilon}.
$$
The last inequality follows from $b_0\le\max(a,b)^{1/9}\exp(O(1)/p)$; apply the preceding exponents first with a smaller epsilon. The opposite endpoint is exchanged for a half of $P_+$. [Tripling source, (2), (4), and the unsigned squarefree product of the second block](2026-12-08-the-two-pole-products-in-the-tripling-at-an-original-half.md)
