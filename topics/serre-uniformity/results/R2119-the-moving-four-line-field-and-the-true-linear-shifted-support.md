# The true moving four-line field of a rational cube and the shifted support at a single exceptional prime

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。判别式窗口与固定平方类均是命题的实质假设；全体非CM曲线的一致性仍未完成。

Let $E/\mathbf Q$ be non-CM, $J=j(E)=t^3$, with $t\in\mathbf Q$. An original prime is an actual nonsplit-normalizer prime $p>37$ of this curve. Its attained normalizer depth can be truncated. Let $P=P_K$ be a finite product of such powers at a single actual quadratic quotient $K$. Both $E$ and its true mod-three projective representation stay fixed throughout each application. Put

$$
 F=k_3=\mathbf Q\big(\sqrt{-3(t^2+12t+144)}\big),\quad
 M=\mathbf Q(\sqrt{-3}),\quad d=|\operatorname{disc}F|,\quad
 V=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q.

$$
The fields $F,M,K$ are imaginary, $F\ne M$. The field $K$ may have any class number. There are absolute $\sigma>0,\eta>0$, with the following consequences.

* For every fixed $B>0$, if $d\le(\log(3P))^B$ and $K\ne F$, then $P\ll_B(1+V)^{1/4-\sigma}$. If $h(F)>1$ the same conclusion holds for **every** $K$, including $K=F$. A bounded level is absorbed in the constant; in the $K=F$ case on this range the level is in fact bounded just in terms of $B$. No second original prime is needed.
* On a window $P\ge L\ge41,\ d\le L^\eta$, the same strict bound holds at every $K\ne F$, with at most one possible omitted $F$ over the whole window: its **odd** character $\chi_F$ would have to be the common Landau--Page exceptional character of conductor at most $1000 L^{2\eta}$. If that exceptional character is even no rotation field is omitted. For $K=F,\ h(F)>1$ the level is absolutely bounded whenever $d\le P^\eta$, regardless of zeros. The weak estimate used for conductors away from $V$ employs Siegel's lower bound. Accordingly the constants in the combined strict assertions are not asserted effective.
* Fix any rational squareclass $[c]$. Suppose
$$
             [J-1728]=[c\,p_1\cdots p_m],\qquad 1\le m\le6, \tag{1}
$$
where the distinct $p_j=2\bmod3$ are actual original primes of $E$. There is no comparability or denominator hypothesis. The four-line field lies in an explicit finite list depending only on $c$. The proof in §5 gives **finitely many possible original $j$-invariants**, for every such $F$, and hence bounds all exceptional coefficients and all their attained levels in terms of $c$. For $h(F)>1$ the same holds for $m\le8$. Seven comparable marks also suffice for all $F$; the Gaussian case admits seven arbitrary marks by the [separate weighted theorem](../results/R2119-seven-original-gaussian-three-line-marks-without-comparability.md). The finite-$j$ step does not provide an effective height bound.

The fixed Gaussian theorem [R2119, strict comparison](../results/R2119-strict-fourth-power-saving-for-the-actual-gaussian-three-line-field.md) used the original four-line representation when $F=\mathbf Q(i)$. [R2119, one original rotation](../results/R2119-one-original-rotation-character-and-all-other-quotient-field-conductors.md) used a characteristic-$p_0>37$ rotation from an additional original prime. Here the anchor is always the original three-division field, possibly of arbitrarily large discriminant and class number. Its quartic conductor can be as large as the full shifted support. We first give a detector independent of that conductor and then account for its exact large local factors at the same primes as the tested quotient.

## 1. The mod-three rotation and its actual local conductor

The four true three-isogeny lines have image $D_8\subset S_4=\mathrm{PGL}_2(\mathbf F_3)$. For recall, the cubic resolvent has a rational root when $J$ is a cube, so the image lies in a Sylow two subgroup. Transitivity follows from the exclusion of a rational three-isogeny and split-normalizer at three: a nontransitive group fixes a point or preserves a pair; a transitive proper subgroup of this dihedral group is regular, and has no nonidentity element with a fixed line, whereas complex conjugation fixes two lines and exchanges the other two. The determinant modulo squares is the permutation sign, since both are the unique index-two character of $S_4$. The rotations form the cyclic order-four projective nonsplit Cartan. Its fixed quadratic field is $F$ as displayed, from the actual four-line resolvent as in [R2086, I](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md). It is imaginary because the displayed quadratic polynomial in $t$ is positive, and differs from $M$ because the odd four-cycles belong to the rotation group, whereas $G_M$ has square determinant.

