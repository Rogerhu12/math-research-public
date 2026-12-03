# R1090 — One composite division-fiber class and two explicit integers detect the original primary groups

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04。

For one fixed rational inert auxiliary prime $\ell$, the construction below defines a single class $K_\ell$ at an integer modulus $m\mid\ell+1$ before choosing a study prime. Its actual primary projections are the original weight-one elliptic-unit derivatives. Every nonzero primary component gives an exponent bound for the entire usual $\Sha(E/\mathbf Q)[p^\infty]$, including at split study primes. The class is represented first by two explicit global units and then by two explicit algebraic integers $R_{\ell,1},R_{\ell,2}$ in the smaller field $\mathbf Q(i)(E[m])$. Their orders modulo $m$-th powers give exactly $\operatorname{ord}K_\ell$. The comparison uses complete division fibers and introduces no foreign Euler factor. The orders' unbounded prime support remains unproved.

The one-prime inert comparison is [R1089](R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md). The split-prime forward comparison and the norm-one and algebraic-integer formulas are proved below; no split-prime converse is assumed.

Use $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $E:y^2=x^3-137^2x$, its fixed complex period $\Omega$, uniformization $\xi$, conductor $\mathfrak f$ and Hecke character $\psi$. Fix $\mathfrak a=(7)$ and the full-conductor translated elliptic function $F=\Lambda_{E,\mathfrak a,S}\in I(E)^\times$ of Rubin [CM lectures, §§7.2–7.3, 8.1](https://swc-math.github.io/aws/1999/99RubinCM.pdf), with the original primitive $\mathfrak f$-point $S$. This fixed smoothing is valid at every sufficiently large study prime: $N\mathfrak a-\psi(\mathfrak a)=49-(-7)=56$. The alternative choice of any fixed permissible smoothing having nonzero weight-one multiplier gives the same construction with finitely many additional exceptions.

Take a good rational prime $\ell\equiv3\bmod4$ outside the fixed conductor and smoothing. Fix a finite exceptional set $S_0$ containing $2,3,7$, the conductor primes, the fixed model denominators, and all exclusions in the one-prime finite-layer comparison. Let $m$ be the largest divisor of $\ell+1$ with all prime divisors outside $S_0$. On the progression $\ell\equiv1$ at the fixed excluded odd primes it is the full odd part of $\ell+1$. Assume $m>1$. Use $R_d=\mathcal O/d$ and put $e_d=\xi(\Omega/d)$ for rational $d\mid m$, a compatible generator under ordinary integer multiplication. The coefficient module is
$$
 T[d]=R_d(1)\otimes_{R_d}\operatorname{Hom}_{R_d}(E[d],R_d),
 \qquad R_d(1)=\mu_d\otimes_{\mathbf Z/d} R_d.
$$
Write $e_d^\vee(e_d)=1$. In this frame $T[d]$ has character $\chi_{\rm cyc}\psi^{-1}$ modulo $d$, the conjugate elliptic coefficient. Quotienting $T[m]$ to $T[d]$ uses $\zeta\mapsto\zeta^{m/d}$ on roots of unity and sends the coordinate basis $e_m^\vee$ to $e_d^\vee$. This follows from the identification $E[m]\otimes R_d\simeq E[d]$ given by $[m/d]$. The underlying elliptic module identification can also be made using the Weil pairing and the unramified trace pairing since $m$ is odd.

### All divisions of one point

Set $\lambda=(\ell)$, $Q=\xi(\Omega/\psi(\lambda))$, and $L_\ell=I(E[\ell])$. For a positive rational $d$ prime to the fixed conductor write $\beta_d=\psi((d))$, $\epsilon_d=\beta_d/d\in\mathcal O^\times$. On $E[\ell]$ let $Q_d^0=[\beta_d^{-1}\bmod\ell]Q$. The entire division fiber over $Q$ is
$$
 \{P_{d,a}=Q_d^0+[a]e_d:\ a\in R_d\}=[\beta_d]^{-1}Q .
$$
Each value $F(P_{d,a})$ is a global algebraic unit by Rubin's Proposition 7.8(iii): its $\ell$-component is nonzero and $\ell$ is prime to $\mathfrak f$. For $g\in G_{L_\ell}$, $gP_{d,a}=P_{d,\psi_d(g)a}$.

One may choose $h=(m^2)!$ before selecting or factoring out any study prime: it is a multiple of the exponent of $R_m^\times$ and $h-1$ exceeds each maximal-ideal nilpotency index of a local factor of $R_m$. For $d\mid m$ define
$$ w_d(a)=\epsilon_d^{-1}a^{h-1}\ \in R_d . $$
The power equals $a^{-1}$ at every local factor where $a$ is a unit and equals zero where $a$ is not a unit, before multiplying by $\epsilon_d^{-1}$. Thus this definition gives the same result for every permissible $h$. It satisfies $w_d(ga)=g^{-1}w_d(a)$ for $g\in R_d^\times$. In particular the vector $w_d(a)e_d^\vee$ is invariant over $L_\ell(P_{d,a})$, including for imprimitive $a$.

Define one class over $L_\ell$ by the orbit sum
$$
 C_m=\sum_{[a]\in G_{L_\ell}\backslash R_m}
  \operatorname{cor}_{L_\ell(P_{m,a})/L_\ell}
  \left(\delta_m F(P_{m,a})\otimes w_m(a)e_m^\vee\right)
      \in H^1(L_\ell,T[m]),                                          \tag{1}
$$
where $\delta_m$ is multiplicative Kummer. The action on the index is the CM action above. Covariance of $P_{m,a}$ and $w_m(a)e_m^\vee$ makes the result independent of orbit representatives. Each transfer starts at the actual field of the point. No averaging by its stabilizer is performed.

If $d=p^n\parallel m$, set $r=m/d$. The map $P\mapsto[\beta_r]P$ takes the $m$-fiber onto the $d$-fiber and sends $a$ to $a'=\epsilon_r a\bmod d$. Consequently $w_m(a)\bmod d=w_d(a')$. Multiplicativity of $\beta$ is needed here. On every full fiber,
$$
                      \prod_{[\beta_r]P=P'} F(P)=F(P').               \tag{2}
