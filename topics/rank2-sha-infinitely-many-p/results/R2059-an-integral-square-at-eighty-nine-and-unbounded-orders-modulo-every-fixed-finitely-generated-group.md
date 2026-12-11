# R2059 — An integral square at eighty-nine and unbounded orders modulo every fixed finitely generated group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-integral-square-at-eighty-nine-and-unbounded-orders-modulo-every-fixed-finitely-generated-group.md)。以下保留全部证明正文。

# An integral square at eighty-nine and unbounded orders modulo every fixed finitely generated group

Use $A:y^2=x^3+225,\ B:y^2=x^3+2025,\ C:y^2=x^3+25,\ K=\mathbf Q(\lambda),\ \lambda=\sqrt{-3}$, the order-$p^h$ arrays $\mathcal L_s$ of [the rational square](../notes/2026-12-11-the-rational-square-at-all-split-auxiliaries-and-unbounded-residue-orders-at-eighty-nine.md) and the three residues
$$
                       Z_s,\quad Z_s^*,\quad Q_s\bmod\mathfrak s
$$
of [the integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) and [the directed norm](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). Throughout this proof
$$
                  p=89,\quad O=\mathcal O_K\otimes\mathbf Z_p,
                  \quad m=p^h,\quad O_h=O/mO.
$$
The input at this specific prime is [the conductor-ninety calculation](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md), which proves $\Sha(A/\mathbf Q)[p^\infty]=0$.

Let $\Gamma\subset\overline{\mathbf Q}^\times$ be **any fixed finitely generated subgroup**, with no restriction on the fields or ramification of its generators. Include all conjugates in its generating set. For a good reduction place above $s$, let $\Gamma_s$ be the intersection of its reduced group with $\mathbf F_s^\times$, allowing arbitrary products of the generators before the intersection. We prove that for every $b>0$ a positive-density set of split rational primes $s$ satisfies
$$
        \boxed{\quad
      v_p\big(\operatorname{ord}_{\mathbf F_s^\times/\Gamma_s} z\big)
                           \ \ge b
       \qquad(z=Z_s,\ Z_s^*,\ Q_s\bmod\mathfrak s).\quad}          \tag{1}
$$
This is simultaneous at both markings and all reduction places. In particular one can divide out the entire group of $S$-units of a fixed number field for any fixed finite $S$. The main point is that $\Gamma$ can already contain all the Kummer radicands in a fixed low-level Frobenius test.

## 1. The all-depth square of the compact coordinate

Take a basis $P_1,P_2$ of the rational Mordell–Weil group modulo torsion. For this proof use a genuine basis, so no index at $89$ is needed. Let $s\ne p$ be any good split prime with $m\mid s-1$ and $p\nmid\#A(\mathbf F_s)$. The order-$m$ quotient $G_s$ is cyclic, with fixed generator $\sigma_s$, $T_s=\sigma_s-1$ and Artin logarithm $\ell_s$ at $\mathfrak s$. Let
$$
           H_s=H_{{\rm int},s}(P_2,\lambda P_1)\quad\bmod m