Fix either faithful complex character $\omega:G_F\to\mu_4$ of this rotation group. Conjugation from the other coset inverts it; its square on $G_F$ is exactly $\kappa=\chi_M\circ N_{F/\mathbf Q}$ by the determinant computation. Its class-field character is a finite-order ideal character, including over nonprincipal ideals; nothing in its definition requires $h(F)=1$. Let $D=|\operatorname{disc}K|$, $\lambda=\chi_K\circ N_{F/\mathbf Q}$. If $K\ne F$, $\lambda$ is nonprincipal. On $G_F$ the kernel of $\lambda\kappa$ is proper unless $K=M$ (the fourth possibility $FM$'s other quadratic subfield is real). Write

$$
 T=\prod_{q\mid D,\ q\nmid6d}q,\qquad W=V/T .

$$
The odd original ramification inclusion [R1318, §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) gives $T\mid V$, $D\le 24dT$. At every $q\ge5$ the following statements use the actual three-division points, including when $q$ is a coefficient of $P$.

If $q$ is a pole, $-v_qJ$ is divisible by three. Tate uniformization then gives projectively trivial inertia at three: the uniformizer Kummer exponent vanishes modulo three and the potentially multiplicative quadratic twist is scalar. At potential good $q$, $3\mid v_q\Delta_{\min}$, since $v_qJ=3v_qc_4-v_q\Delta_{\min}$. The tame geometric order is $12/\gcd(12,v_q\Delta_{\min})$, hence $1,2,4$. An order-four generator has square $-1$, so its image on projective $E[3]$ has order exactly two; the kernel of reduction on the prime-to-$q$ three-adic module is torsion-free at level three. The order-four case occurs precisely when $v_q\Delta_{\min}$ is odd. It forces $j$ reducing to $1728$, since the automorphisms must contain order four and $q\ge5$. Conversely positive odd $v_q(J-1728)=2v_qc_6-v_q\Delta_{\min}$ forces the same parity. Therefore the projective inertia is trivial outside $V$, and at each prime of $V$ its order is two. If $q\mid d$, passing to $F$ kills that inertia. If $q\nmid d$, it is the unique order-two element of the rotation group at every place above $q$.

At every $q\mid T$ the two characters $\lambda,\omega$ consequently have the *same* nontrivial tame quadratic inertia at each place of $F$: for $\lambda$ use the surjective residue norm for unramified local extensions, including the two separate split places. Thus $\tau=\lambda\omega$ is unramified at all these primes. The norm-pulled character $\lambda$ is unramified at primes of $d$ away from six even when $K$ ramifies too: the inertia squareclass is killed in the ramified quadratic base. It follows that away from six $\tau$'s conductor divides $W\mathcal O_F$; the absolute exponents at two and three are bounded, as all the fields cut out here have bounded degree locally and $\mathbf Q_\ell$ has only finitely many extensions of each such degree. We do not use an identification of characteristic-three geometric inertia on $E[3]$ at the residue prime three. The original coefficient $p>37$ itself is a legitimate residue prime throughout this mod-three conductor computation.

## 2. The first detector, with no dependence on $W$

Write $s=\chi_F$. At any rational prime $r\ge5$ unramified in the stated quadratic signs, with $s(r)=1,\ \chi_M(r)=-1$, every Frobenius lift lies in the original rotations and is odd, so has projective order four and trace nonzero modulo three. Such $r$ is not a pole: on the Tate three-torsion the diagonal ratio is $r=-1\bmod3$, so every lift has projective order two, also after twisting. A Frobenius lift on a potentially good elliptic curve can be realized as the true degree-one good Frobenius by a totally ramified good extension, by taking its section after quotienting finite inertia. Thus the integer trace $a_r\ne0$ satisfies $|a_r|\le 2\sqrt r$. At its own original coefficient the degree-one good fibre is supersingular, with zero trace, so $r$ is not any coefficient under test. If $\chi_K(r)=-1$ the same trace is divisible by all $P$, giving $P\le2\sqrt r$. This argument did not exclude original bad primes from the test.

When $K=M$, two independent signs $s,\chi_M$ suffice. For $K\ne F,M$ there are three independent signs: a product of two distinct imaginary characters is even. There exists a rational prime realizing all the requested signs with $r\ll(6dD)^C$, $C$ absolute effective, by the least-prime theorem for a degree-at-most-eight multiquadratic extension, adjoining a fixed cyclotomic factor to exclude 2,3. See [Thorner--Zaman, Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=2); its discriminant and conductors here are absolute powers of $6dD$. For $K=M$ this gives $P\ll (6d)^C$, bounding $P$ whenever $d\le P^\eta$ with sufficiently small absolute $\eta$, and under any fixed polylogarithmic condition after enlarging its lower threshold. For the rest of the proof $K\ne F,M$. The same argument and $D\le 24dT$ give

$$
 P\ll(6dT)^C,\qquad \log(3P)\ll\log(3T),\qquad d\le T^{a_0},           \tag{2}

$$
where the last two conclusions for large $P$ hold with $a_0>0$ as small as subsequently prescribed, by choosing $\eta$ sufficiently small. Fixed powers of $\log P$ satisfy the same conclusions eventually with constants depending on that power. Thus bounded $T$ is harmless.

There is also the following weak estimate, for every fixed $e>0$ sufficiently small:

$$
                             P\ll_e T^{1/4+e}.                         \tag{3}

$$
Here and below (2)'s $a_0=a_0(e)$ can be decreased first. We supply the analytic details shared by (3) and the strict estimate.

Use first the $F$-ideal series

$$
       A_0(s)=\zeta_F^*(s)L_F^*(s,\kappa\lambda),\qquad
       B_0(s)=L_F^*(s,\kappa)L_F^*(s,\lambda).

$$
The star here removes precisely primes over $6dD$. If no prime used by the preceding three-sign detector occurs through $X$, the two coefficient sums agree through $X$. Indeed at a degree-two prime both norm signs are positive; at a split prime both local products agree unless $\kappa=\lambda=-1$, including their full Euler polynomials at all powers. The long part of each series is one copy of the primitive quadratic residue character of the norm at every prime of $T$; its other factors have small modulus. The fixed principal kernel in $A_0$ has its usual residue and the nonprincipal kernel $\kappa$ in $B_0$ has zero mean.

Here is the exact moving-field short-sum input. Let $e'>0$ be fixed, $Y=T^{1/2+e'}$, $X=T^{1/2+3e'}$. In either the preceding pair or the pair below, the character with the long conductor is respectively $\kappa\lambda,\lambda$ or $\omega,\lambda$. At every prime of $T$ it has the norm quadratic on inertia. Dividing by the rational Jacobi symbol of the norm removes all these local conductors; it need not remove a nontrivial ordinary class character. The remaining modulus including deletions away from $T$ divides

$$
 Q_0\mathcal O_F,\quad Q_0=C_0 d\quad\hbox{for }A_0,B_0,\qquad
 Q_0=C_0 d W\quad\hbox{for the second pair},

$$
with one absolute $2,3$-smooth constant $C_0$; enlarging a modulus does not delete its extra primes. The fixed kernels have conductor in the same modulus. We use $Q_0\le T^{a(e')}$ and $(Q_0,T)=1$. The latter holds since $T,W$ are disjoint products of rational primes and $(6d,T)=1$.

For each inverse ideal class choose an integral ideal $\mathfrak a$ of norm $n\le 2\sqrt d$; put $T'=T/(T,n)$. Writing $\mathfrak a\mathfrak b=(\alpha)$, an ideal in the original class is represented exactly $w_F\le6$ times by $\alpha\in\mathfrak a$ in the disk $|\alpha|^2\le n y$ for $N\mathfrak b\le y$. The variable factor is exactly $(N\alpha/T')/(n/T')$. The remaining bounded weight of each ideal, including the true remaining deletions, is periodic on the lattice in $\alpha$ modulo $Q_0 n^2\mathcal O_F$, prime to $T'$. This uses $\mathfrak b=(\alpha)/\mathfrak a$ in its actual (possibly nonprincipal) class, and $n\mathcal O_F\subset\mathfrak a$; the local conductor and exact valuation at a deleted prime are respected by translation by $Q_0n\mathfrak a$, also at a lost $q\mid(T,n)$. The disk proof [one-original-rotation, §2 and the power-sized extension](../results/R2119-one-original-rotation-character-and-all-other-quotient-field-conductors.md) applies after replacing its small rational modulus $24dp$ by $Q_0$. More precisely its complete moment at each rational-shift parameter $v_0$ and fixed integer $j$ is

$$
 \ll_{j,\gamma} (T')^\gamma\big((T')^2 v_0^j+T'v_0^{2j}\big).

$$
This uses Weil's bound at the one quadratic residue field or the product of two rational residue fields; no prime of $T'$ ramifies in $F$. Its equal-fraction energy is bounded by ideal-divisor counts, with only $d^{O(1)}$ loss and no factorial of the class number. In the proof the multiplier disk of squared radius $B_0'\gg(T')^{c(e')}$ contains $\gg B_0'/(\sqrt d(\log(3T'))^2)$ admissible multipliers up to the boundary error $(T')^{o(1)}(1+\sqrt {B_0'})$; this remains a lower bound after making $a(e')$ small. The loss from at most $(Q_0n^2)^2$ residues, $O(\sqrt d\log(2d))$ classes, $n\le2\sqrt d$, and $T/n\le T'\le T$, is absorbed by decreasing $a(e')$ *after* fixing the moment. Thus above $Y$ up to $(Q_0dT)^8$ both long character sums are $O_{e'}(yT^{-b})$. Beyond that scale complete-period cancellation and the boundary of a lattice fundamental domain give $O((Q_0d)^C(T\sqrt y+T^2))$; increasing the cutoff by an absolute fixed power if necessary gives the same negligible tail at one. All individual ideal counts are bounded by $O(y\log(2y))$ independently of $F$.

The fixed principal kernel has count $\kappa_0y+O((dQ_0)^C T^{o(1)}(1+\sqrt y))$, with its actual residue $\kappa_0$; a nonprincipal small ray character has zero linear term, by summing the ray weights over all classes. This follows by the same disk count with fixed residue decompositions, followed by Möbius deletion at $T$. Summing the variable ideal first through $Y$ costs $O((dQ_0)^C T^{o(1)}(Y+\sqrt{XY}))$. Beyond $Y$ the complementary norm is $\le X/Y$ and the long character saves its fixed power. Partial summation extends the truncated main term to the actual starred value at one. Consequently the sharp sums in each pair are

$$
                         A(X)=\rho X+O(XT^{-b'}),\qquad
                         B(X)=O(XT^{-b'}),\qquad
                         \rho=\operatorname{Res}_{s=1} A(s),          \tag{4}

$$
for some $b'=b'(e')>0$. This reduction uses the full lattice and energy estimates of the cited proof, independently of the origin of the small characters.

For $A_0$, its residue is a product of positive rational real $L$-values at one for $\chi_F,\ \chi_M\chi_K,\ \chi_F\chi_M\chi_K$, times the corrections for omitted factors. All three characters are nonprincipal here; primitive discriminants are $\ll dD$, and removed factors cost $T^{o(1)}$. Siegel's quadratic lower bound therefore gives $\rho\gg_\gamma T^{-\gamma}$ for every prescribed $\gamma>0$ with an ineffective constant. Take $\gamma<b'$. A detector prime now has $P^2/4\le r\le X$; taking $3e'/2<e$ proves (3). Only the weak application at this point uses possibly varying *long* real $L$-values at one.

## 3. Cancellation on the moving conductor, strict comparison and real zeros

We need the strict analysis only when $W\le T^{a_1}$, with $a_1>0$ to be chosen after the power savings in (4). Use the same narrow family of actual characters

$$
    A(s)=\zeta_F^*(s)L_F^*(s,\lambda\tau)
          =\zeta_F^*(s)L_F^*(s,\omega),\qquad
    B(s)=L_F^*(s,\lambda)L_F^*(s,\tau).

$$
Delete exactly the primes over $6dV$ in both series. This time $\omega,\lambda$ are the long characters; $\tau$ is the small quartic character by the local cancellation in §1, and is nonprincipal since $\tau^2=\kappa\ne1$. Equation (4) now applies with $Q_0=C_0d W$.

At a split rational prime $r$ outside the deletion the coefficient of $r^{-js}/j$ in $\log A$ is $2+2\lambda(\mathfrak r)^j\Re(\tau(\mathfrak r)^j)$. At an inert prime, $\lambda((r))=1$. Also $\omega((r))=1$: a lift of rational Frobenius is a projective reflection in $D_8$ and squares to the identity. Thus all positive factors are supported on nonnegative coefficients $a(n)\le d_4(n)$, and the coefficients of $B$ are exactly $\chi_K(n)a(n)$. When $\chi_K(r)=-1,\tau(\mathfrak r)=1$ at a split prime, its positive Euler factor is $(1-r^{-2s})^{-2}$, so all odd powers vanish. Every integer of negative sign and nonzero weight has to an odd power a split prime with $\chi_K(r)=-1,\tau(\mathfrak r)\ne1$. For this prime, $\omega(\mathfrak r)\ne-1$. A rotation on the three-torsion has trace zero exactly when its eigenvalue ratio equals $-1$, so every good lift has nonzero trace modulo three. As before a nonpole implies $P\le 2\sqrt r$ and cannot be a coefficient in $P$. At a pole the defined exterior normalizer sign gives $r=-1\bmod P$ at all coefficients. It is not legitimate to discard all these poles as in the first test, as now the rotation may be trivial.

For completeness we give the real-axis normalization. Let $s_x=1+1/\log x,\ z=X^\theta,\ y=X^{1-\theta}$. The quartic logarithmic coefficient dominates one half of $2-2\Re\tau(\mathfrak r)^{2j}$. Indeed the right side before division is zero for real $\tau^j$, and it is four for $\tau^j=\pm i$, when the left side is two. At inert rational primes the minorant is zero. Termwise monotonicity then gives

$$
 \frac{A(s_z)}{A(s_X)}
 \le\left(\frac{\zeta_F^*(s_z)}{\zeta_F^*(s_X)}
                 \frac{L_F^*(s_X,\kappa)}{L_F^*(s_z,\kappa)}\right)^{1/2}.
                                                                    \tag{5}

$$
The star corrections have logarithmic derivative $O((\log\log(30T))^2)$, since all deleted rational primes divide $6dV\le T^{O(1)}$ in this range. Their products and inverses at one cost at most fixed powers of $\log(3T)$.

The nonreal character $\omega$ has conductor logarithm plus base discriminant logarithm $O(\log(3T))$, bounded below by $\gg\log(3T)$ for large $T$ since every $q\mid T$ occurs. Its $L(1)\gg(\log(3T))^{-C}$ effectively and $L_F(s_X,\omega)/L_F(1,\omega)\ll1$ with absolute constants. These follow from the nonreal finite Hecke explicit-formula argument in the one-original-rotation theorem, §3. The square $\kappa$ has no pole; $3+4\cos u+\cos(2u)\ge0$ rules out a near-real zero, and the explicit formula comparing to $1+1/\log(3dN\mathfrak f_\omega)$ bounds the real logarithmic derivative by $O(\log(3dN\mathfrak f_\omega))$ in the required interval. Paired factors on conjugate primes give real positive values; at the real axis to the right of one the elementary Euler lower bound is $\zeta_F(s)^{-1}\gg(s-1)^2$. See [Thorner--Zaman, Lemma 2.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=9).

The base zeta is $\zeta L(\chi_F)$. For $d\le(\log(3P))^B$, Siegel gives $L(1,\chi_F)\gg_B(\log(3P))^{-1/4}$ by choosing its exponent in terms of $B$. The elementary period bound $|L'(\sigma,\chi)|\ll\log^2(3f)$ for $1\le\sigma\le2$ follows by absolute summation to $f^2$, then partial summation using complete periods. Therefore the ratios of $L(\chi_F)$ at $1,s_X,s_z$ tend to one, by (2), uniformly beyond a threshold depending on $B,\theta$. This use of Siegel for relative variation is only on a polylogarithmic window. If $d\le\log^2(3P)/(\log\log(30P))^6$, the effective elementary $L(1,\chi_F)\gg d^{-1/2}$ suffices for this step.

On the larger window $d\le L^\eta,\ P\ge L$, the [Landau--Page theorem, Ford--Maynard--Tao Lemma 2.1](https://www.ford126.web.illinois.edu/wwwpapers/primegaps_chains.pdf#page=4) at $Q=1000L^{2\eta}$ provides a single possible exceptional character, the same for the entire window. For $\chi_F$ outside it the explicit real zero sum and comparison at $1+1/\log Q$ give $|L'/L(s,\chi_F)|\ll_A\log Q$ on $1\le s\le1+A/\log Q$, as in the two-anchor extension of the one-original-rotation theorem. Thus $L(1,\chi_F)\gg1/\log Q$, and the ratios at the two indicated points and at one differ from one by at most $\exp(O(\log Q/(\theta\log X)))$, as close to one as needed by decreasing $\eta$ after $\theta$.

There is **no second exclusion** for the varying *even* character $\chi_F\chi_M$. In fact $L_F(s,\kappa)=L(s,\chi_M)L(s,\chi_F\chi_M)$ after primitive local completions; any difference in the starred Euler factors is covered by the preceding deletion estimate. For each nonprincipal primitive real Dirichlet character of conductor $f$,

$$
               L'/L(s,\chi)\ \ge -C\log(3f)\qquad(1<s\le2).

$$
The completed logarithmic derivative in the real explicit formula has zero contribution $\sum_\rho\Re(1/(s-\rho))\ge0$, with the conductor and gamma terms subtracted at size $O(\log(3f))$. Hence $L(s_X,\chi)/L(s_z,\chi)\le\exp(O(\log(3f)/(\theta\log X)))$, since $s_X<s_z$. This is the required direction in (5), even for a real exceptional zero. Under the polylogarithmic hypothesis it tends to one, and in the power window it is as close to one as needed. The only possibly excluded character therefore has to be the actual *odd* $\chi_F$.

Combining these estimates, in either asserted window we have

$$
       A(s_X)\ll \rho\log X,\qquad \rho\gg(\log(3T))^{-C'},\qquad
       A(s_z)\le 2\theta^{1/2}A(s_X)

$$
for sufficiently large levels. The constant in the first inequality is absolute after the thresholds, uniformly in $0<e'<1/20$ and the subsequently fixed $\theta$. If $P^2/4>y$, all negative weight up to $X$ comes either from Tate detectors $r=-1\bmod P$, whose total is $O(X\log^4(2X)/P)$ by $d_4(rm)\le4d_4(m)$, or from terms $rm$ with a unique $r>y$ and $m\le z$. The Tate error is negligible relative to $\rho X$, unless $P$ is already at most a fixed logarithmic power of $T$ and the conclusion follows immediately. The other terms sum to at most $C X A(s_z)/\log y$, by the rational prime upper bound and $m^{1/\log z}\le {\rm e}$. But (4) gives $A(X)-B(X)\sim \rho X$. Choose $\theta$ first so small that $C'\sqrt\theta/(1-\theta)<1/3$, then $e'=\theta/24$ and then $a_1,a_0,\eta$ in that order (all small enough). We obtain

$$
       P\ll T^{(1/4+3e'/2)(1-\theta)}\le T^{1/4-\sigma'}
                      \quad\text{when } W\le T^{a_1}.                 \tag{6}

$$
Finally fix $0<\beta<a_1/(1+a_1)$. When $T> V^{1-\beta}$ we have $W\le T^{a_1}$. In the remaining case (3) gives $P\ll_e V^{(1-\beta)(1/4+e)}$, also strictly below $V^{1/4}$ after decreasing $e$. In using (3) further reduce $a_0,\eta$ for this choice, with no change in the established strict exponent. This proves the first two assertions for $K\ne F$.

## 4. The remaining true field and a single linear factor of the original cube

The nonprincipal-ideal comparison [R2118, effective same-class primes and all the original Cartan depths](../results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) gives, when $h(F)>1$, $P_F\ll (d\log^6(3d))^{24}$ for the full product at the same actual field $F$. In particular $P_F\ll d^{25}$ with an absolute effective constant after absorbing small $d$. On the polylogarithmic window this bounds $P_F$ in terms of $B$. On the power window take $25\eta<1$; it bounds $P_F$ absolutely. This step applies only when the actual coefficient field under test equals the original four-line field. The remaining class-number-one comparison for the fixed-squareclass application is treated in §5.

There is a more concrete form of the resulting bound. In lowest terms write $t=A/B_0$, $B_0>0$, and put

$$
 V_-=\prod_{\substack{q\ge5,\ q\mid A-12B_0\\v_q(A-12B_0)\ {\rm odd}}}q.

$$
The two factors $t-12,\ t^2+12t+144$ of $t^3-1728$ have disjoint positive support outside six (their resultant is $432$); both have poles at denominators, the latter of even order. Therefore

$$
                     V=V_-\prod_{\substack{q\mid d\\q\ge5}}q .       \tag{7}

$$
All primes in the last product split in $M$, since $t^2+12t+144=N_{M/\mathbf Q}(t-12\zeta_3)$ and inert-prime norm valuations are even. In particular the strict lower bound can be stated just for the **one linear numerator** $A-12B_0$: under the first two windows in the theorem, $V_-\gg P^{4+c_2}$ for an absolute $c_2>0$, with bounded levels included through $1+V_-$. To see this, the proved bound on $P$ gives $1+V\gg P^{4+c_3}$ for some $c_3>0$. Divide by $d$ in (7); $d$ is subpower on the first window, and we can choose $\eta<c_3/2$ on the second. This applies to any individual original prime as well as to the full same-quotient product. For any **fixed** four-line $F$ of class number greater than one we consequently have $P_K\ll_F(1+V_-)^{1/4-\sigma_2}$ for every $K$, independently of the denominator $B_0$. In particular every curve satisfying these hypotheses with bounded $V_-$ has all its original levels bounded uniformly.

Under (1), every prime outside six of odd positive shifted valuation lies in the squarefree support of $c$ or among the $p_j$. By the splitting restriction in (7), none of the $p_j=2\bmod3$ contributes to $d$ outside the fixed support. A fundamental quadratic discriminant has bounded exponents at two and three. For instance

$$
 d\mid 24\prod_{\substack{q\ge5,\ v_q(c)\ {\rm odd}\\q=1\bmod3}}q.

$$
This bound only concerns $F$; the quotient fields $K$, the actual two-division discriminant, and the denominator of $J$ are allowed to vary. For the fixed finite list of $F$, each $K\ne F$ satisfies the strict bound. If $h(F)>1$ the same is true uniformly for $K=F$ by the preceding comparison. With $p_*=\max_j p_j$ we have $V\ll_c p_*^4$, hence $p_*\ll_c p_*^{1-4\sigma}$ for large $p_*$, a contradiction. This bounds $V$ itself in terms of $c$, hence every attained power from every field. There are then boundedly many possible coefficient primes and their full product is bounded as well. At this stage the class-number-one alternative forces an unbounded largest selected coefficient to have $K_{p_*}=F$. Section 5 removes this alternative in the stated ranges. The Gaussian comparison can be used separately for $F=\mathbf Q(i)$.

Here is an arithmetic calibration of the linear-factor assertion on a non-Gaussian class-number-greater-than-one field, in which denominators can be made arbitrarily large for **each** of unboundedly many true linear supports. Set $c_0=469=7\cdot67$, $F=\mathbf Q(\sqrt{-1407})$. The radicand $-3\cdot7\cdot67\equiv1\bmod4$ is a fundamental discriminant; its class number exceeds one, e.g. the ramified prime over three would have to be generated by a number of norm three if the class number were one, but a nonreal element in this ring has norm at least $1407/4$, and an integer has square norm.

There are infinitely many positive integers $t_0$ with $t_0^2+12t_0+144=c_0 y_0^2$: start with $(t_0+6,y_0)=(19,1)$ of norm $-108$ in $\mathbf Z[\sqrt{469}]$, and multiply by powers of a positive norm-one integral Pell unit. Put $a=t_0-12>0$. The odd squarefree supports of these $a$ outside six are unbounded. Otherwise only finitely many positive squareclasses $c'$ of the $a$ would occur; for any fixed positive squarefree $c'$, $a=c' z^2$ imposes

$$
             469 y_0^2=(c' z^2+18)^2+108 .

$$
Its degree-four polynomial has distinct roots (a common derivative zero would have $z=0$ or $c'z^2+18=0$, neither annihilates the polynomial). The smooth completion has genus one and [C. L. Siegel, *Über einige Anwendungen diophantischer Approximationen*, Abh. Preuss. Akad. Wiss., Phys.-Math. Kl., Nr. 1 (1929), 1–70](https://doi.org/10.1007/978-88-7642-520-2_2), reprinted in the linked edition, gives only finitely many integral points for this fixed $c'$. This contradicts the growing Pell solutions. No effective bound from Siegel is needed for the calibration.

For each such $a$, hold the integer $a$ fixed and vary $B_0>0$ with $(a,B_0)=1$. To preserve $F$ for $t=12+a/B_0$ it suffices that

$$
          4\cdot469\,y^2=3(24B_0+a)^2+a^2.

$$
There is the integral seed $(B_0,y)=(1,y_0)$. In $\mathbf Z[\sqrt{1407}]$ the pair $(3(24B_0+a),2y)$ has norm $-3a^2$. Multiply by powers of a totally positive norm-one Pell unit congruent to $1\bmod 144a\mathbf Z[\sqrt{1407}]$; such a power exists in the finite quotient. This gives positive $B_0\to\infty$ with $B_0\equiv1\bmod a$ and the displayed equation preserved. For $t=(12B_0+a)/B_0$, the linear numerator in (7) is precisely the same $a$. The nonintegral $J$ among these are non-CM, since rational CM invariants are algebraic integers. Thus for each support in this calibration the established bound concerns all exceptional coefficients of curves of unbounded height with that single linear numerator; neither their existence nor a bounded coefficient list independent of all $a$ is being assumed. The theorem still leaves unrestricted the original regime where both the four-line discriminant and the shifted support can grow with an isolated coefficient.

## 5. Closing the fixed-class linear-contact exception, including an isolated coefficient

The following strengthens the last conclusion of §4. For **any** fixed rational squareclass $c$, let a non-CM curve with $J=t^3$ satisfy (1), with $m\ge1$ distinct actual primes $p_j>37,\ p_j=2\bmod3$. In each of the following ranges, the entire set of possible $j$-invariants is finite in terms of $c$ (and the indicated comparability constant), so all coefficients at all fields and all their actual levels are bounded.

* $m\le6$, with no ordering or comparability condition, for all $F$. The non-Gaussian proof is given below, and the Gaussian six-mark bound is the weighted corollary of the cited common-three-mark theorem.
* If $h(F)>1$, the range is $m\le8$, without comparability. One can also use $m\le8$ when no unbounded marked coefficient has field $F$, in the sequence formulation below.
* For $m\le7$ comparable, $p_j\in[X,CX]$ with $C$ fixed, there is no restriction on $F$.

In particular the class-number-one alternative left in §4 cannot survive a single marked coefficient or the stated bounded numbers of them. The non-Gaussian argument uses the rational relative CM character on the full group product from [whole-modulus trace rigidity](../results/R2119-ordinary-trace-rigidity-and-the-cubic-contact-divisor-at-the-whole-cartan-modulus.md); it does not assume a rational CM comparison at the marked primes. The separate Gaussian case can use any stronger noncomparability range already established in [the common-three-mark theorem](../results/R2119-a-common-gaussian-three-mark-and-seven-comparable-original-primes.md).

Suppose to the contrary that the largest marked coefficient is unbounded, and pass to a sequence. The field $F$ belongs to the finite list in §4, so fix it. Marks in the support of $6c$, and bounded marks if desired, can be absorbed in a new fixed squareclass on a subsequence, leaving at least one growing mark. Every remaining $p_i$ has $v_{p_i}(J-1728)$ odd. It cannot be a pole at its own coefficient, so this valuation is positive. A potentially supersingular degree-one good reduction with special invariant 1728 in characteristic $p_i\ge5$ requires $p_i=3\bmod4$. Thus all these $p_i=11\bmod12$; this deduction did not impose their residue modulo four as an extra hypothesis. Let $G$ be the sum of $\log p_i$ at the marked primes with field $F$, and $H$ the sum for the other $h$ marked coefficients. Put $S=G+H$; all changes from the absorbed marks contribute bounded constants. We have $\log(1+V)\le S+O_c(1)$, and the same bound for $\log(1+d_2)$ with $d_2=|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|$.

For each of the $h$ other rows let $x_i=\log p_i$ and draw an edge to $j$ exactly when $p_j$ ramifies in $K_i=K_{p_i}$. All odd ramification outside the fixed set is among the moving marks by R1318. The own coefficient is unramified. No two $3\bmod4$ marked primes have both oriented edges, by the [cross-prime ramification theorem, §1](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md); the Legendre-symbol signs would contradict quadratic reciprocity. The rows with field $F$ have no outgoing edges to a growing prime because $F$ is fixed. The weak estimate (3) for fixed $F$ gives for every $\epsilon>0$

$$
         (4-\epsilon)x_i\ \le \sum_{j:\ i\to j}\log p_j+O_{c,\epsilon}(1).
                                                                  \tag{8}

$$
The $K_i=M$ case is already bounded by the two fixed signs in §2. Multiplication by $x_i$ and summation, with $Q=\sum_{K_i\ne F}x_i^2$, give

$$
       (9-2\epsilon)Q\le H^2+2HG+O_{c,\epsilon}(H),\qquad
       (9-h-2\epsilon)H\le 2hG+O_{c,\epsilon}(1)\quad(h>0).          \tag{9}

$$
The unordered internal pairs contribute at most $(H^2-Q)/2$. If $h(F)>1$ all $F$-marks are bounded by the nonprincipal-ideal theorem, so $G$ is bounded. For $h\le8$, (9) is already a contradiction. The same argument handles any case with bounded $G$.

Now take $F\ne I=\mathbf Q(i)$ of class number one and unbounded $G$. The case $F=M$ is impossible from the three-line determinant. The remaining possibilities lie among the seven class-number-one fields with units $\{\pm1\}$ (in fact the discriminant $-11$ does not occur by (7)). Use the rational CM reference $A$ for this field; after discarding fixed coefficients it is good at all the remaining $p_i$. Write $P_F'$ for the product of the growing marked primes in this one field, hence $\log P_F'=G$. In the whole-modulus theorem the relative characters are $\nu_i=\lambda_i/\psi_{A,i}$, with common quadratic character $\nu_i^6$. At any such own coefficient $p_i$, $J$ is a unit with odd $v_{p_i}(J-1728)$. Its minimal discriminant valuation $\delta$ is odd and a multiple of three, so the exact prime-to-$p_i$ rank-one finite character in [R294, (294.4)–(294.5)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) has order $12/(12,\delta)=4$. More explicitly the finite factor on tame inertia in the matched orientation is $\omega_2^{-\delta(p_i^2-1)/12}$, up to the common conjugation. Its sixth power is nontrivial. This pays the coefficient place and excludes a mere quadratic comparison with the CM curve; using faithfulness of a prime-to-$p_i$ representation *as if* it were the action on $E[p_i]$ would not suffice.

The original positive cubic support $U_3=1$, since $J$ is a rational cube. The effective bound (3) in the whole-modulus theorem implies that at every sufficiently large marked prime its cubic character $\nu_i^4$ is trivial. Therefore its last case with common nontrivial quadratic character and all cubic characters trivial gives the **single product** bound $V\gg_\epsilon (P_F')^{2\sqrt{\mathrm e}-\epsilon}$. The alternatives are not mixed between independently chosen local twists. It follows that

$$
                   H\ge (2\sqrt{\mathrm e}-1-\epsilon)G-O_\epsilon(1).
                                                                  \tag{10}

$$
This also proves a single-prime statement outside (1). For any fixed non-Gaussian $F$ of class number one, if an arbitrary rational cube has $V_->1$, any $q\mid V_-$ is outside $d$ by (7); its actual order-four inertia over $F$ forces the common $\nu^6\ne1$ at every attained group with $K=F$, including $p=q$ by R294. For sufficiently large $P_F$ the same conclusion about the cubic characters holds after removing the finitely many bounded *layers* permitted by the bound (3) of the whole-modulus theorem. Thus $P_K\ll_{F,\epsilon}(1+V_-)^{1/(2\sqrt{\mathrm e})+\epsilon}$ for **every** $K$, by also using §§1–4 for the other fields. If $V_-=1$, the separate exact-CM alternative from $U_3=1,\ V\mid d$ remains possible.

For $h\le4$, (9) gives $H/G\le8/5+o(1)$ after sending $\epsilon$ to zero, contradicting (10). For $m\le5$ this is the only case with unbounded $G$. For $m=6$ the only case left has $h=5$ and exactly one mark at $F$. Divide all logarithms by $G$, giving the weight one to this last column. On a subsequence all five weights converge, by (9). Denote the resulting five nonnegative weights again by $x_i$, their sum by $H$, and let $\Lambda=\sum (x_i-H/5)^2$. The inequalities for arbitrarily small fixed $\epsilon$, followed by passage to the subsequence and then $\epsilon\downarrow0$, give

$$
      2.29\le 2\sqrt{\mathrm e}-1\le H\le2.5,\qquad
      \Lambda\le H(10-4H)/45<0.044 .

$$
We may fix the finite zero-one edge patterns on that subsequence. Each weight is at least $H/5-\sqrt{4\Lambda/5}>0.27$ by Cauchy--Schwarz on the sum-zero deviations. The unused weight in the directed-edge bound is at most

$$
                 H+(H^2-9Q)/2\le H-\tfrac25H^2<0.20.

$$
A row omitting the unique $F$-column would by itself waste at least $0.27$. Thus all five rows contain that column.

No two of these five can have the same field on a subsequence. Otherwise the *whole-group* version of (3), with its two unramified own coefficients excluded from the conductor, gives $5(x_i+x_j)\le1+H$ in the limit. But $x_i+x_j\ge2H/5-\sqrt{6\Lambda/5}>(1+H)/5$. For any two distinct fields the ramification rows furthermore have weighted symmetric-difference distance at least $4\min(x_i,x_j)$. Indeed take the nontrivial even sign $\delta=\chi_{K_i}\chi_{K_j}$ in place of $\chi_K$ in §2. If $\delta=\chi_F\chi_M$, it is already minus at all the primes with $F$ split and $M$ inert; choose one fixed such prime outside six. Even if both individual $K_i,K_j$ ramify there, at least one exterior sign occurs for the specified lift and the growing $p_i$ or $p_j$ divides the same nonzero trace, impossible. Otherwise the three signs are independent. The norm-character proof of (3) applies verbatim, with the detector giving $\min(p_i,p_j)\le2\sqrt r$. Only the symmetric difference of the columns can occur in the moving part of $\operatorname{disc}\delta$. This proves the distance assertion for the actual rows without presuming that their product character is an attained quotient.

All five rows agree on the $F$-column. On each of the five internal columns at most six unordered row-pairs have different bits. The sum of all their weighted distances is at most $6H$. The required lower bound is

$$
   4\sum_{i<j}\min(x_i,x_j)
       =8H-2\sum_{i<j}|x_i-x_j|\ \ge\ 8H-2\sqrt{40\Lambda}>6H.

$$
For the Cauchy--Schwarz step sort the weights: the coefficients of the centered weights in the absolute-difference sum are $-4,-2,0,2,4$, whose squared norm is 40. This contradiction finishes the noncomparable six for $F\ne I$.

For seven comparable growing marks at non-Gaussian class-number-one $F$, (10) implies that the number $g$ of $F$-marks is at most two, since $g(2\sqrt{\mathrm e})\le7$ asymptotically. Every non-$F$ row has at least four moving targets by (8), the rows have distinct fields by the whole-product bound $P_i\ll_{c,\epsilon}X^{7(1/4+\epsilon)}$, and their pairwise distances are at least four by the preceding sign comparison. The no-two-way count $4h\le hg+h(h-1)/2$ forces $g=2,h=5$ with equality. Every row contains the two $F$ columns, and its other two targets among the five internal columns must be disjoint from those of every other row, impossible. The Gaussian seven-comparable result is the previously cited common-three-mark theorem. In its noncomparable $m\le5$ case the whole Gaussian product bound gives $G\le (1/2-\sigma)(G+H)+O(1)$, so $G\le\theta H+O(1)$, $\theta<1$; if there is just one Gaussian mark the single-group bound instead has $1/4-\sigma$, giving $\theta<1/3$. With (9) these dispose of $h\le3$ or of the single Gaussian mark with $h\le4$, and bounded $G$ has already been treated. Here $d_2\ll_c\exp(G+H)$ from the original squareclass (1).

Finally the preceding contradictions bound the **marked** primes. Now both $V$ and the designated $p_j$'s range over a finite set, and there is at least one designated prime. We justify the finite-$j$ conclusion also when none of the unmarked primes has the same field as a designated one. Pick one such designated $p_0>37$; it is one of finitely many possibilities. A rational quadratic twist can be chosen globally to make $E$ semistable outside the fixed set of primes dividing $6V$: at potentially good primes outside it the tame geometric inertia is at most a scalar sign by $U_3=1$, and at potentially multiplicative primes one kills the splitting sign on inertia. The required odd valuations of the twist at the finitely many affected primes are imposed by their squarefree product. At all resulting multiplicative primes not in $6Vp_0$, their original pole orders are divisible by $p_0$; the mod-$p_0$ module there is unramified by the Tate description. Hence after twisting, the residual module is unramified outside a fixed finite set. The degrees of all its division fields are bounded in terms of the fixed $p_0$. Local finiteness of extensions of bounded degree and Hermite--Minkowski therefore give finitely many representations. For each such representation there are finitely many choices of alternating pairing on the marking and finitely many corresponding twists of the full-level modular curve $X(p_0)$. Their geometric genus is $1+(p_0^2-1)(p_0-6)/24>1$, and rational points are finite by [G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366](https://doi.org/10.1007/BF01388432), with its 1984 erratum. This last fixed-support argument is the usual finite-level input; it is used only after proving boundedness of the selected original coefficients. Quadratic twisting has preserved $j$. For each of the resulting finitely many non-CM invariants [J.-P. Serre, *Propriétés galoisiennes des points d’ordre fini des courbes elliptiques*, Invent. Math. 15 (1972), 259–331](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf), gives an open adelic image and hence bounds all coefficient primes and all their attained depths. Rational curves with this same non-CM invariant are quadratic twists, which preserve every projective normalizer condition. No effective height bound is claimed for this finiteness step.