$$
Indeed Theorem 7.6 of Rubin gives the analogous identity for $\Theta_{E,\mathfrak a}$ with the generator $\beta_r$ of $(r)$. In the definition $F(P)=\prod_\sigma\Theta_{E,\mathfrak a}(P+S^\sigma)$, multiplication by $\beta_r$ permutes the conjugates of $S$ by CM reciprocity, proving (2). At any point $P'$ of the smaller fiber take the product over the orbits of its lifts under $G_{L_\ell(P')}$. This product is the product of their field norms. Kummer corestriction is field norm, and the reduced weight vector is invariant over $L_\ell(P')$. Transitivity and the projection formula now give
$$
                              C_m\bmod d=C_d.                          \tag{3}
$$
In particular the equalities take place over $L_\ell$ before any restriction to its division extension. The complete fibers remove the missing lower-order terms which would give foreign Euler factors $1-\mathrm{Fr}_{\mathfrak r}^{-1}$ in a norm using only primitive torsion points (Rubin, Corollary 7.7).

For inert $p$, the ring $R_{p^n}$ is local, so only primitive $a$ survive in $C_d$. They form one orbit by Rubin, Corollary 5.20(ii), applied to $d\ell$. Take as representative Rubin's original point $P'=\xi(\Omega/\psi((d)\lambda))$. Its $d$-coordinate is $a'=\epsilon_d^{-1}\psi(\lambda)^{-1}=\epsilon_d^{-1}\bmod d$ since $\psi(\lambda)=-\ell\equiv1\bmod m$. Its weight is one. Its field over $L_\ell$ is $L_\ell(E[d])$. Thus
$$
 C_d=\operatorname{cor}_{L_\ell(E[d])/L_\ell}
            \bigl(\delta_d F(P')\otimes e_d^\vee\bigr).
$$
This is precisely the original weight-one twisted Euler class on that ray in the given compatible frame. In the definition by twisting over the infinite tower this finite formula follows by evaluating at level $d$ and applying norm compatibility from every deeper division layer (Rubin, Proposition 8.2(iii)). Inserting the original normalized tame idempotent before this transfer gives the same class: after tensoring by the inverse character, the transfer is constant on the tame summands in the idempotent average. Neither this formula nor (3) divides by a degree divisible by $p$.

An additional distinction is necessary at split $p=\mathfrak p\bar{\mathfrak p}$. Each component $R_{p^n}\to\mathcal O/\mathfrak p^n$ imposes only $\mathfrak p$-primitivity. The fiber over the corresponding $\mathfrak p^n$-ray point contains the points of every possible $\bar{\mathfrak p}$-order. Apply (2) once more with $b=\psi(\bar{\mathfrak p}^{\,n})$ and use $e'=b e_d$ on $E[\mathfrak p^n]$. Then $P\mapsto[b]P$ preserves the $\mathfrak p$-coordinate of $a$ in this frame. For $P'=\xi(\Omega/\psi(\mathfrak p^n\lambda))$ that coordinate is $d/(b\psi(\mathfrak p^n)\psi(\lambda))=\epsilon_d^{-1}\bmod\mathfrak p^n$, so its coefficient is exactly one. In fact $\psi(\bar{\mathfrak p})=\overline{\psi(\mathfrak p)}$ since $E$ is rational, giving $\beta_d=d$ at split $p$ and $e'=\xi(\Omega/\psi(\mathfrak p^n))$. The primitive orbit is transitive by Corollary 5.20(ii). Its transfer is therefore the original one-sided $\mathfrak p^n$ elliptic-unit twist in this frame; that tower contains the character used for this twist of $\mathcal O_\mathfrak p(1)$. The conjugate component has the same description. Switching to other Tate bases multiplies the two component formulas by the specified change-of-basis units.

### The cyclic derivative and two global units

Let $H_m\subset L_\ell$ be the unique cyclic degree-$m$ extension of $I$ there. It is the degree-$m$ part of the ring class field of conductor $\ell$: the omitted rational units group has order dividing $\ell-1$, prime to $m$. Set $Z_m=\operatorname{cor}_{L_\ell/H_m}C_m$. Choose a generator $\sigma$ of $\operatorname{Gal}(H_m/I)$ and set $D_m=\sum_{j=0}^{m-1}j\sigma^j$. Then there is a unique
$$
             K_\ell\in H^1(I,T[m]),\qquad
             \operatorname{res}_{H_m}K_\ell=D_m Z_m.                 \tag{4}
$$
For verification at $d=p^n\parallel m$, split $\operatorname{Gal}(H_m/I)=G_d\times G_r$, and write $\sigma_d$ for the projection of $\sigma$. Writing $j$ by its residues modulo $d$ and $r$ gives an identity of group rings
$$
                  D_m\bmod d =D_d(\sigma_d)\sum_{g\in G_r}g.
$$
Thus the right side of (4) is invariant modulo $d$: the norm in the other cyclic factor is already taken, and the $d$-factor one-prime norm relation has $(1-\mathrm{Fr}^{-1}_\lambda)$ evaluating to zero modulo $d$ since $\lambda$ splits in the coefficient division field. Equivalently it is the restriction of the genuine one-prime derivative by the construction of that derivative and (3). This applies on each split component with the one-sided comparison. It proves invariance modulo $m$. Inflation–restriction then gives existence and uniqueness because $H^0(H_m,T[m])=0$, using the independent CM action on $E[m]$ and $E[\ell]$ from Corollary 5.20(ii). In particular each inert component of (4) is the earlier $\kappa^{(1)}_{\lambda,n}$ and each split component is its one-sided counterpart, with the projected generator and the indicated frames. The source in (1) and the operation in (4) are each defined once at the full $m$.

Changing the cyclic generator from $\sigma$ to $\sigma^u$ with $(u,m)=1$ replaces $D_m\bmod m$ by $u^{-1}D_m$, as follows on reindexing the sum. Hence the integer $\operatorname{ord}K_\ell$ is independent of the generator. For an explicit algebraic form put $M=I(E[m\ell])$. In its abelian Galois group use the product of the two CM torsion factors. For automorphisms of $L_\ell$ choose their lifts acting trivially on $E[m]$. Put $\Delta=\operatorname{Gal}(L_\ell/H_m)$ and choose a lift $\widetilde\sigma$ to $\operatorname{Gal}(L_\ell/I)$. In the basis $1,i$ of $R_m$, let $b_1(a),b_2(a)$ be the unique integer lifts of the two coordinates of $w_m(a)$ in $[-(m-1)/2,(m-1)/2]$. The two global units
$$
 U_{\ell,t}=\prod_{j=0}^{m-1}\prod_{\delta\in\Delta}\prod_{a\in R_m}
     \left[F(P_{m,a})^{\widetilde\sigma^{j}\delta}\right]^{j b_t(a)}
                 \in\mathcal O_M^\times,\qquad t=1,2,               \tag{5}
$$
represent the two coordinates of $\operatorname{res}_M K_\ell$ in
$(M^\times/M^{\times m})^2$. This follows by the restriction–corestriction formula: the cosets of the stable field of a point give each conjugate point exactly once. Each conjugate acts on the tensor weight too, yielding precisely $w_m(a)$ for that point. The coefficient is trivial over $M$ and $M$ contains $\mu_m$. Restriction $H^1(I,T[m])\to H^1(M,T[m])$ is injective. Indeed $\operatorname{Gal}(M/I)$ is abelian and contains the element acting as $-1$ on $E[m]$ and trivially on $E[\ell]$; it also acts as $-1$ on $T[m]$, so $H^1(\operatorname{Gal}(M/I),T[m])=0$ as $m$ is odd. Thus
$$
 \operatorname{ord}K_\ell=
 \operatorname{lcm}_{t=1,2}
 \operatorname{ord}\bigl(U_{\ell,t}\bmod\mathcal O_M^{\times m}\bigr). \tag{6}
$$
If an algebraic unit is an $m$-th power in $M^\times$, its root is also an algebraic unit. Hence the unit-power criterion in (6) is exact.

### What the integer order controls

For inert good $p^n\parallel m$, an element of order $p^b>1$ in (6) gives $p^{n-b}\Sha(E/\mathbf Q)[p^\infty]=0$ by the arithmetic one-prime argument. For sufficiently large split good $p$ the same forward proof works for either nonzero component. In fact restriction to $I$ identifies rational usual Selmer with the invariants under conjugation, and conjugation exchanges the two split idempotents, so projecting these invariants to either coefficient gives an isomorphism. At each of the two $p$-places we have $I_v=\mathbf Q_p$. Full rational $2$-torsion makes $4\mid\#E(\mathbf F_p)$, and the Hasse bound leaves $p$ as the only possible multiple of $p$ in the interval for all sufficiently large $p$. Thus reduction has prime-to-$p$ order. The formal logarithm identifies the remaining formal subgroup with $p\mathbf Z_p$ for $p\ge3$. The local point completion is therefore torsion-free of rank one, and the endomorphism action after logarithm is its action on the tangent line. At conjugate places the two embeddings of $\mathcal O$ into $\mathbf Z_p$ are exchanged. It follows already integrally that one split idempotent has a free Kummer line at one $p$-place and zero at the other. At $(\ell)$ there is one further finite line. The same three-direction and finite–singular argument proves the exponent bound, taking the component with the larger order.

Consequently, unbounded prime support of the orders in (6) would imply the requested infinitude for this fixed curve. If all successful study primes belong to a finite set $S$, enlarge $S$ by the excluded primes and take rational $\ell\equiv3\bmod4$, $\ell\equiv1\bmod p$ for each odd $p\in S$. Then both explicit units in (5) are genuine $m$-th powers on this entire progression. No contradiction to these perfect-power conditions is proved here. For instance each $F(P_{m,a})$ has uniformly bounded absolute logarithmic height since $F$ is fixed and the points are torsion. With the least absolute integral lifts for $b_t(a)$, the elementary triangle bound only gives $h(U_{\ell,t})\ll_E [L_\ell:H_m]m^5\ll_E\ell^2m^4$, far too large to force a putative $m$-th root to be torsion. Formula (6) specifies the actual two units whose power divisibility a horizontal argument must control.

## The composite derivative as an order in a norm-one unit group

Continue with (1)–(6) above. Write $K=I(E[m])$, $F_0=K H_m$, and $G=\operatorname{Gal}(F_0/K)=\langle\sigma\rangle$. Here $\sigma$ fixes $K$, and $K$ contains all $m$-th roots of unity by the Weil pairing. Let $N:F_0^\times\to K^\times$ be norm and set $V=\ker(N:\mathcal O_{F_0}^{\times}\to\mathcal O_K^\times)$. For the two integer coordinate lifts in that construction define
$$
 A_t=\prod_{\delta\in\Delta}\prod_{a\in R_m}
       F(P_{m,a})^{\delta b_t(a)}\in\mathcal O_{F_0}^\times,
 \qquad U_t=D_m A_t,\qquad t=1,2.
$$
Thus the two units $U_t$ already belong to $F_0$. Restriction from $I$ to $F_0$ is still injective on the composite coefficient: $\operatorname{Gal}(F_0/I)$ is abelian and contains the scalar $-1$ at $m$ acting trivially on $H_m$, so its positive cohomology on $T[m]$ vanishes. Hence the unit-power criterion holds with $F_0$ instead of $I(E[m\ell])$.

There is an exact identity $N A_t=1$ in $K^\times$. For each $a$ the conjugates of $Q_m^0$ over $K$ are precisely the nonzero $\ell$-division points (the prime $\ell$ is inert). Reinsert their missing zero point, use the complete multiplication distribution of the fixed full-conductor function, and divide it out. The resulting norm of the individual translated unit is
$$
 \prod_{R\in E[\ell]\setminus\{0\}}F(ae_m+R)
  =F([\psi((\ell))]ae_m)/F(ae_m)=1.
$$
This uses $\psi((\ell))=-\ell\equiv1\bmod m$ and $F$ has no zeros or poles at these $m$-division points, including $0$. Multiplying proves the claim.

For the next two assertions take all primes dividing $m$ outside the fixed exceptional set of the one-prime comparison, as one may ensure for the full odd part on the indicated horizontal progressions. Put
$$
                 W_t^0=\prod_{a\in R_m}F(ae_m)^{b_t(a)}\in K^\times .
$$
Each $W_t^0$ is an $m$-th power in $K^\times$. To see this, apply the full division-fiber transfer construction without the auxiliary $\ell$ and with base point zero. Here $P_{m,a}=ae_m$ and $w_m(0)=0$; the factor at zero is omitted. The nonzero-weight components at primary precision are again the primitive original elliptic units, using $\xi(\Omega/\psi((d)))$ at inert $p^n=d$, or the primitive $\pi^n$-point after the complementary split distribution. For the distribution proof when zero occurs in a fiber, assigning its usual value $F(0)$ causes no issue: the weight of the fiber projecting to zero modulo its selected primary factor is zero. Formula (3) and the restriction calculation identify the two classes of $W_t^0$ modulo $m$ with the restriction of the undifferentiated weight-one Euler class.

This undifferentiated class vanishes at every selected primary precision. In each inert or split CM component, the two independent global point directions over $\mathbf Q$ provide a free rank-two submodule of the *dual* integral point Selmer group over $I$. Their localization at the place or places above $p$ has rank at most one by the local calculation. A primitive linear combination lies in the kernel. It can be chosen primitive globally and with nonzero reduction by taking a basis of the full free Mordell–Weil group, using restriction and projection or the integral $[i]$-decomposition. More explicitly over $I$ take the full compact finite Selmer lattice, which is saturated in the ambient compact cohomology since the finite local conditions are saturated (at good places away from $p$ unramifiedness is saturated since inertia acts trivially). Its rank is at least two; its local rank-one restriction admits a primitive kernel vector, which is also globally primitive. At $p$ this compact dual class is zero locally, and it has primitive reductions at every level. If the undifferentiated Euler class is nonzero at the chosen finite precision, detect its primitive residual lift and the strict dual class simultaneously by one admissible auxiliary prime. The one-prime derivative then has singular coordinate there of the original positive order. It pairs nontrivially with the unit Frobenius value of the strict dual class; all other local terms vanish. This contradicts global reciprocity. The argument uses no finiteness of usual $\Sha$. Alternatively in the inert case this vanishing follows from the signed maximal-minor identity and the rank-two weight-one kernel.

Now $\ell$ splits completely in $K/I$, with residue fields $\mathbf F_{\ell^2}$. At every $w\mid\ell$ of $F_0$ the $\ell$-division points reduce to zero by good supersingular reduction. Reduction of $F(P_{m,a})$ can be taken in the integral model outside the fixed bad set: the translates by the tame $\mathfrak f$-points remain disjoint from zeros and poles after reduction at $\ell$, since their orders and the smoothing modulus are prime to $\ell$. Hence
$$
                   A_t\bmod w=(W_t^0)^{|\Delta|}\bmod w=1,
 \qquad |\Delta|=(\ell^2-1)/m .
$$
The last equality uses the established $m$-th power and the size of the residue field. The fields $F_0/K$ are totally ramified at all primes above $\ell$ and unramified elsewhere, since $H_m/I$ is the indicated tame ring class subextension, while the auxiliary prime splits in $K$.

For any integer $n\ge1$ one obtains the exact equivalence
$$
                U_t^n\in(F_0^\times)^m
       \quad\Longleftrightarrow\quad A_t^n\in(\sigma-1)V.             \tag{7}
$$
If $U_t^n=B^m$, then $B$ is a unit. From $(\sigma-1)D_m=m-N$ and $N A_t=1$, the discrepancy $(\sigma B/B)A_t^{-n}$ has $m$-th power one. At $w\mid\ell$ inertia acts trivially on the residue field and $A_t\equiv1$. Reduction is injective on $\mu_m$, so $\sigma B/B=A_t^n$. Also $NB\in\mu_m$ since $N(U_t)=1$, and $NB\equiv B^m=U_t^n\equiv1\bmod w$, giving $NB=1$. Conversely, if $A_t^n=\sigma B/B$ with $B\in V$, applying $D_m$ yields $U_t^n=B^m$. It follows from (6) and (7) that
$$
 \operatorname{ord}K_\ell
 =\operatorname{lcm}_{t=1,2}\operatorname{ord}
      \bigl([A_t]\in V/(\sigma-1)V\bigr).
$$
In particular failure at every factor of $m$ gives exact integral equations $A_t=\sigma B_t/B_t$ with $B_t$ a norm-one global unit.

In fact the complete integer order can be read from two algebraic integers in $K=I(E[m])$, dispensing with power tests in the auxiliary ring class extension. Define without any Hilbert-90 choices
$$
   Y_t=\sum_{j=0}^{m-1}\prod_{a=0}^{j-1}\sigma^a(A_t^{-1})
       \in\mathcal O_{F_0},\qquad
   R_{\ell,t}=N_{F_0/K}Y_t\in\mathcal O_K.
$$
The empty product is one. Since $N A_t=1$, reindexing the sum gives $\sigma Y_t=A_tY_t$. Since $A_t\equiv1\bmod w$ at every $w\mid\ell$, $Y_t\equiv m\bmod w$ there; hence $Y_t$ is nonzero and a unit at each such place. Its ideal is $G$-invariant and all other primes are unramified. Consequently there is a unique integral ideal $\mathfrak b_t$ of $K$, coprime to $\ell$, with
$$
 (Y_t)=\mathfrak b_t\mathcal O_{F_0},\qquad
 (R_{\ell,t})=\mathfrak b_t^{\,m},\qquad
 U_t=D_m A_t=Y_t^m/R_{\ell,t}.
$$
The last identity follows by applying $D_m(\sigma-1)=m-N$ to $Y_t$. In particular the order of the class of $U_t$ over $F_0$ equals that of $R_{\ell,t}$ over $K$. To check descent of powers, if $R_{\ell,t}^n=B^m$ in $F_0$, then $K(B)/K$ is unramified at a place above $\ell$: $R_{\ell,t}$ is a unit there and the derivative of $X^m-R_{\ell,t}^n$ is a unit at each root. Since $F_0/K$ is totally ramified there, every nontrivial subextension is ramified. Thus $B\in K$; the reverse inclusion of powers is immediate. We have proved
$$
  \operatorname{ord}K_\ell=\operatorname{lcm}_{t=1,2}
   \operatorname{ord}\bigl(R_{\ell,t}\bmod K^{\times m}\bigr). 
$$
The order of $[\mathfrak b_t]\in\ker(\operatorname{Cl}(K)\to\operatorname{Cl}(F_0))$ divides that of $R_{\ell,t}$ modulo $m$-th powers. If $\mathfrak b_t=(C)$, the remaining obstruction is the class of the unit $R_{\ell,t}/C^m$ in $\mathcal O_K^\times/\mathcal O_K^{\times m}$, independent of $C$ in that quotient. The rational absolute ideal norm of $(R_{\ell,t})$ is always an $m$-th power, so that norm does not detect the unit or the capitulation obstruction. The argument does not prove unbounded prime support of these explicit orders.
