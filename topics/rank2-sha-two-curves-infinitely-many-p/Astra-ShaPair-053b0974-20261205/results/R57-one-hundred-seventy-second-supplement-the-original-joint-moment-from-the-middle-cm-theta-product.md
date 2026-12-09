# The joint second moment from the middle product of two Gaussian CM theta series

**Status. Proven intermediate result. Both original finiteness goals remain open.**

Use the study primes and the original toric marking of [R167](https://github.com/Rogerhu12/math-research-public/commit/5352d1fca01ceecda133b0f66eab7ba47ded61b1) and the quaternion lattice of [R168](https://github.com/Rogerhu12/math-research-public/commit/494a899e2b1c3b00b781c9e4aa1c7ecbde127341). Thus $K=\mathbf Q(i)$, $p=\pi\bar\pi$ is sufficiently large, $\pi$ is primary and uniformizes the chosen embedding into $\mathbf Q_p$, and $\chi_{137}(p)=\chi_{-219}(p)=-1$. On $K$ write $a=\chi_{137}\circ N$, $b_0=\chi_{-219}\circ N$, $m_0=\delta_{-30003}^{-1}$, $m=a m_0$. Here $m_0^2=m^2=ab_0$ and $m^c=m^{-1}$. Let $f'$ denote the normalized form of $E':y^2=x^3+30003x$, with character $\psi'=\psi_1m_0$, tame conductor $N'=32(3\cdot73\cdot137)^2$, and $p$-roots $\alpha=\psi'((\bar\pi))$, $\beta=p/\alpha$. The first root is a unit. The integers $S_r$ and the normalized second moment $\mathcal M$ of R167 use the full original $m$-weighted shell, principal ratio generator $1+p$ and center one half of the coordinate of $-3$. In particular
$
 S_1=0,\qquad S_r-\beta S_{r-1}\equiv\alpha^r\mathcal M\pmod {p^{r-1}}. \tag{1}
$
A nonzero $\mathcal M$ implies finiteness of both usual primary groups. We express this same $\mathbf Q_p$ quantity using only the middle product in an ordinary CM packet. The outside two products vanish there in characteristic zero for the two distinct original rank-two reasons. At the first level the middle coefficient has weight four.

**The three classical products.** Let $\omega$ be the Teichmüller lift on the units at $\pi$, transported back through the chosen embeddings when forming classical series. The algebraic Hecke ideal character
$
 \lambda((z))=z/\omega(z),\qquad ((z),\pi)=1
$
is well defined because $K$ has class number one and $\omega$ fixes all four Gaussian roots of unity. Its finite conductor is $(\pi)$, its type is $(1,0)$, and under the chosen $p$-embedding its values are principal units on all fractional generators that are units at $\pi$. We also write $\lambda(z)=z/\omega(z)$ on such generators. Put $\ell=\log_p(1+p)$. For $r\ge2$ let $t=p^{r-2}$ and $k_t=(1+\lambda(3)^t)/2$. Write $\mathcal O$ for the maximal order of discriminant three from R168, $x=X+Yj$, $j^2=-3$. Its two actual columns at $\pi$ are
$
 (U_1,V_1)=(X,\bar Y),\qquad (U_2,V_2)=(-3Y,\bar X).
$
Use precisely $w_1(x)=w(x)$, $w_2(x)=w(x\pi)$, with $w$ from R168 (1), zero for norm divisible by an old prime. The old set is $S=\{2,3,73,137\}$. Define, for $b=0,t,2t$,
$
 \Phi_{i,b,t}=\sum_{\substack{x\in\mathcal O\\ U_i,V_i\in\mathcal O_{K,\pi}^\times}}
 w_i(x)\lambda(U_i)^b\lambda(V_i)^{2t-b}Q^{Nx},\qquad
 D_{i,t}=\frac{\Phi_{i,2t,t}-2k_t\Phi_{i,t,t}+k_t^2\Phi_{i,0,t}}{(t\ell)^2}. \tag{2}
$
The square in the summand of $D$ is $(\lambda(U_i)^t-k_t\lambda(V_i)^t)^2$. For $Z$ a $\pi$-unit, $t\log_p Z\in p^{r-1}\mathbf Z_p$ and $\lambda(Z)^t=1+t\log_p Z+O(p^{2(r-1)})$. Also $\log_p(-3)=\log_p3$. Hence $D$ is coefficientwise integral and its weight modulo $p^{r-1}$ at a unit column is
$
 j_r(U_i/V_i)^2,\qquad j_r(u)\equiv
 \frac{\log_p u-\tfrac12\log_p(-3)}{\log_p(1+p)}\pmod {p^{r-1}}. \tag{3}
$
This fixes the sign and the scale. All Teichmüller slopes occur. There is no division by the number of slopes.

**Full relative norm count.** For $s\ge1$ write $P_s(n)$ for the $w(x)$-weighted sum over $Nx=p^s n$, $x\notin p\mathcal O$. Include precisely the generators whose image modulo $p^s$ lies in a unit-slope line $L_s(u)=p^s\mathbf Z_p(1,0)+\mathbf Z_p(u,1)$; weight by $j_s(u)^2$. A primitive column determines the line uniquely. For $(n,\prod_{l\in S}l)=1$ the action of the full weight-two $T_n$ on the spherical quaternionic vector multiplies by $a_n(f')$. Count its relative index-$n$ subideals at each original shell ideal, exactly as for $r=2$ in R168 (8). Norm-$p^r n$ generators have multiplicity twelve from right units and two from the faithful diagonal old Gaussian unit modulo signs. For a generator $x=p^j y$ with $y$ primitive and $j<r$, containment in $L_r(u)$ is equivalent to containment of $y$ in $L_{r-j}(u\bmod p^{r-j})$. This implies $v_p(n)\ge j$, since $p^{r-j}\mid Ny=p^{r-2j}n$. Conversely a primitive generator in $P_{r-j}(n/p^j)$ gives exactly these lifts. The centered integer lifts of one digit $d$ modulo $p^{r-j-1}$ can be taken as $d+p^{r-j-1}e$ with $|e|\le(p^j-1)/2$. Their square sum is
$
 p^j d^2+p^{2(r-j-1)}p^j(p^{2j}-1)/12\equiv p^j d^2\pmod {p^{r-1}}.
$
For $j\ge r$ every slope is permitted. Their sum of squared digits is $(p-1)p^{r-1}(p^{2r-2}-1)/12$, zero modulo $p^{r-1}$ for $p>3$. Multiplying by the central $p^j$ preserves the old weight. Thus
$
 24 a_n(f') S_r\equiv
 \sum_{j=0}^{\min(r-1,v_p n)}p^j P_{r-j}(n/p^j)\pmod {p^{r-1}}.
$
Subtract $p$ times the identity at $(r-1,n/p)$ when $p\mid n$; at $r=2$ the lower statement is needed only modulo one. For primitive $x$ with vanishing first column modulo $\pi$, $x=y\pi$ with $y\in\mathcal O$, by right division in the local matrix order and invertibility at all other places. Its second column is $\bar\pi$ times the second column of $y$. Central $p$-multiples fail both column tests, including the second test after right division. This gives the identity of all positive Fourier coefficients
$
 U_p^rD_{1,t}+\lambda(\bar\pi)^{2t}U_p^{r-1}D_{2,t}
 \equiv 24\big(S_r f'-pS_{r-1}V_pf'\big)\pmod {p^{r-1}},\qquad
 V_pf'(z)=f'(pz). \tag{4}
$
Here $U_p$ takes the coefficient with index $pn$. At indices divisible by an old prime both sides are zero: the old support is imposed in (2), and the primitive standard Euler factors of $f'$ are one at all four bad primes. All series in (4) have zero constant term. No primitivity restriction on the output index $n$ remains.

**Tame type and the two torus actions.** Retain a fixed old integer $M$ as in R168 (1), sufficiently divisible for its period and old torus stabilizers. We give an explicit common tame level; it may be much larger than the new level. Set $C=6M$ and
$
                 L=12\,\operatorname{lcm}(N',36 C^6).
$
In Gaussian coordinates $(A,B)=(2U_i,2V_i)$, the conjunction of the image lattice and the old weight is periodic modulo $(C)$ in each variable: adding a multiple of $6M$ independently changes $x$ by an element of $M\mathcal O$ in either chart. Under $z\mapsto12z$, the exponents are $3NA+9NB$ in chart one, $NA+3NB$ in chart two. Partition the pair of residues by the truncated valuations at every Gaussian prime dividing $(C)$, taking the minimum with its conductor exponent. Extract the corresponding Gaussian divisors in the two variables. When the valuation saturates, the remaining variable at that prime is unrestricted. At the other primes its remaining unit residue admits the ordinary multiplicative character expansion. This proves, over characteristic zero, a finite decomposition as products of unary Gaussian theta series, with old dilations and Euler deletions. It includes the old zero residues. A remaining nonunit restriction at $\pi$ is never added: (2) requires both variables to be units there. For the exponent-zero unary factor implement this by its ordinary $\pi$-Euler deletion, a level-$p$ degeneracy; at either positive exponent its conductor at $p$ is exactly $\pi$, since $t\equiv1\bmod(p-1)$ and $p>3$. The type is algebraic; the continuous factors $1/(t\ell)^2$ occur only in linear combinations of these classical forms after embedding at $p$.

Here and below $\tau_1,\tau_2$ denote the *ideal* characters of the old unary factors: their values on $(z)$ are the finite residue Fourier characters on a generator. Summing separately over the four unit associates in each unary series removes terms for which that factor does not descend to ideals; $\lambda(i)=1$. The surviving characters have old conductors dividing $(C)$. Their individual theta series of degree $h$ in the Gaussian coordinate have weight $1+h$ and tame new level dividing $4C^2$. An extracted norm divisor divides $C^2$, all old Euler deletions can be made with norm dilations dividing $C^2$, and the two exponent scales divide nine. Thus $36C^6$ bounds the level in the divisibility sense after the common substitution $z\mapsto12z$. All these assertions follow also from the classical ideal theta construction $\sum_{\mathfrak a}(\tau\lambda^h)(\mathfrak a)Q^{N\mathfrak a}$, deleting an unramified prime $\mathfrak l$ by $1-(\tau\lambda^h)(\mathfrak l)V_{N\mathfrak l}$. Undo the common rational dilation on the whole series: for $\gamma\in\Gamma_0(Lp)$ one can multiply on the right by a power of $T$ so that the upper-right entry is divisible by twelve. Conjugation for $z/12$ then gives a matrix at the preceding level; $d\bmod p$ is unchanged and the original integral-exponent series is $T$-invariant. In particular the only varying level factor is $p$.

For an old torus unit $s$, left multiplication $x\mapsto sx$ sends the column pair to $(sU,\bar sV)$ in both charts. Directly in the defining sum
$
 w(x)=\sum_{u\in H}m(u)\,v((x_l^{-1}u_l)_{l\in S},1^S)
$
this multiplies $w$ by the *old local* character $m(s)$. The same holds for $w^\pi$. The finite idele character evaluated on the old residues of a Gaussian integer $z$ prime to $C$ is $m((z))^{-1}$, by triviality on $K^\times$, the trivial infinity type and the arithmetic ideal convention. Hence the two unary *ideal* characters of every surviving Fourier row satisfy
$
                       \tau_1\tau_2^c=m^{-1}. \tag{5}
$
Equivalently check (5) on all principal generators prime to $C$; $K$ has class number one. The valuation strata are stable under both torus unit actions, and conductor inflation does not change the equation. On rational scalars $\tau_1\tau_2$ is trivial. The two quadratic nebentypes $\chi_K$ of induction cancel. At $p$ the scalar finite part is $\omega^{-2t}=\omega^{-2}$. Thus the products are of weight $2+2t$ at $\Gamma_0(Lp)$ with exactly this nebentype and trivial tame diamond.

Right multiplication $x\mapsto xs$ acts by $(sU,sV)$ in the first chart and $(\bar sU,\bar sV)$ in the second. If $\tau_2=\tau_2^c$, (5) gives $\tau_1\tau_2=m^{-1}$. If $\tau_1=\tau_1^c$, conjugating (5) gives $\tau_1\tau_2=m$. Hence an old unary Eisenstein candidate can only belong to one of the two right isotypic spaces $m,m^{-1}$, in either column. Here is their vanishing with the actual old vector. In the character projector
$
 |H|^{-1}\sum_{s\in H}\eta(s)^{-1}w(xs)
 =|H|^{-1}\sum_{u\in H}m(u)\sum_{s\in H}
       \eta(s)^{-1}v((s_l^{-1}x_l^{-1}u_l)_{l\in S},1^S),
                                                        \tag{6}
$
the inner sum, on replacing $s$ by its inverse, is the $\eta$-toric period of the translate $R((x_l^{-1}u_l)_{l\in S},1^S)v$ times a fixed nonzero volume factor. More explicitly the old units exhaust the global torus classes because $K$ is principal, the infinite representation is trivial, and all components outside $S$ are spherical with $\eta$ unramified. Quotienting global Gaussian units modulo signs gives the same factor two as at level zero in R168. Deep old unit stabilizers can be chosen simultaneously: for $Nx$ coprime to $M$, $x_l$ is an integral unit and the principal congruence subgroup is normal. At old nonunits $w$ was defined as zero. Right multiplication by $\pi$ commutes with $s$, so (6) also applies to $w^\pi$. For $\eta=m$ or $m^{-1}$, R167 (4) gives vanishing of the central base-change value for $\pi'$; the toric period vanishes identically on all translates by Waldspurger. Therefore (6) is zero for both characters. This survives restriction to each stable old valuation stratum and finite Fourier decomposition. In particular every nonzero endpoint product in (2) has a cuspidal weight-one factor. No $p$-integral decomposition of an old complex torus period or of its Petersson period is used here.

**One integral ordinary projection.** The explicit normalized CM form in weight $2+2t$ is
$
 F_t=\mathrm{AI}_{K/\mathbf Q}(\psi'\lambda^{2t}),\qquad
                  U_pF_t=\alpha_t F_t,\quad
 \alpha_t=\alpha\lambda(\bar\pi)^{2t}. \tag{7}
$
The tame conductor is still $N'$, since the multiplying character is unramified there (at an inert or ramified old place such an unramified character of $K$ extends from an unramified character of the rational local field). At $p$ one inducing character is ramified to conductor one and the other gives exactly the displayed unit root. Every old translate $V_mF_t$, $m\mid L/N'$, has the same $U_p$-eigenvalue. There is no prime over $p$ in this degeneracy index.

For clarity define $e_t$ by the ordinary packet with good eigenvalues congruent to those of $f'$ and unit $U_p$-eigenvalue congruent to $\alpha$. Impose trivial tame diamond, and fix the total Teichmüller component of the $p$-diamond to be that of weight two with trivial nebentype. In the convention nebentype times $z^k$, the finite character at our weight is indeed $\omega^{-2}$ since $2t\equiv2\bmod(p-1)$. Leave all local old $U_l$ eigenvalues free. The full ordinary Hecke algebra of fixed tame level $L$ is finite free over $\mathbf Z_p[[1+p\mathbf Z_p]]$, and its arithmetic specializations give the full classical ordinary Hecke action in the indicated character, by [Emerton–Pollack–Weston, final version, Theorem 2.1.1](https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf#page=7). The sum of the complete local factors specified by these residual eigenvalues is an integral direct summand, hence free over the local base, retaining old degeneracy multiplicities. One may extend unramified coefficient rings to describe the idempotents and descend their sum. Tame diamond splitting has denominators prime to $p$ after excluding the fixed prime divisors of $\varphi(L)$.

At weight two with trivial nebentype, the $p$-old part of the specified packet consists exactly of the translates of $f'_\alpha=f'-\beta V_pf'$. Indeed all the fixed tame forms of weight two and level $L$ with a different eigencharacter away from $L$ can be separated by finitely many Fourier coefficients, and hence modulo every sufficiently large $p$. At $p$-new conductor one with this nebentype, a weight-two ordinary newform has $U_p=\pm1$ by the Steinberg local Euler factor. At higher conductor with unramified central character the standard local factor is one and the new vector has zero $U_p$; raising level further adds only nilpotent old directions to the existing $U_p$-unit space. Neither sign can equal $\alpha\bmod p$ here for large $p$: $a_p(E')$ is even by rational two-torsion, lies in $[-2\sqrt p,2\sqrt p]$, and is congruent to $\alpha$. Thus the weight-two ordinary packet has dimension $\tau(L/N')$, the number of tame degeneracies. This calculation is in the full trivial tame-diamond subspace. The normalized coefficient pairing with the full Hecke algebra has equal dimensions, since $a_1(T_n g)=a_n(g)$ separates all cusp forms, and commutativity gives nondegeneracy on the other side. By the control theorem the dimension in the same local summand at weight $2+2t$ is also $\tau(L/N')$. The independent old translates in (7) already provide that entire dimension: their eigenvalues away from $Lp$ reduce to those of $f'$ because $\lambda(z)\equiv1\bmod\pi$, and their ordinary roots reduce to $\alpha$. Consequently $e_t$ has exactly the whole tame-old isotypic space of $F_t$ for its image. This argument does not require a bound for the total tame level independent of the original vector; $L$ above is fixed for that vector.

There is also a direct check of the congruence needed between different weights. On the two coefficientwise integral spaces in (4) use $U_p$ and the operators $T_l$ for $l\nmid Lp$. In the two weights the factors on the $a_{n/l}$ part of $T_l$ differ by $l^{2t}\omega(l)^{-2}=\langle l\rangle^{2t}\equiv1\bmod p^{r-1}$. These operators respect (4) to that precision. In each of the two finite classical spaces use enough such good operators and $U_p$ to separate the indicated residual packet from the other residual systems, taking their union for the two spaces. For each operator $T$ use fixed integral residual lifts $c_T$ from $f'$, with $c_{U_p}=\alpha$. The products of $1-(T-c_T)^{n!}$ tend $p$-adically to the simultaneous packet projector as $n$ tends to infinity. On a maximal ideal where the deviation is a unit, high factorial powers tend to one, including its unipotent part; on a nonunit factor they tend to zero. This follows either in a finite integral Hecke algebra by reduction modulo each $p^j$, or by triangularization. The same polynomials on both sides therefore preserve the displayed Fourier congruence even with its $p^{r-1}$ modulus. This is a statement in the $q$-expansion lattices of the ordinary Hecke algebra. In particular one need not divide by an archimedean Petersson norm or by a weight-dependent CM period. Denote the projected weight-two operator by $e^{(2)}$; the two refinements $f'-\beta V_pf'$ and $f'-\alpha V_pf'$ give
$
 a_1(e^{(2)}f')=\frac{\alpha}{\alpha-\beta},\qquad
 a_1(e^{(2)}V_pf')=\frac1{\alpha-\beta}. \tag{8}
$

**Endpoint factors over characteristic zero.** In the following expressions the superscript $u$ means division of a type-one ideal character by $\sqrt N$ to make it unitary, and $\Lambda_0=\lambda/\sqrt N$. For an individual product of unary theta series, its pairing with any old vector of $F_t$ is a period for the triple with first representation contragredient to $F_t$. Restrict the three two-dimensional induced parameters to $K$. From the summands of the last two with ratio of old covariance (5), two of the resulting one-dimensional $K$-factors of the triple product $L$-function are
$
 \begin{split}
  &(\psi'^u)^{-1}m^{-1}(\Lambda_0^c/\Lambda_0)^{2t-b},\\
  &((\psi'^u)^c)^{-1}m^{-1}(\Lambda_0/\Lambda_0^c)^b .
 \end{split} \tag{9}
$
Indeed multiply $\tau_1\Lambda_0^b$ by $(\tau_2\Lambda_0^{2t-b})^c$ and then by the two inverse $F_t$ characters. They represent distinct conjugate pairs in the induced triple parameter; equivalently conjugate all three factors in the second pair if indexing the four $K$-functions by one chosen $F_t$ character. The other two $K$-factors are also unitary Hecke $L$-functions and have no pole at $1/2$. At the two endpoints (9) specializes as follows.

| Endpoint | Fixed character from (9) | Classical central factor |
| --- | --- | --- |
| $b=2t$ | $(\psi'^u)^{-1}m^{-1}=(\psi_1^u)^{-1}b_0$ | $L(E_{219},1)$ |
| $b=0$ | $((\psi'^u)^c)^{-1}m^{-1}=\psi_1^u a$ | $L(E_{137},1)$ |

Both values are zero by the original rank-two central-value calculations. This holds with both actual columns. For cuspidal factors, [Harris–Kudla, *On a conjecture of Jacquet*](https://arxiv.org/abs/math/0111238), or [Ichino's trilinear period formula](https://doi.org/10.1215/00127094-2008-052), implies the Petersson product vanishes against every vector of $F_t$, including every old translate. The product of holomorphic scalar forms is the split trilinear functional, with conjugation on its highest-weight entry. The conclusion holds also for linear combinations used in old Euler deletions. The possible weight-one Eisenstein case has already been eliminated on the actual source by (6). At the level of its parameter alone, if a finite character $\tau=\tau^c$ is extended to $\xi$ on the rational ideles via class field theory, $\operatorname{Ind}\tau=\xi\oplus\xi\chi_K$. Thus its formal two factors are the Rankin factors $L(s,F_t^\vee\otimes g\otimes\xi)$ and $L(s,F_t^\vee\otimes g\otimes\xi\chi_K)$ in unitary notation, where $g$ denotes the other unary representation. Restriction to $K$ recovers (9). We do not use the cuspidal triple theorem on an Eisenstein vector or infer its period from this formal factorization. Its coefficient in the old vector itself is zero before any period pairing.

Distinct automorphic isotypic spaces are orthogonal for the Petersson pairing, and the packet computation identifies exactly the surviving old space. Hence
$
                      e_t\Phi_{i,2t,t}=e_t\Phi_{i,0,t}=0,\qquad i=1,2. \tag{10}
$
This is an exact algebraic projection identity, valid before any reduction at $\pi$.

**The weight-four reading and the exact limit.** Define the single projected middle coefficient
$
 J_t=a_1\!\left(e_t\left(\alpha_t\Phi_{1,t,t}
                 +\lambda(\bar\pi)^{2t}\Phi_{2,t,t}\right)\right).
$
Apply the packet projector to (4), use (7)–(10) and then take the first coefficient. We obtain
$
 \frac{-2k_t\alpha_t^{\,r-1}}{(t\ell)^2}J_t
 \equiv24\,\frac{\alpha S_r-pS_{r-1}}{\alpha-\beta}
 \equiv\frac{24\alpha^{r+1}}{\alpha-\beta}\mathcal M
                                           \pmod {p^{r-1}}. \tag{11}
$
In particular $J_t/(t\ell)^2$ is integral at the chosen place. The quotient here has been obtained by projecting the integral *difference* (2). At $r=2$ this is a weight-four coefficient, with $t=1$, $\ell/p\equiv1\bmod p$, and
$
 J_1/p^2\equiv-\frac{12\alpha}{k_1\alpha_1(\alpha-\beta)}S_2
                                                 \pmod p . \tag{12}
$
For every $r$, $k_t\equiv1\bmod p^{r-1}$ and $\alpha_t/\alpha=\lambda(\bar\pi)^{2t}\equiv1\bmod p^{r-1}$. Thus (11) proves existence and identifies the exact $p$-adic limit
$
 \boxed{\displaystyle
  \mathcal M=-\frac{\alpha-\beta}{12\alpha^2}
          \lim_{j\longrightarrow\infty}
          \frac{J_{p^j}}{(p^j\log_p(1+p))^2}.} \tag{13}
$
All period conventions on the right have been replaced by a normalized CM $q$-expansion, an integral Hecke projector and the fixed old vector. The two-chart scalar $\lambda(\bar\pi)^{2t}$ belongs in $J_t$ even when it reduces to one. In particular $\mathcal M=0$ forces $v_p(J_{p^j})\ge3(j+1)$ for every $j\ge0$. A failure of that inequality for any $j$, at a single study prime, proves both usual finiteness conclusions there. Equations (11)–(13) leave open the existence of infinitely many such study primes. The nonzero rank-zero reference at the empty shell evaluates a different period; it supplies no lower bound for the middle coefficient here.


## Source and exact-arithmetic checks

Root checked the final author version of Emerton–Pollack–Weston, Theorem 2.1.1 and the convention that the weight action is nebentypus times the k-th power. The first arXiv version numbers this control theorem 2.1.2. The proof above uses its full tame Hecke algebra, retaining every old copy, and supplies the separate exclusion of other residual systems and p-new ordinary forms.

Root also read [Harris–Kudla, Sections 2 and 5](https://arxiv.org/pdf/math/0111238), including Corollary 2.3 and the final period argument. Its implication from a zero complete central triple value to vanishing of all trilinear periods applies to the actual cuspidal factors here. The possible Eisenstein rows are removed before that theorem is applied; no unramified-period or unknown period-unit hypothesis is added.

The independent [local precision script](../scripts/r172-local-logarithmic-and-imprimitive-precision.mjs) verifies the logarithmic square congruence through five p-adic digits for 960 unit pairs and explicitly sums 53 imprimitive and complete-fibre cases. Root executed it successfully on 2026-12-09 at 06:12:42 UTC. These checks concern the local identities at odd primes and do not assert any new successful study prime. The proof of the all-prime formulas and the full original comparison is given above.