$$
be the torus coordinate of the everywhere compact Poincaré lift as in [the split point derivative, Section 1](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md). We will prove, with a single unit independent of $s,h$,
$$
      \boxed{\displaystyle
        [T_s^2]\mathcal L_s
              =u_{89}\,\frac{\#A(\mathbf F_s)}s\,H_s^2
                  \pmod m,\qquad u_{89}\in\mathbf Z_{89}^\times .} \tag{2}
$$
A uniform omission of finitely many small auxiliary primes in (2) is harmless; below we keep the fixed smoothing prime out of the conductors.

Here are the integrality and pairing conventions. Use the extension $G_Y$ of $A$ by the nonzero vectors of the Poincaré line with both axes rigidified, in the sign of the split point derivative. Write $\widetilde X_Y$ for the compact lift with fixed prime-to-$89$ denominators. On the fixed span of the $P_i,\lambda P_i$ these denominators suffice. Indeed there is a compact preimage of the full integral point group at every good place by the extension over the abelian scheme. At a bad place $v$ over $2,3,5$, the curve over $K_v$ has additive potentially good reduction, with component group killed by $12$, by [Jaswal, *Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two*, Lemma 9.1(b)](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf). A compact open subgroup of $G_Y(K_v)$ maps onto an open subgroup of $A(K_v)$ by smoothness. Its index there is prime to $89$ by the formal filtration, additive identity component and component group. After multiplying $X$ by these indices we can therefore put a chosen lift in the local compact groups by changing it by local torus elements. Only their valuations are needed. Units lie in the maximal compact subgroup, and the finitely many valuations can be prescribed by one element of $K^\times$ by class number one. Uniqueness up to $\mu_6$ follows, as a compact torus element everywhere is a global unit. This also proves bilinearity, symmetry, CM adjunction and conjugation equivariance up to units by the corresponding isomorphisms of the rigidified biextension. For these comparisons compactness is preserved by the local group homomorphisms in each fixed argument. All ambiguities disappear modulo $m$ and under $\ell_s$.

For $X,Y$ in this span write $H_s(X,Y)$ for the local logarithm of the compact lift. Multiply the reduced lift by $\#A(\mathbf F_s)$, take the torus coordinate, apply $\ell_s$, and divide by $\#A(\mathbf F_s)$ modulo $m$. This commutes with CM adjunction. In particular $H_s(\lambda P_i,P_i)=0$ and $H_s(\lambda P_2,P_1)=-H_s$. The conjugate place in the anticyclotomic extension has the opposite unit logarithm after transporting by conjugation.

## 2. A common determinant at two auxiliary primes

For distinct $s,t$ satisfying the hypotheses of Section 1 at the same $m$, put $G=G_s\times G_t$ and $R=O_h[G]$. The two fields are disjoint over $K$ by total ramification at their own conductors. Let $F$ be their compositum and write $\mathcal L_{s,t}$ for the array on $G$ with both sets of auxiliary Euler factors deleted. Use the embedding at a fixed place over $p$. The prime of $K$ above $p$ splits completely in $F$, by rational principality, so the embedded array is integral over $O$. Indeed (9.1) and Lemma 2.2 of Jaswal give this by exactly the generator sum used in Section 1 of the rational square, with modulus containing $st$. At either axis one has the projection formula of that lemma. For example
$$
       \mathcal L_{s,t}(T_s,0)=E_t(T_s)\mathcal L_s(T_s),
                           \qquad E_t(0)=\#A(\mathbf F_t)/t .     \tag{3}
$$
The identity follows by character evaluation, retaining the two Euler factors, with no requirement on the Frobenius of $t$ in the first field. Both axis multipliers have unit constant.

We use the following version of the determinant argument of Jaswal, Lemmas 3.3–3.4 and Proposition 3.5(i), including the CM specialization in Section 9.3 there. We give the changes for two cyclic groups of arbitrary depth; the finite-group assertions in that paper are stated with smaller groups. Let $S$ contain the archimedean place, the primes over $2,3,5,p,s,t$ and the smoothing place $(\beta)$ of Lemma 9.1(e) there. Use
$$
    V=A[m],\qquad U=V\otimes_{O_h}R,\qquad
            g(x\otimes r)=gx\otimes[g|_F]^{-1}r.
$$
There are finitely many primes $W$ outside $S$, split in $F K(A[m])$, such that $X_R=H^1(\mathcal O_{K,S\cup W},U)$ is free of rank $1+|W|$, commuting with coefficient reduction. The rows of a square matrix $M$ on this module are
* the singular projections at $W$, each in a chosen free rank-one coordinate;
* the study row at $p$, namely the conjugate-linear dual exponential multiplied by $p$, followed by conjugation of the $O$ coefficients to make it $O$-linear, on each copy indexed by $G$.

For a common $\gamma\in R$,
$$
                      \mathcal L_{s,t}^{\,\natural}
                                   =\gamma\det M\quad\text{in } R .\tag{4}
$$
The superscript allows coefficient conjugation, group inversion and a group translate. Scalar units may be included in $\gamma$. We do not assume a generator theorem for the two-letter zeta element.

Here is justification at this precision.
1. In Jaswal's proof replace the compositum defining $\mathcal K_T$ by the one with $F$ in place of the two degree-$p$ fields, retaining $K_\infty$ and the same ray fields outside $S$. The set $S$ and the modulus $\mathfrak f_A st$ for the smoothed elliptic units stay fixed. All new finite extensions are abelian $p$-extensions. The family of Kato classes is defined by the same projection from the $p^\infty\mathfrak f_A st$ tower with additional exterior ray conductors. Both enlarged local factors still have conductor exponent one. The norm relations when adding outside ray primes and the unit smoothing argument of Section 3.2 there are unchanged.
2. For the determinant theorem used in the proof of Lemma 3.3(ii) the union still contains $F K_\infty$ and every required exterior prime ray field. The vanishing conditions (L1) hold at the auxiliary places by nonanomaly, at the study prime by inert good reduction, and at the bad and smoothing places by Lemma 9.1. They persist over $p$-extensions by the invariant-vector argument. The inertia scalar of (L2) at a bad place fixes every field in the enlarged family. In particular Hypotheses 3.12–3.14 in that proof hold for the same reasons: the residual lattice is a line, the free rank-one test takes the identity element, and the cohomology of the abelian group over $K$ on the module and its Tate dual is killed by the central inertia scalar minus one, a unit. The field $F K(A[m])$ contains the $m$-th roots of the units since it contains $\mu_m$ and $p\nmid6$. The auxiliary-prime condition is complete splitting there. Hypothesis 3.16 uses only the good Frobenius absolute values. Thus the application of Kataoka–Sano, Theorem 3.20, and Kataoka, Propositions 3.3–3.4, in the cited proof still gives the image of a determinant element over $R$. None of these checks uses exponent $p$ for $G$ or for the coefficients.
3. With the resulting large set $W$ from that proof, $H^2(\mathcal O_{K,S\cup W},U)$ is the direct sum of the free local degree-two modules at $W$ by Poitou–Tate. The same holds residually, with no degree-zero invariants. The minimal free representative has ranks $1+|W|,|W|$ by the residual Euler characteristic, and its differential is zero since the cokernel is free of the full target rank. This gives the asserted freeness and base change, including to dual numbers. The unrelaxed complex is represented by the singular rows. Expansion in signed maximal minors and applying the last row gives the determinant multiple as in (3.1) there.
4. At $p$ all local copies are the original one. The point logarithm lattice is $pO$ since the order on the special fiber is $(p+1)^2$, and the trace dual gives the integral study row whose kernel is the Kummer condition, also modulo $m$. Kato's character calculation in Proposition 3.5(i) of Jaswal applies to every character of $G$ before reduction: the correction at $p$ is $1+1/p$, all primes in the conductor of $A$ have trivial Euler factors, and the omitted factors above $st$ are those of $\mathcal L_{s,t}$ even for imprimitive characters. The common period multiplier and $p+1$ are units. Fourier inversion in characteristic zero, followed by reduction, gives (4). The same coefficient involution and group convention act on both variables. Any group translate from the embedding is common in (4). This proves the asserted determinant formula.

## 3. Evaluating both matrix derivatives in the same spaces

Let $M_0$ be the augmentation of $M$. Its kernel is
$$
              \mathcal S=\operatorname{Sel}_m(A/K)
                                   =O_h P_1\oplus O_h P_2 .
$$
Indeed the local groups at the non-study finite places of $S$ vanish by (L1). Elsewhere outside $p$ the kernel imposes unramified conditions, and at $p$ the last row imposes the Kummer condition. The displayed basis follows from the known zero primary over $\mathbf Q$, restriction and the two sign projectors, since $\lambda$ carries the positive space isomorphically onto the negative one at $89$. These arguments work for every $h$.

Use the singular-first local Weil cups to pair the target of $M_0$ with $\mathcal S$. In the last coordinate use the identification by the study row, and at every coordinate pair a representative of the quotient with the local Kummer value. Take invariants in $\mathbf Z/m$. This induces a perfect pairing
$$
            \operatorname{coker} M_0\times\mathcal S
                                      \longrightarrow\mathbf Z/m.  \tag{5}
$$
The image pairs trivially by global reciprocity. The dual map from $\mathcal S$ to the dual of the target is injective by local duality and largeness of $W$. In detail a class annihilating the target has zero restriction to $W$, since it is unramified there. Its image in the dual coefficient $U^\vee(1)$ under the inclusion of the dual of the augmentation is zero by the large-set property in the proof of Lemma 3.3(ii). The resulting map on $H^1$ is injective because the quotient has a filtration by copies of the residual dual line without global invariants. The Weil pairing identifies $V$ with its Tate dual with conjugate CM action. Finally $M_0$ is square over the finite ring and its kernel and cokernel have the same cardinality, proving (5). The two CM actions are adjoint by conjugation.

By Smith form $M_0$ is equivalent to an identity block and a zero block of size two, since the kernel is free of rank two. Split off that identity block over $R$, so that up to a common unit the determinant is the determinant of a two-by-two matrix with zero augmentation. Its first coefficients $B_s,B_t$ represent intrinsic maps
$$
                 \mathcal S\ \longrightarrow\ \operatorname{coker} M_0 .
$$
For $B_s$ lift a vector of $\ker M_0$ with $T_s=\varepsilon,\ T_t=0,\ \varepsilon^2=0$; the coefficient of $\varepsilon$ of its image under $M$ modulo $\operatorname{im} M_0$ gives this map. The formula for $B_t$ uses the opposite choice. In particular the same pairing (5) and same bases work in the two cases.

We claim that for $X,Y\in\mathcal S$ represented by points in the given span,
$$
       \langle B_s X,Y\rangle
             =\pm\big(H_s(X,Y)-H_s(\bar X,\bar Y)\big),            \tag{6}
$$
where bars mean Galois conjugation and the sign convention is common to $s,t$. To see this take a lift of $X$ in the relaxed module over the dual numbers, possible by Section 2. Its coefficients have action $1-\varepsilon\ell(g)$ for $\ell$ the $s$-character. Use $W_Y=G_Y[m]$ and the exact sequence
$$
  0\longrightarrow\mu_m\longrightarrow (W_Y)_\varepsilon
                       \longrightarrow V_\varepsilon\times_V W_Y
                       \longrightarrow0 .
$$
As in Section 1 of the split point derivative, pair the lift with the Kummer class of the compact point $\widetilde X_Y$. The fiber product class is unique since $H^0(K,V)=0$. Sum the local invariants of its boundary. The primes of $W$ and the study prime split in $F$. At these places the boundary is the negative Weil cup of the first coefficient of the lift with the Kummer class of $Y$, by (4)–(5) of that calculation. Their sum is therefore minus the left side of (6). At the two primes over $s$, the elliptic cohomology in degrees zero and one vanishes also on the dual numbers. The boundary is the negative character-first cup on the torus coordinate. These two terms give the indicated difference up to the common sign, since the local unit characters are conjugate opposites. At good places outside these sets the lift is unramified, the compact class is unramified and the boundary is zero by the unramified argument there. At the bad places the elliptic terms vanish by (L1). The torus reading of a compact lift is a unit class since $A(K_v)$ is $m$-divisible and compact lifts of a local division exist by the same index argument as in Section 1. The character is unramified, so the cup has zero invariant. This justifies (6) without a variable-prime exclusion at the bad places.

For $X=\sum_i(a_i+\lambda b_i)P_i$ and $Y$ varying through $P_1,P_2,\lambda P_1,\lambda P_2$, the four entries on the right of (6), up to the common sign, are
$$
                       2H_s\,(-b_2,b_1,a_2,-a_1).
$$
Thus over $O_h$ the two derivatives are $H_s B_*,H_t B_*$ for the **same** invertible map $B_*$. Indeed the map given by the four coordinates with $H_s$ removed is invertible over $\mathbf Z/m$, and conjugate adjunction in (5) makes it $O_h$-linear as a map to the cokernel. This also follows directly by moving $\lambda$ to the other argument in the displayed formula.

All coefficients through degree two in $R$ are intrinsic under multiplication because the two group orders are divisible by $m$ and $p$ is odd. The determinant in (4) has zero constant and linear coefficients. Its two pure quadratic coefficients, in the order $s,t$, are a common unit times $H_s^2,H_t^2$. This is the determinant of the linear part of the two-by-two block. The scalar $\gamma$ in (4) just multiplies by its augmentation, which may at this point be arbitrary. Inversion preserves the quadratic part, translates have no effect, and coefficient conjugation changes only the common scalar. By (3) the arrays $\mathcal L_s,\mathcal L_t$ have vanishing constant and linear coefficients. Their quadratic readings therefore satisfy
$$
 \begin{split}
   \frac{\#A(\mathbf F_t)}t\,[T_s^2]\mathcal L_s &= u H_s^2,\\
   \frac{\#A(\mathbf F_s)}s\,[T_t^2]\mathcal L_t &= u H_t^2
 \end{split}                                                       \tag{7}
$$
for one $u\in O_h$. The two single-prime second coefficients are in $\mathbf Z/m$. Indeed conjugation of the coefficients at $p$ acts through conjugation over $\mathbf Q$ followed by a ring class element since the prime over $p$ splits over $K$. The action on the arrays is thus group inversion followed by translation by Lemma 2.2 of Jaswal and its generator-sum proof. Both leave these second coefficients unchanged. This also removes any dependence on the chosen embedding above $p$.

For every $h$ choose $t$ from (4) of the rational square at that depth. Then $[T_t^2]\mathcal L_t$ is a unit by Jaswal's Theorem 1.6 and the established zero $89$-primary. Hence $u,H_t$ in (7) must be units. Eliminating $u$ yields (2) for this $h$, with
$$
                   u_{89,h}=\frac{t[T_t^2]\mathcal L_t}
                                      {\#A(\mathbf F_t)\,H_t^2}.
$$
Comparison between two distinct such $t$'s gives the same unit, and each $s$ can use a different $t$ from itself. Finally projection from a higher cyclic quotient to a lower one preserves these second coefficients modulo the lower precision by the binomial relation. The compact reading is also compatible. Choosing a common test at the higher depth proves compatibility of the units and hence (2).

## 4. A deep commutator invisible on the whole multiplicative group

Fix a finite Galois field $L/\mathbf Q$ containing $K$, the cubic field, and all generators of $\Gamma$ and their conjugates. Choose a fixed integer $d$ prime to $89$ for which the lift
$$
           D=\widetilde{[d]P_2}_{\,\lambda P_1}
                          \quad\text{in }G_{\lambda P_1}(K)
$$
is actual and compact, as in Section 1. Write $X=[d]P_2,\ Y=\lambda P_1$. Put $L_m=L(A[m])$. We do not assume full mod-$p$ Kummer image over $L$. Instead for $a=v_p([L:K])$ the two Kummer coordinates on $G_{L_m}$ contain $p^a V^2$.

Indeed over $K(A[m])$ the full image is $V^2$. To check this, the residual CM image is $(\mathcal O_K/p)^\times$ and the signed points $X,Y$ form a basis on $A(K)/p$ over $\mathcal O_K/p$. Restriction to $K(A[p])$ preserves independence by the scalar $-1$. The joint image is a module over the residue field since the units span it, hence full. The abelian extension $K(A[m])/K$ cannot absorb a nonzero quotient of that residual image on which $-1$ acts negatively. Reduction modulo $p$ and Nakayama now give the asserted image over $K(A[m])$. The index after restriction to $L_m$ divides $[L:K]$ by Galois correspondence. This proves the bound uniformly in $m$.

Use the Heisenberg coordinates from Section 3 of the directed norm. In the group over $L_m$ the law on the Kummer coordinates of $X,Y,D$ is
$$
          (x,y,z)(x',y',z')=(x+x',y+y',z+z'+e_m(x',y)).
$$
For $h>2a$, take lifts in $G_{L_m}$ of $(p^a v,0)$ and $(0,p^a w)$ for $v,w\in V$ with primitive Weil pairing. Their commutator $g$ has zero first two coordinates and torus coordinate of order $p^{h-2a}$. Consequently it fixes the entire $W_Y$. Also it fixes every $m$-th root of every member of $\Gamma$, since all these Kummer extensions over $L_m$ are abelian. This does not require the constants' Kummer fields to be disjoint from the first elliptic divisions.

Take a finite Galois extension containing all the data just used, including the division of $D$ and the $m$-th roots of the finite generating set. There is an element $\tau$ over $K$ of order prime to $p$ acting by $-1$ on $A[m]$ and trivially on $K(\sqrt[3]{3})$. Indeed CM reciprocity at $p$ gives these prescriptions, and raising a lift to a sufficiently large $p$-power preserves them. Its action on $\mu_m$ is trivial. The Kummer class of $D$ on the group generated by $\tau$ is a coboundary by averaging. Prescribe Frobenius
$$
                                \phi=g\tau .
$$
Its action on $W_Y$ is that of $\tau$. Its Kummer reading on $D$ in $W_Y/(\phi-1)W_Y$ is the central value of $g$, since $g$ acts trivially on the module. The natural map $\mu_m\to W_Y/(\phi-1)W_Y$ is an isomorphism, because $\phi-1=-2$ on $V$. This gives at the resulting primes
$$
        \alpha_A\equiv-1\bmod m,\qquad
        s\equiv1\bmod m,\qquad \delta=1,\qquad v_p(H_s)=2a .      \tag{8}
$$
Indeed reduction identifies the unramified Kummer reading with the finite-field torus projection of the compact point, and $d$ is a unit. Explicitly multiply by $\#A(\mathbf F_s)$ to move to the torus, where the finite-field $m$-power quotient is read by $\ell_s$ up to a unit, and invert this multiplier. Chebotarev for the specified element over $K$ gives a positive-density set of underlying split rational primes with a chosen prolongation. We omit the finite supports of the generators.

We verify the assertion for **all variable products** entering $\Gamma_s$. If $z\in\Gamma$ has reduction in $\mathbf F_s^\times$, choose a root $r^m=z$ in the field of the prescribed Frobenius, using products of the chosen roots. On this stable field of constants and roots, $\phi$ acts just as $\tau$. Thus $r$ reduces into $\mathbf F_{s^j}$ for $j$ the order of $\tau$, prime to $p$. Since $m\mid s-1$, the units $\mu_m$ are rational over the base residue field. The quotient ${\rm Fr}_s(\bar r)/\bar r$ is in $\mu_m$ and has $j$-th power one, hence it is one. Here $\bar r$ denotes reduction. Consequently
$$
                         \Gamma_s\subset(\mathbf F_s^\times)^m.   \tag{9}
$$
This argument permits $z$ itself to depend arbitrarily on $s$. No reduction-coincidence primes need to be removed separately for these products. Taking all conjugates of the original group gives the same inclusion at every reduction place.

## 5. Order in the quotient

Let $e$ be as in (2) of the rational square, so $v_p(12d_0^2\kappa)=2e$. Choose
$$
                         h>2e+4a,\qquad h-e-2a\ge b .
$$
Equations (1) of that result, (2) above and (8) give
$$
                   v_p(\ell_s(Z_s))=e+2a ,
$$
since both elliptic group orders and $s$ are units at $p$. The star exponent is $-4\bmod p$; the directed power relation is $Q_s^2\equiv Z_s^{12}$. The three residues thus have the same order $p^{h-e-2a}$ in $\mathbf F_s^\times/(\mathbf F_s^\times)^m$. At the other marking the compact logarithm has the same valuation by conjugation and reversal of the generator. Equations (8) and (9) now prove (1).

The argument also works for a subgroup contained in the prime-to-$89$ division closure of the fixed finitely generated group, since raising to an exponent prime to $89$ preserves the $89$-part of the order. Arbitrary divisible hulls are different: all roots of unity alone reduce onto every finite multiplicative group. Finally (1) does not exclude orders supported on a fixed finite set of primes including $89$. That problem requires control of the prime support itself.
