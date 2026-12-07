# R1268 — Complete E24 pairings, a fixed cubic flex, and one global \(K_2\) class

Session: Astra-rank2-Sha-405cb21f-20261207. This result retains the original \(E_{24}\) source and the whole usual Selmer condition of [R1252](R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md). The main topic is not yet complete.

The six proofs below register the next steps after [R1263](R1263-complete-steinberg-returns-and-six-fixed-sequences-for-the-native-e24-residue.md). They concern the actual \(3\)-isogenous rank-two curve \(E':y^2=x^3-648\), its original rational elliptic unit \(U\), and all its signed primitive \(72\)-marks. The second entry of every native pairing remains this \(U\). No primitive factor, single summand, norm quotient, or different elliptic motive is substituted for it.

## Precise new conclusions

1. The complete quadratic half-orbit Jacobi operator returns a scalar multiple of the original unit. Its scalar is \(-2p^2(1+2p\,q_p(2))\bmod p^4\). This is an exact identity, not a proof of the required cross-prime nonvanishing.
2. Cyclotomic Weil-pairing fibres give explicit norm-compatible polynomials with every old mark, multiplicity and closed-point transfer retained. The six mixed \(2\)- and \(\sqrt{-3}\)-torsion values of \(U\) are fixed global algebraic units. Their conjugates span rank two, but this fact alone does not identify the original native high local coefficient.
3. A fixed rational nontorsion point gives one rational elliptic division ratio and two exact reciprocity sums. The second sum strictly lowers the observed \(p\)-power order while preserving all \(p^k\) precision.
4. A fixed order-six point \(T\), constructed in a fixed finite division field using a specified Frobenius at \(71\), supplies an independent first local test on a positive-density class of study primes. The actual initial slope is nonzero. Proper-curve reciprocity moves the entire original pairing to two global units over a cyclotomic extension, with no \(p\)-power loss.
5. Put \(R=[4]T\). This is a cubic flex outside \(E'[\sqrt{-3}]\). The fixed field
   \[
      D_0=K(R)=K(t),\qquad t=3x_R/y_R,\qquad t^6=2/3
   \]
   has six conjugates, exactly \([\lambda]R\), \(\lambda\in\mu_6\). On the same study-prime class it splits at \(p\). The entire original pairing is the localization of the explicitly displayed class \(\mathcal B_{m,k}(R)\) in
   \[
      (K_2^M(D_0K(\mu_{p^m}))/p^k)\otimes\mathcal O_{K,p}.
   \]
   All non-\(p\) localizations vanish, and the six \(p\) localizations are unit multiples of each other. Consequently
   \[
      \mathcal B_{m,k}(R)\ne0
       \quad\Longleftrightarrow\quad
      \operatorname{loc}_{v_0}\mathcal B_{m,k}(R)\ne0
   \]
   at the specified original place. This equivalence does not replace a specified component by a sum over places.
6. The explicit isomorphism \((x,y)\mapsto(t^2x,t^3y)\) takes \(E'\) to the rank-zero curve \(E_{-432}\) and \(R\) to its rational flex \((12,36)\). It carries the first rational test function point by point. It does not change the original \(E_{24}\) unit in the second entry.

For \(m\ge3,\ k=3\), nonvanishing of the class in item 5 at infinitely many distinct study primes would finish the topic by the original usual-Selmer bound. Such nonvanishing is not proved here. A fixed rank-zero first test, the density of the study-prime class, and the two-unit global presentation do not individually imply it.

## Audit and references

The root agent read the complete source notes at commits \(1230\mathrm{efda}\), \(b213\mathrm{b43b}\), and \(0045\mathrm{acd5}\), and independently checked the two-sheet divisors, closed-point transfers, constant normalizations, units at \(2,3,p\), exact output orientation, and the six-place argument. The first two executable checks were rerun from their published JavaScript sources: the full mixed-unit calculation passed in 1085 ms; the fixed six-torsion calculation passed, giving \(D\log h(T)=60\bmod71\). The cubic flex has \(D\log h(R)=24\bmod71\), also obtainable directly from its displayed coordinates.

Proper-curve reciprocity here is the integer Milnor-\(K\) transfer law, not just ordinary multiplicative Weil reciprocity. The source reference is Suslin, *Algebraic K-theory of fields*, ICM 1986, §§4.4–4.5; the elementary form and the relation with the general residue-transfer law are also explained in [Kerr, Theorem 1 and the following discussion](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2935F0B80B54986BBA003444F1E9ABF6/S000843950000151Xa.pdf/div-class-title-an-elementary-proof-of-suslin-reciprocity-div.pdf). For the final equivalence, use the degree-two norm-residue theorem and the Brauer–Hasse–Noether injection over the actual number field containing \(\mu_{p^k}\); tensoring with the external unramified coefficient ring modulo \(p^k\) preserves injectivity.

The following proofs retain the source formulas in full; only relative links and heading levels are adjusted. Where an auxiliary integer lift \(a\) of \(\gamma\) is used, independence also follows immediately on the left side: changing \(a\) by \(p b\) changes \(a p^{m-1}P_m\) by \(b p^mP_m=0\). None of the identities loses a \(p\)-adic digit through this choice.


---

## Full proof 1

## A quadratic Jacobi sum on the full two-variable native $E_{24}$ translation

Use the rational $j=0$ model $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and the [original level-$72$ divisor](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Write $A=E'[72]$, $m_T=w(T)+w(T)^{-1}$ on its $\mathcal O_K$-primitive points, zero elsewhere. The six consecutive rotated orbits carry $(2,1,-1,-2,-1,1)$, each with $432$ points. Thus $m_{-T}=-m_T$. Let $\operatorname{div} U=\sum m_T[T]$, $U(O)=1$. We use the two distribution identities $[2]_* m=[\sqrt{-3}]_* m=0$. For the Weierstrass function $W=y^2/x^3$ define the rational function
$$
 \mathcal D(P,B)=\prod_{T\in A}\big(W(P-T)-W(T+B)\big)^{m_T}.
$$
It has the exact identity
$$
 \mathcal D(P,B)=\frac{U(P)^3}{U(B)^3}
 \prod_{\epsilon=\omega,\omega^2} U\left(\frac{P-\epsilon B}{1+\epsilon}\right). \tag{1}
$$
In particular $\mathcal D(P,O)=U(P)^4$, and restricting the rational function to $B=-P$ after cancelling the common factor gives $U(P)^8$.

Indeed the quotient of $E'$ by the six origin-preserving automorphisms is given by $W$. The six simple graphs in the generic zero divisor of a single difference are $P=(1+\epsilon)T+\epsilon B$. For $\epsilon=-1$ the coefficient is $\sum m_T=0$, for $\epsilon=1$ it is the pushforward by $2$, and for the two primitive sixth roots it is a pushforward by an associate of $\sqrt{-3}$. The other two give the displayed graphs with unit denominators. The vertical poles before summing are the two translates of the nonzero points in $E'[\sqrt{-3}]$, each of order three. The complete sum of their translates has coefficient $3m$ in $P$ and $-3m$ in $B$, by the same three-term distribution and oddness. Thus the quotient in (1) is a constant on the proper surface. At a generic $P=B$, the terms $T,-T$ on the left have quotient $-1$. The number of such pairs with odd weight is $864$. On the right the two arguments are negatives of one another. Both values are $1$. At $B=O$ the two unit pullbacks contribute one further $U(P)$, from $-\omega-\omega^2=1$ on the two original character lines. On $B=-P$ both arguments equal $P$. This evaluation uses the whole rational function, including the diagonal zeros of each separate factor.

Fix an inert $p>3$, $q=p^2$, $M=q-1$, a generator $S\in E'[p]$, and $\vartheta:\mathbf F_q^\times\to\mu_M$ the Teichmüller character. For a function $f(a)$ write $e_1 f=M^{-1}\sum_a\vartheta(a)^{-1}f(a)$. All evaluations of (1) on $p$-torsion are units at $p$ for sufficiently large $p$, including repeated or opposite arguments. Put $s=M/2$, $r=1-s$ in $\mathbf Z/M$. Then exactly
$$
 \frac1{M^2}\sum_{a,b\in\mathbf F_q^\times}
 \vartheta(a)^{-r}\vartheta(b)^{-s}\log_p\mathcal D(aS,bS)
   =\frac{J}{M}\,e_1\log_p U(aS),\qquad
 J=\sum_{x\in\mathbf F_q}\vartheta(x)^{M/2}\vartheta(1-x).
 \tag{2}
$$
Nontrivial multiplicative characters are extended by zero at zero. In (1) the two separate-coordinate terms vanish on summing the other variable. For each mixed argument $ca+db$ with $c=(1+\epsilon)^{-1}$ and $d=-\epsilon c$, the term with zero argument vanishes because $\log_p U(O)=0$. On every nonzero sum, scaling both variables by their sum gives the Jacobi sum $J(\vartheta^{-r},\vartheta^{-s})$. The scalar from $c,d$ is $c^r d^s=c$ because $6\mid s$. The two $c$ sum to $1$. Finally $J(\chi,\chi\vartheta^{-1})=J(\chi,\vartheta)$ for $\chi=\vartheta^s$. Substitute $x=t/(t-1)$ and use $\chi(-1)=1$.

The first correction to $J$ sees the ordinary rational Fermat quotient $q_p(2)=(2^{p-1}-1)/p$:
$$
 J\equiv-2p^2(1+2p\,q_p(2))\pmod {p^4}. \tag{3}
$$
For a Teichmüller unit $z$, $(1-z)^{p^4}$ agrees with its residue's Teichmüller lift modulo $p^4$, including $z=1$. Summing its binomial expansion gives $M\sum_{j\equiv s\bmod M}\binom{p^4}{j}$, with positive signs since $s$ is even. For $p\nmid j$ the binomial vanishes modulo $p^4$. For $v_p(j)=1$, put $j=p(s+tM)$, $0\leq t<p$, omitting the single multiple of $p$ in the parentheses. Dividing those binomials by $p^3$ gives $-1/(s+tM)$ modulo $p$, whose sum is zero. Only $j=p^2s$ remains. In
$$
 \binom{p^4}{p^2s}/p^2=-\frac1s\prod_{i=1}^{p^2s-1}(1-p^4/i)
 \equiv 2(1-p H_{(p-1)/2})\pmod {p^2},
$$
only the $i$ divisible by $p^3$ contribute to the product. Lastly $H_{(p-1)/2}\equiv-2q_p(2)\pmod p$, by summing $\binom pi/p\equiv(-1)^{i-1}/i$ for $0<i<p$. Since $M\equiv-1\bmod p^2$, this proves (3).

Both (2) and (3) hold without an assumption on usual $\Sha$. They locate $q_p(2)$ in the first correction to the scalar multiplying the complete native readout. A horizontal non-Wieferich theorem for $2$ controls this scalar correction. To obtain a horizontal statement about the elliptic curve would require an independent value of the left side of (2).

As a check, direct summation in $(\mathbf Z/p^4)[\omega]$ at $p=5,11,17,23$ gives $J=325,2420,78030,11109$ respectively in the rational coefficient, and zero in the $\omega$ coefficient. The congruence above is proved for every good inert $p$, independently of this check.


---

## Full proof 2

## Cyclotomic norm fibres in the complete $E_{24}$ residue pairing

Use the curves, orientation, marked $72$-torsion, and point $R$ of [the six fixed division sequences](../notes/2026-12-07-six-fixed-elliptic-divisibility-sequences-for-the-whole-e24-residue-sum.md). Write $E=E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, $\delta=\sqrt{-3}$, $p>3$ sufficiently large inert, $N=p^m$, $L_m=K(E[N])$, $C_m=K(\mu_N)$, $M=p^2-1$. Choose a primitive point $P_m$, $S=p^{m-1}P_m$ and $\zeta=e_N(P_m,\omega P_m)$.

### A fixed double product

Write $V_B(X)=\prod_{\epsilon\in\mu_6} U(X-\epsilon B)$ and $W=y^2/x^3$, $h=(9-8W)(1-W)/W$. For variable $B$ one has exactly
$$
                  \prod_T V_B(T)^{m_T}=h(B)^{5184}.                 \tag{1}
$$
For the finite additive Fourier proof use [the level-$18$ computation, (2)](../notes/2026-12-07-the-positive-return-from-a-primitive-level-eighteen-function-for-e24.md). The spectrum of $m=\operatorname{div}U$ is supported on primitive frequencies $t$, where it is $g_+ w(t)^{-1}+g_-w(t)$ with $g_+g_-=-5184$. By $U(-X)=U(X)^{-1}$ the divisor on the left of (1) is the negative sum of the six rotations of $m*m$. In the six squared transforms the nonconstant powers $w^{\pm2}$ sum to zero. The transform is thus $-12g_+g_-$ on the primitive frequencies and zero elsewhere. Directly
$$
 \operatorname{div}h=([E[2]]-4[O])*([E[\delta]]-3[O]),
$$
so its transform is $12$ on exactly this support. To fix the multiplicative constant take the two kernel norms in $B$. The left side has norm one under each kernel by the corresponding identities for $U$. For $h$ both norms are constants by the divisor displayed above. At $O$, $h\sim648z^6$ in the Néron parameter. At a nonzero $E[2]$ point $T$, it has leading term $z^{-2}/x_T$, and $\prod x_T=648$. At the two nonzero $E[\delta]$ points it has leading term $z^{-3}/y_T$, whose two coefficients have product $1/648$. Thus both norms are $1$. The quotient constant has fourth and third powers $1$. This proves (1), in particular $\prod_T V_R(T)^{m_T}=1$ since $W(R)=3/2$.

### A polynomial over the cyclotomic field

The Weil fibre of $\zeta$ is one orbit of the kernel of the norm $(\mathcal O_K/N)^\times\to(\mathbf Z/N)^\times$ and has $d_m=(p+1)p^{m-1}$ elements. Define
$$
 F_{m,\zeta}(P)=\prod_{\{\pm Q\}:\,e_N(Q,\omega Q)=\zeta}(x(P)-x(Q)),
 \qquad {\cal F}_{m,\zeta}(P)=F_{m,\zeta}(P)/F_{m,\zeta}(D),         \tag{2}
$$
where $D$ is either nonzero $\delta$-torsion point, $x(D)=0$. These functions belong to $C_m(E)$, their common divisor is the Weil orbit minus $d_m[O]$, and the second function has value $1$ at both choices of $D$.

Let $1\leq s\leq m$, $r=m-s$, $b=p^r$, and $\zeta_s=e_{p^s}(bP_m,\omega bP_m)=\zeta^{b}$. With the ordinary odd division polynomial $\Psi_b$ of leading term $b z^{1-b^2}$ at $O$, one has the identity of functions
$$
 N_{C_m/C_s}{\cal F}_{m,\zeta}(P)
 =\left(\frac{\Psi_b(P)}{\Psi_b(D)}\right)^{d_s}
           {\cal F}_{s,\zeta_s}([b]P).                               \tag{3}
$$
On the left of the unnormalised identity the zeros are exactly the inverse images under $[b]$ of the lower Weil fibre, all simple. On the right $d_s\operatorname{div}\Psi_b$ cancels the poles at all the nonzero $b$-division points. The leading coefficients of the two unnormalised sides at $O$ are both $1$ since $x\sim z^{-2}$. Evaluate also at $D$, using $[b]D=\pm D$, to get (3).

### Transfer of the original symbol

Fix $\alpha\in\mathbf F_{p^2}^\times$ and choose an algebraic integer $a\in\mathcal O_K$ with residues $\alpha\bmod p$ and $1\bmod72$. Put $b_a=p^{m-1}a$, $V=V_R$, $U_a(P)=U([b_a]P)$. In $K_2^M(C_m)$ the original transfer is
$$
 \begin{aligned}
 \operatorname{cor}_{L_m/C_m}\{V(P_m),U(\alpha S)\}
   ={}& \sum_{A=T+\epsilon R}m_T
         \{ {\cal F}_{m,\zeta}(A),U_a(A)\}\\
      &-\sum_{[b_a]Z=T}m_T
         \{ {\cal F}_{m,\zeta}(Z),V(Z)\}.                            \tag{4}
 \end{aligned}
$$
Each sum means one term for each **closed point** in its support, followed by the transfer from its residue field to $C_m$. Equivalently form the indicated Galois-stable geometric cycle, group the components into orbits, and transfer one representative of each orbit. The second line includes the full prime-to-$p$ part of $a$ and the entire $p^{m-1}$-division fibre. The first line is disjoint from all torsion points since $R$ is nontorsion. The second line is disjoint from $O$ and the Weil fibre, since its image under $[b_a]$ is primitive at $72$.

Apply the proper-curve transfer law to the Milnor symbol $\{{\cal F}_{m,\zeta},V,U_a\}$ on $E/C_m$. With residue convention $\partial\{t,u,v\}=\{\bar u,\bar v\}$, a zero or pole in the second entry has negative sign and one in the third has positive sign. The point $O$ contributes zero because $V(O)=U_a(O)=1$. The Weil fibre is one closed point over $C_m$, with residue field $L_m$. Moving the remaining contributions to the other side gives (4). This uses the complete regular curve law in A. A. Suslin, *Algebraic $K$-theory of fields*, ICM 1986, (4.4) and (4.5.1), pp. 232–233 ([proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1986.1/ICM1986.1.ocr.pdf#page=335)).

Changing $F_{m,\zeta}$ by its constant normalisation in (2) cancels *between* the two lines of (4). Indeed Weil reciprocity gives $U_a(\operatorname{div}V)=V(\operatorname{div}U_a)$, using the same closed-point norms. Either product is exactly $h([b_a]R)^{5184(-1)^{m-1}}$. For the first side, $[b_a]$ permutes the $72$-marks with $w(b_a)=(-1)^{m-1}$ and (1) applies at $[b_a]R$. This calculation retains the nonconstant value for the actual representative $a$.

For $k\le m$ take the $p^k$-Hilbert exponents after completion, in the fixed basis $\zeta^{N/p^k}$, with unramified coefficient extension for the Teichmüller scalars. The actual pairing of $e_pV(P_m)$ with $e_1 U(S)$ is the sum of (4) with coefficients $\widetilde\alpha^{-1}/M$. Indeed a common Teichmüller Galois rotation $\eta$ in the two input points acts on the value group through $\eta^{p+1}$. Applying the projector $e_p$ to the first slot contributes $\eta^{-p}$, and moving $\eta$ to the second slot and relabelling $\alpha=\eta^{-1}$ gives $\alpha^{-1}$. The second projector consequently acts as the identity in this pairing. Transfer preserves the local invariant with this common basis.

Finally the field norm of the *whole* transfer down one cyclotomic layer, $m\ge2$, equals
$$
 -\operatorname{cor}_{L_{m-1}/C_{m-1}}
       \{V_{[p]R}([p]P_m),U(\alpha S)\}.                             \tag{5}
$$
Indeed the second slot already lies in $L_1$. The conjugates of $P_m$ over $L_{m-1}$ are precisely all its $p^2$ division siblings. The $[p]$-norm of $U$ is $U^{-1}$ since $w(p)=-1$ on the $72$-divisor and at $O$ the nonzero $p$-points cancel in opposite pairs. The same norm on $V_R$ gives $V_{[p]R}^{-1}$. The transfer tower now gives (5). For a comparison at the level of the two closed-point sums, the local coordinates of the second-line points $Z$ lie in the compositum of the unramified extension and $L_{m-1}$, because the remaining division is prime to $p$. The final cyclotomic layer stays of degree $p$ over that compositum. Thus (3) applies before grouping the points over $[p]Z$; the product of the second entries over each of the $p^2$ preimages is $V_{[p]R}^{-1}$. The division-polynomial correction in (3) cannot be used separately from these closed-point sums.

The terminal $p^k$ digit of the pairing still requires a coefficient field containing $\mu_{p^k}$. Equations (3)–(5) give exact reductions above that layer. The horizontal nonvanishing of the sum in (4), with all its second-line points and the original Teichmüller projection, remains open.


---

## Full proof 3

## The six mixed bottom marks give one relative unit and its conjugates

For $E':y^2=x^3-648$ put $A=E'[72]$, $K=\mathbf Q(\omega)$, $\delta=\sqrt{-3}$. Let $U$ be [the native rational unit](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md), normalised by $U(O)=1$. In the rational variable $W=y^2/x^3$ it is the full product $U(P)=\prod_{T\in A}W(P-T)^{m_T}$, with the weights $m_T=(2,1,-1,-2,-1,1)$ on the six primitive $432$-point orbits and zero on the complement. These are the same functions and marks as in [the native pairing](../notes/2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md).

Put $G=E'[2]+E'[\delta]$. On $E'[2]$ and on $E'[\delta]$ one has $U=1$. To see this, oddness gives $U(-P)=1/U(P)$ and the divisor and origin give $\prod_{i=0}^2U(\omega^iP)=1$. For a nonzero $2$-division point $D_2$, multiply $U$ over $D_2+E'[\delta]$. The norm is $1$ and the two off-centre points are negatives. For $D_3\in E'[\delta]\setminus O$, the norm over $D_3+E'[2]$ is $1$ and the three off-centre points constitute a full cubic rotation orbit.

At the six remaining points of $G$ one has $x^3=-5184$, $y^2=-5832$. For example on the model $y^2=x^3+1$, the corresponding points are the rotations of $(-1,0)+(0,1)=(2,-3)$; a sextic isomorphism preserves $W$ and the complete marked product. Equivalently one obtains the displayed coordinates on $E'$ by adding the actual points of $E'[2]$ and $E'[\delta]$. Choose the mixed point $P$ with real $x=-12\sqrt[3]3$ and $y=54\sqrt{-2}$. Then
$$
 b=U(P)\in F=\mathbf Q(\sqrt[3]3,\sqrt{-2}),\qquad
 b\bar b=1,\qquad b_0 b_1 b_2=1,\quad b_i=U(\omega^iP).             \tag{1}
$$
The bar in the middle identity fixes the real cubic subfield. Each $b_i$ is a global unit. At a prime away from $2,3$ the entire support is étale and disjoint from $G$, and $U(O)=1$ removes any vertical coefficient. At $2$ or $3$ take a finite extension of good reduction, possible because $j$ is integral. Every $P-T$ has prime-to-residue-characteristic component of the original top $9$- or $8$-division order, respectively, since translating by $P$ adds only a bottom point. It therefore avoids the reductions of the zeros and poles of $W$, all in $E'[2]$ or $E'[\delta]$. Each factor has the same valuation, the vertical coefficient of $W$ on the good fibre. In the product the coefficients $m_T$ sum to zero. The argument applies to every embedding and to the inverse.

The rank of $\ker(N_{F/\mathbf Q(\sqrt[3]3)}:\mathcal O_F^\times\to\mathcal O_{\mathbf Q(\sqrt[3]3)}^\times)$ is one. Indeed $F$ has three complex places and the real cubic has one real and one complex place. The image of the norm contains the squares of the units below. The [finite certificate](../scripts/e24-six-mixed-unit-values.js) evaluates all $2592$ factors at each of the six points in the original $71$-adic good-reduction frame. With $a+b\omega$ written $(a,b)$ and the rotations in the order of that certificate, the residues are
$$
 (1,1),\ (41,56),\ (56,15),\ (0,70),\ (41,30),\ (11,41).
$$
Their multiplicative orders are $6,420,420,6,420,420$. A torsion unit in the normal closure, of degree at most twelve, cannot reduce to order $420$, since $\varphi(420)=96$. All six are conjugate over $\mathbf Q$ (the cubic and quadratic splitting fields are independent over $K$), so $b$ is nontorsion. The joint subgroup generated by $b_0,b_1,b_2$ has rational rank two. Its $C_3$-representation is a nonzero quotient of the irreducible rational augmentation summand because of (1).

These results identify all six mixed bottom values of the original $U$. They do not identify a whole $p$-torsion projection with a single bottom value.

---

## Full proof 4

## A single rational elliptic divisibility ratio and a strict drop in the order of the observed point

Use $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, and $U$ from [the native tame pairing](../notes/2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Let $p>3$ be sufficiently large and inert, $N=p^m$, $1\le k\le m$, $M=p^2-1$, $L_m=K(E'[N])$, $C_m=K(\mu_N)$. Choose a primitive point $P_m$, $S=p^{m-1}P_m$ and $\zeta=e_N(P_m,\omega P_m)$. Put $G=E'[2]+E'[\sqrt{-3}]$ and take the single rational point and function
$$
 B=(22,100),\qquad W=y^2/x^3,\qquad h=(9-8W)(1-W)/W .
$$
The point is nontorsion by Nagell–Lutz, since $5\mid100$ and the curve discriminant is prime to $5$. The orders $n_T$ of $h$ on $G$ are $6,-2,-3,1$ according as $T$ is $O$, nonzero of order $2$, nonzero in $E'[\sqrt{-3}]$, or a sum of the latter two types. The exact norms by $2$ and $\sqrt{-3}$ are both $1$, as shown in [(1) of the cyclotomic calculation](../notes/2026-12-07-cyclotomic-norm-fibres-in-the-complete-e24-residue-pairing.md). For the good inert $p$, the $[p]$-norm of $h$ equals $h$. Indeed its divisor is unchanged after pushforward, since $[p]$ permutes each type. The quotient constant has fourth and third powers $1$ by commuting the norms.

### A shallow input over the original single $p$-place

For the first factor of the pairing take $V(P)=h(P-B)/h(B)$. Its logarithmic derivative at $O$ is a nonzero rational number. In fact $W(B)=1250/1331$, $dh/dW=8-9/W^2$ and $DW(B)\ne0$ for the Néron derivative $D$. Modulo a fixed finite set of primes its linear coefficient is a unit. Hence $e_p V(P_1)$ meets the shallow first graded unit in the external Frobenius component, exactly as in the cited native pairing. At every higher level the norm of $h(P_m-B)$ down to $L_1$ is $h(S-[p^{m-1}]B)$ by the full $[p]$-norm just proved. The point $[p^{m-1}]B$ reduces to $\pm B$ because $\#E'(\mathbf F_p)=p+1$. Thus the same first graded term is nonzero at every level. The constant $h(B)$ is killed by the nontrivial projector.

In particular, the order-$p^k$ pairing of $e_p h(P_m-B)$ with $e_1 U(S)$ detects a nonzero deep/Bloch–Kato residue line if the second entry has already been divided by $p^{k-1}$. Any nonzero full pairing with $k\le3$ suffices for finiteness of the usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$, by the global $p^3$ necessary condition and [the all-inert result](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md).

### One rational denominator and its orientation

The following are actual field norms:
$$
 H=N_{L_m/C_m}h(P_m-B)\in C_m^\times,\qquad
 N_{C_m/K}H=d_m=\frac{h([p^m]B)}{h([p^{m-1}]B)}\in\mathbf Q^\times.       \tag{1}
$$
The second norm runs through all primitive $N$-points, the difference between the full kernels at $m$ and $m-1$. Complex conjugation fixes $H$. Indeed it preserves the Weil fibre $e_N(Q,\omega Q)=\zeta$, since it conjugates both $\omega$ and the value of the pairing, inverting that value twice. Both $h$ and $B$ are rational.

For each prime $\lambda$ of $K$ outside $6p$, the divisor of $h$ has disjoint integral sections on a good model after an unramified extension. Its vertical coefficient is zero, as is also immediate from its formula. Write $\bar B=B_p+B'$ in the finite group of the reduction, with the two terms of $p$-power and prime-to-$p$ order. Then $v_\lambda(d_m)\ne0$ if and only if
$$
          \operatorname{Ann}_{\mathcal O_K}(B_p)=(p^m),\qquad B'\in G.      \tag{2}
$$
If the $p$-part has order at most $p^{m-1}$ and $B'\in G$, both the numerator and the denominator meet the same type of section. The multiplier $p$ is étale at $\lambda$ with unit linear term, so their valuations cancel exactly. Outside these cases neither point meets the divisor unless (2) holds. In (2), $v_\lambda(d_m)=n_{B'}\nu_\lambda$ with $\nu_\lambda>0$ the local intersection multiplicity of $[N]B$ with the lift of $[N]B'$. This also equals the primitive CM division-sequence multiplicity for $B$ at the ideal $(N)\operatorname{Ann}B'$, since the additional low isogeny is étale at $\lambda$. This is one point, at the four ideals $(N),(2N),(\sqrt{-3}N),(2\sqrt{-3}N)$.

The points $B_p,\omega B_p$ are a basis of $E'[N]$ defined over $k_\lambda$, so $\lambda$ splits completely in $L_m$. Over $\lambda$, the divisor of $H$ is supported at the unique prime $\mathfrak q$ of $C_m$ specified by
$$
              \zeta\bmod\mathfrak q=e_N(B_p,\omega B_p).
$$
At that prime $v_{\mathfrak q}(H)=v_\lambda(d_m)$. To verify this, the defining norm for $H$ is its single Weil orbit. Only the reduction $Q=B_p$ in that orbit can give $Q-B$ on a section of $G$. The same argument shows that no prime outside $6p$ lies in the support of $H$ unless (2) holds. This argument also fixes the orientation without choosing unrelated finite-field generators.

### Reciprocity with only lower-order observation primes

Fix a positive $D_0$ divisible by $6$ such that $[D_0]B$ is sufficiently deep in the local formal groups at $2,3$ for $U$ to take values in the principal units there. Such an integer exists by continuity and $U(O)=1$. For each $\gamma\in\mathbf F_{p^2}^\times$ choose $b_\gamma\in D_0(p+1)\mathcal O_K$ congruent to $\gamma$ modulo $p$, and set
$$
 u_\gamma=U([b_\gamma p^{m-1}]B)\in K^\times,\qquad
 v_\gamma=u_\gamma/\bar u_\gamma .
$$
At every $\lambda$ in (2), $u_\gamma$ reduces to the actual second entry $U([\gamma p^{m-1}]B_p)$ since $b_\gamma$ annihilates $G$. At $p$, $[p+1]B$ belongs to the formal group over $\mathbf Q_p$, so the argument of $U$ lies in the part of formal parameter valuation at least $m$. The power series for $U$ at $O$ has integral coefficients for sufficiently large $p$. It starts with $1+O(z^3)$: $D\log U(O)=0$ by the native rank-two central value and $U(-P)=U(P)^{-1}$ in the odd parameter $z=-x/y$. Thus $u_\gamma\in1+p^{3m}\mathcal O_{K,p}$, a $p^k$th power for $k\le m$. At $2,3$ it is a local $p^k$th power by the choice of $D_0$.

Write $\rho_{\mathfrak q}(a)$ for the discrete logarithm to $\zeta^{N/p^k}\bmod\mathfrak q$ of $\bar a^{(\#k_{\mathfrak q}-1)/p^k}$, for any unit at $\mathfrak q\nmid p$. Up to a single Hilbert-symbol sign convention, the full native pairing in $L_{m,p}$ equals
$$
 \begin{aligned}
 \frac{1}{M}\sum_\gamma \widetilde\gamma^{-1}
    \sum_{\mathfrak q\nmid6p,\ v_{\mathfrak q}(H)\ne0}
       v_{\mathfrak q}(H)\,\rho_{\mathfrak q}(u_\gamma)
 =\frac1{2M}\sum_\gamma\widetilde\gamma^{-1}
    \sum_{\mathfrak q\nmid6p,\ v_{\mathfrak q}(v_\gamma)\ne0}
       v_{\mathfrak q}(v_\gamma)\,\rho_{\mathfrak q}(H)
               \pmod {p^k}.                                             \tag{3}
 \end{aligned}
$$
For the first equality with the native pairing, apply the local Hilbert product formula to $e_p h(P_m-B)$ and $e_1U(S)$. At $2,3$ the original $U(S)$ has trivial $p$-Kummer class by the [single-place proof](../notes/2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). At the other primes away from $p$, $U(S)$ is an integral unit and the preceding calculation gives the valuations of the first factor. As in the [six-sequence formula](../notes/2026-12-07-six-fixed-elliptic-divisibility-sequences-for-the-whole-e24-residue-sum.md), moving a Teichmüller rotation $\eta$ from the first slot to the second contributes $\eta^{p+1}$ from the value basis and $\eta^{-p}$ from the projector. Relabelling $\gamma=\eta^{-1}$ gives exactly the displayed coefficient. All the primes of $L_m$ above each $\lambda$ are counted in this procedure: only the single embedding with first point reducing to $B_p$ contributes before moving the rotation.

For the equality in (3), apply global reciprocity in $C_m$ to $\{H,u_\gamma\}$. Their divisors have disjoint supports away from $6p$. Indeed at the support of $H$ the point in the argument of $U$ has order $p$, whereas at a prime in the divisor of $u_\gamma$ that argument reduces to a primitive $72$-point. The contributions above $6p$ vanish by the local power result. The tame Hilbert formula therefore interchanges the two lists of primes, preserving all multiplicities. Because $H$ is fixed by complex conjugation, replacing $u_\gamma$ by $\bar u_\gamma$ negates the total exponent: the primes are permuted and the fixed discrete-log basis is inverted. This yields the factor $1/2$ with $v_\gamma$.

Every prime on the last line lies above a **rational prime splitting in $K$**, because the divisor of a relative norm-one element of $K$ is zero at a conjugation-fixed prime. At every one its reduction of $B$ has $p$-primary annihilator dividing $(p^{m-1})$: the argument of $U$ reduces to a primitive $72$-point, either for $u_\gamma$ or after conjugation, and $p\nmid b_\gamma$. This proves a strict drop from (2) to the order of the observed point on the last line, with the same full modulus $p^k$. The second entry $H$ there still belongs to $C_m$. The drop in the order of the point alone gives no nonzero value of that complete sum.


---

## Full proof 5

## A fixed point of order six and two global units for the full native local pairing

Let $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$ and $\delta=1+2\omega$. Use the original rational unit $U$ of [the native pairing](../notes/2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Write $\operatorname{div}U=\sum_A m_A[A]$. The sum runs through primitive $72$-torsion, $m_{-A}=-m_A$, $U(O)=1$ and $U(-X)=U(X)^{-1}$. Set $G=E'[2]+E'[\delta]$. For $W=y^2/x^3$ put $h=(9-8W)(1-W)/W$. Its divisor is $\sum_{D\in G} n_D[D]$, with respective orders $6,-2,-3,1$ for the four types $O$, pure two, pure $\delta$, and mixed. We use the [full norm-fibre calculation](../notes/2026-12-07-cyclotomic-norm-fibres-in-the-complete-e24-residue-pairing.md) and the [single rational division ratio and its orientation](../notes/2026-12-07-one-rational-e24-division-ratio-and-a-strict-drop-in-observation-order.md). The [six mixed bottom units](../notes/2026-12-07-the-six-mixed-bottom-unit-values-for-e24.md) and the [two-variable finite projection](../notes/2026-12-07-a-quadratic-jacobi-sum-on-the-full-e24-translation.md) are distinct evaluations.

### One fixed endpoint on a positive-density Frobenius class

Take $Q=(97,-955)\in E'(\mathbf Q)$. It has infinite order by Nagell–Lutz, since $5\mid955$ and the discriminant is a $5$-unit. Fix $72\widetilde Q=Q$, $F=\mathbf Q(E'[72],[72]^{-1}Q)$ and a place of $F$ over $71$. The field $F$ is Galois. The CM field $K$ is contained in $\mathbf Q(E'[72])$, since conjugation acts nontrivially on the action of $\omega$ on $E'[72]$. Both $E'[72]$ and $[72]^{-1}Q$ are unramified at $71$ by good reduction and finite étaleness. Let $\sigma$ be the arithmetic Frobenius there and define the characteristic-zero point
$$
       T=-[4](\sigma^2-1)\widetilde Q\in E'[72].
$$
At an inert good rational prime $p$, the trace of rational Frobenius is zero and $\mathrm{Fr}_p^2=[-p]$ on the reduced curve. In particular $\sigma^2=1$ on $E'[72]$, since $-71\equiv1\bmod 72$. This shows both independence from the choice of $\widetilde Q$ and $\sigma T=T$. At $71$ the reduction of $T$ is $[4]Q=(8,19)$, whose doubles and triples are $(29,58)$ and $(36,0)$ respectively. Its double has nonzero $x$ and hence lies outside $E'[\delta]$. Thus $T$ has exact order six and belongs to $E'[6]\setminus G$. At this same point $W=43$, $h=30$ and $8-9/W^2=5\bmod71$, with $DW\ne0$ for $D=2y\,d/dx$ on rational functions of $x$. Therefore $(D\log h)(T)$ is a nonzero fixed algebraic number. The [exact finite-field check](../scripts/e24-fixed-order-six-endpoint.js) uses the chord law and the reduced rational function directly.

Take primes in the Chebotarev class of $\sigma$, excluding the finite ramified and bad sets and primes dividing these nonzero constants. For each choose a place of $F$ with arithmetic Frobenius **equal** to $\sigma$. These primes are inert in $K$ and are $-1\bmod72$ by the determinant on $E'[72]$. The selected embedding of $\mathbf Q(T)$ is in $\mathbf Q_p$. At that place
$$
       \overline T=\big[(p+1)/18\big]\overline Q .
$$
Indeed the formula before dividing by $72$ reads $-[4](\mathrm{Fr}_p^2-1)\overline{\widetilde Q}=[4(p+1)]\overline{\widetilde Q}$. The precise choice of place fixes which conjugate of $T$ is read. No local invariants over the other embeddings have been added.

For $1\le k\le m$, the rational mark $[p^k(p+1)/18]Q$ differs locally from $[p^k]T=(-1)^k T$ by an element of $E'_{k+1}(\mathbf Q_p)$, the formal subgroup of parameter valuation at least $k+1$. We can multiply the rational mark by $(-1)^k$ to compare with $T$ itself. Evaluating $h(P_m-\cdot)$ at the two marks gives a ratio in $1+p^{k+1}\mathcal O_{L_{m,p}}$, because $P_m$ reduces to zero and $T$ avoids the divisor of $h$. This ratio is a $p^k$th power by the logarithm and exponential. The rational EDS formula from the cited note may therefore be used at this mark without changing the local symbol. Direct evaluation at $T$ has a nonzero linear coefficient at the first graded piece since $(D\log h)(T)$ is a unit. The old-data restriction and the projection to the appropriate external Frobenius embedding are those in the native pairing.

### A six-division function gives a whole identity

Put $N=p^m$, $M=p^2-1$, $C_m=K(\mu_N)$, $L_m=K(E'[N])$, and choose an $\mathcal O_K/N$-generator $P_m$. Let $S=[p^{m-1}]P_m$ and $\zeta=e_N(P_m,\omega P_m)$. Over $B=K(T)C_m$ define
$$
       H(X)=\prod_{\substack{Y\in E'[N]\\e_N(Y,\omega Y)=\zeta}}h(Y-X).
$$
Choose $a\in6\mathcal O_K$, $a\bmod p=\gamma\in\mathbf F_{p^2}^{\times}$, and put $U_a(X)=U([a p^{m-1}]X)$. For a point $A$ of the original support denote by $Z$ the preimages of $A$ under $[a p^{m-1}]$. The multiplicity at $Z$ is $m_A$, since this morphism is étale in characteristic zero. Both $Z$ and $A$ are allowed to run through their complete Galois orbits. Every $Z$ has $p$-part of exponent dividing $p^{m-1}$.

For $Y=T,2T$ let $\ell_Y$ be the usual tangent line $y-y(Y)-3x(Y)^2(x-x(Y))/(2y(Y))$. Then
$$
       g=\ell_{2T}\left(\frac{\ell_T}{x-x(2T)}\right)^3,
       \qquad \operatorname{div}g=6[T]-6[O].
$$
The quotient inside the cube has divisor $2[T]-[2T]-[O]$, and $2T$ is a flex. At the specified $p$-place write $B_v=C_{m,p}$. In $K_2^M(B_v)$ we have
$$
 \sum_{[a p^{m-1}] Z=A}m_A\operatorname{Cor}_{B_v(Z)/B_v}
       \{g(Z),H(Z)\}
   = 6\operatorname{Cor}_{L_{m,p}/B_v}
       \{h(P_m-T),U(\gamma S)\}.                                      \tag{1}
$$
The sum is over closed points, equivalently over geometric points with the usual Galois grouping. The two support sets on the left and in $\operatorname{div}H$ are disjoint by their $p$-orders. Neither contains $O$ or $T$ and $U_a(O)=U_a(T)=1$.

To prove (1) take the three entries $\{g,H,U_a\}$ on the proper curve. Summing tame residues with transfer gives zero. At a zero or pole of $U_a$ the residue is the term on the left. At a point $Y-D$ of the divisor of $H$ the middle entry contributes the opposite sign, with multiplicity $n_D$; the last entry is $U([a p^{m-1}]Y)$, independent of $D$. Since
$$
 \prod_{D\in G} g(Y-D)^{n_D}
        =c\,\big(h(Y-T)/h(Y)\big)^6
$$
by equality of divisors, a constant $c\in K(T)^\times$ is the only ambiguity. Its transfer vanishes, because $Y\mapsto -Y$ belongs to the norm-one Weil orbit and $U$ is odd. For the same reason the transferred symbol with $h(Y)$ is killed by $2$, since $h$ is even; its coefficient is $6$. The orbit on $Y$ over $B_v$ is the full norm-one orbit by the CM Lubin–Tate description. This proves (1). This is the usual proper-curve reciprocity for Milnor $K_3$, in [Suslin, ICM 1986, (4.4) and (4.5.1)](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1986.1/ICM1986.1.ocr.pdf).

The signed weighted sum of (1) with coefficients $\widetilde\gamma^{-1}/(6M)$ gives the original two projectors in the order-$p^k$ Hilbert symbol. Here $\widetilde\gamma$ is the Teichmüller lift. Local corestriction identifies the two Hilbert exponents by the local invariant, using the same $\zeta^{N/p^k}$ at both fields. Moving the first rotation to the value and the second entry supplies the norm exponent $p+1$ as in the cited rational-ratio note. Thus the modulus has undergone no loss.

### Both entries can be made global units

Let $\mathcal A$ be all primitive $72$-points, so $|\mathcal A|=2592$. Set
$$
    \widehat g(X)=g(X)^{2592}/\prod_{Y\in\mathcal A}g(Y).
$$
In (1) substitution of $\widehat g$ for $g$ multiplies the identity by $2592$: the extra constant pairs with the norm of $\prod_Z H(Z)^{m_A}=1$, by evenness of $H$ and oddness of $m_A$. All counts here are over full geometric orbits. The multiplier $2592$ is a unit at every prime being considered.

At a finite place away from $p$, the $p^m$-part of each $Y$ in the defining product for $H$ survives reduction; the order of the $p$-part of $Z$ is smaller. Thus $Y-Z$ avoids every component of $\operatorname{div}h$. At $p$, reduction of $Z$ cannot lie in $G$, since its image under $[a p^{m-1}]$ is a primitive $72$-point. This also proves avoidance for $Y-Z$ at $p$, where $Y$ reduces to zero. At $2,3$ pass to a field of good reduction; the vertical valuation of $h$ there is zero by $N_{[2]}h=1$ (at the generic point of the special fibre the norm multiplies its common valuation by four). Hence $H(Z)$ is a global unit. For $g(Z)$, both $Z$ and $Z-T$ stay away from $O$ at every place: their images are $A$, whose prime-to-residue component is nonzero, since it is primitive at both $2$ and $3$. All $Y\in\mathcal A$ and $Y-T$ have the same avoidance, since subtracting a point of exponent six cannot remove either the top $8$ or the top $9$ component. Consequently $g(Z)$ and the $g(Y)$ have the same vertical valuation in each good model, including after passage to good reduction at $2,3$. The normalization shows that $\widehat g(Z)$ and its inverse are integral at every finite place.

The right side of (1), after the original rotations, is therefore a specified localization of a sum of global symbols of two units. At places away from $p$ their order-$p^k$ Hilbert symbols vanish. Reciprocity imposes a relation across the places over $p$ of $K(T)C_m$; the proof uses the selected one fixed above, without replacing its value by that sum. A nonzero value of the indicated projected localization with $k\le3$ would imply usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$ finite by the native $p^3$ condition. The calculation does not prove such nonvanishing on infinitely many primes of the Frobenius class.

---

## Full proof 6

## A single cubic flex detects the global two-unit class for the native E24 pairing

Keep $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$ and the positive-density class of [the fixed six-torsion endpoint](../notes/2026-12-07-a-fixed-six-torsion-endpoint-for-the-whole-e24-local-pairing.md). Fix the same place over each $p$ and put $R=[4]T$, with $T$ the characteristic-zero point in that note. All field and unit normalizations on the **second** entry are those of [the original E24 source](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). In particular we use $S=[p^{m-1}]P_m$ on $E'$ and the original $U$, with $\operatorname{div}U=\sum_A m_A[A]$, $m_{-A}=-m_A$, $U(-X)=U(X)^{-1}$ and $U(O)=1$. The positive and negative $72$-components in $m_A$ are both included. Write $N=p^m$, $M=p^2-1$, $1\le k\le m$, $L_m=K(E'[N])$, $C_m=K(\mu_N)$, and $\zeta=e_N(P_m,\omega P_m)$. Let $\mathcal O=\mathcal O_{K,p}$, acting as external coefficients.

### A rational flex on the rank-zero curve

The flex $R$ is outside $E'[\sqrt{-3}]$. Hence $x_R^3=2592$ and $y_R^2=1944$, by the $3$-division polynomial. At $71$ it reduces to $(29,13)$. For $W=y^2/x^3$, $h=(9-8W)(1-W)/W$, we have $W(R)=3/4$, $h(R)=1$ and $(dh/dW)(R)=-8$ exactly. Since $DW=3888y/x^4$ on $E'$, $(D\log h)(R)\ne0$, with value $24\bmod71$ in the indicated orientation. In particular the first local unit has a nonzero initial slope for all sufficiently large primes of the fixed class. Put
$$
    t=\frac{3x_R}{y_R},\qquad t^6=\frac23,\qquad D_0=K(R)=K(t).
$$
The scaling $\iota(x,y)=(t^2x,t^3y)$ maps $E'$ isomorphically to $E_{-432}:y^2=x^3-432$ and sends $R$ to $R_0=(12,36)$; conversely these coordinates recover $R$ from $t$. The extension $D_0/K$ is cyclic of degree six: $K$ contains $\mu_6$, and $v_{(2)}(2/3)=1$. Its six conjugates of $R$ are precisely $[\lambda]R$ for $\lambda\in\mu_6$. Under the convention $[\omega](x,y)=(\omega x,y)$ the quotient $3x/y$ transforms by $\lambda$, as one checks on $\omega$ and $-1$.

The equality
$$
 h_{E'}(P-R)= h_{E_{-432}}\big(\iota P-R_0\big)                         \tag{1}
$$
holds as an identity of rational functions since both occurrences of $W$ are the same. The rational flex and the isomorphism in (1) fix its phase. The curve $E_{-432}$ is the rational $3$-isogenous curve to $E_{16}$, in the rank-zero isogeny class of conductor $27$. Its rank zero also follows directly from Fermat's theorem for exponent three: the coordinates $(36+y)/(6x)$ and $(36-y)/(6x)$ have sum of cubes $1$ on $E_{-432}$, and have rational inverse on the open set where their sum is nonzero. The rank status does not enter the identities below. The second slot still lies on $E'$ with the stated $U$; (1) transfers only the first slot. The corresponding Kummer character $\sigma\mapsto\sigma(t)/t$ cuts out the same field as a sixth root of $-18$, because $-18=(2/3)(\sqrt{-3})^6$.

### A division polynomial and the original small function

Let $\mathcal A$ be the $2592$ primitive $72$-points. The following are polynomials and rational functions over $C_m$:
$$
 \mathcal D(X)=\prod_{\substack{\{\pm Y\}\\e_N(Y,\omega Y)=\zeta}}
                   (x(X)-x(Y)),\qquad
 \widehat{\mathcal D}(X)=
  \mathcal D(X)^{2592}\Big/\prod_{Y\in\mathcal A}\mathcal D(Y).
$$
For $\gamma\in\mathbf F_{p^2}^{\times}$ choose $a\in6\mathcal O_K$ reducing to $\gamma$. Put $U_a(X)=U([a p^{m-1}]X)$ and let $Z$ range over its divisor, with coefficient $m_A$ where $[a p^{m-1}]Z=A$. For $B=D_0 C_m$ and $J=D_0L_m$, one has the exact identity
$$
 \begin{split}
 2592\,\operatorname{Cor}_{J/B}
          \{h(P_m-R),U(\gamma S)\}
   =-\sum_Z m_A\,\operatorname{Cor}_{B(Z)/B}
          \{\widehat{\mathcal D}(Z),h(Z-R)\}
       \qquad\text{in }K_2^M(B).                                       \tag{2}
 \end{split}
$$
The right-hand side uses closed points with their residue fields. For the proof, take the proper-curve reciprocity law for $\{\mathcal D,h(X-R),U_a\}$. The divisor of $\mathcal D$ has simple zeros at the indicated points and its only pole at $O$. Its zeros form one orbit over $B$. Indeed inertia at the single $p$-place of $K$ is already the full Lubin–Tate group $(\mathcal O_K/N)^\times$ on $L_m$; $p$ splits completely in $D_0/K$ on the chosen ray, giving linear disjointness. The Weil fibre is the orbit of the norm-one subgroup. Its multiplicity-one residues are $\{h(Y-R),U([a p^{m-1}]Y)\}$; their transfer is the left-hand symbol before multiplication by $2592$. The pole at $O$ contributes zero, as do the zeros and poles of $h(X-R)$, because $U_a(O)=U_a(R+D)=1$ for every $D\in E'[2]+E'[\sqrt{-3}]$. The remaining residues give the minus sign in (2). The normalization by the constant does not affect those residues: the global norm product of $h(Z-R)^{m_A}$ equals $1$ by ordinary Weil reciprocity for $h(X-R)$ and $U_a$ with disjoint divisors. This calculation proves independence from every lift $a$.

Both entries on the right of (2) are global units. For $h(Z-R)$, reduction of $Z-R$ cannot meet a divisor section $D$, since applying $[a p^{m-1}]$ would give zero while the reduction of $A$ retains a nonzero prime-to-residue-characteristic component. The vertical coefficient of $h$ on a good model is zero by its $[2]$-norm $1$ (after potential good reduction at $2,3$). For $\mathcal D$, $Z$ and each primitive $72$-point in the normalizing product avoid $O$ on such a model. At any place away from $p$, none can reduce to $\pm Y$ in the Weil fibre, since its full $p^m$-part survives and the $p$-part of $Z$ has exponent at most $p^{m-1}$. At $p$, $Y$ reduces to $O$. Thus all evaluations of $\mathcal D$ in the quotient have the same vertical valuation. Descending the resulting zero valuations proves the claim including primes above $2,3$.

### One localization detects divisibility in a number field

Define $\mathcal B_{m,k}(R)$ in $(K_2^M(B)/p^k)\otimes_{\mathbf Z}\mathcal O$ by taking the sum over $\gamma$ of either side of (2), with coefficients $\widetilde\gamma^{-1}/(2592M)$. A tilde denotes the Teichmüller lift. This uses the full original $\chi=\operatorname{Teich}(\psi_{E'}\bmod p)$ projection; the first rotation can be moved to the second entry and to the output with exponent $p+1$, as in [the oriented rational formula](../notes/2026-12-07-one-rational-e24-division-ratio-and-a-strict-drop-in-observation-order.md). Thus the localization at the chosen place, evaluated with $\zeta^{N/p^k}$, is the full original local Hilbert value with the first test (1). The local invariant is compatible with corestriction. All operations take place in the same external coefficient embedding; no application of coefficient Frobenius has been made to the second slot.

For $\lambda\in\mu_6$, $h(P_m-[\lambda]R)=h([\lambda^{-1}]P_m-R)$. The automorphism $P_m\mapsto[\lambda^{-1}]P_m$ fixes $B$ (its norm is $1$). Moving it across the transfer takes $U(\gamma S)$ to $U(\gamma\lambda S)$. Relabeling the full sum, and using that the Teichmüller lift of $\lambda\bmod p$ is $\lambda$ in the chosen embedding, gives
$$
                  \mathcal B_{m,k}([\lambda]R)
                       =\lambda\,\mathcal B_{m,k}(R).                  \tag{3}
$$
The action of $\operatorname{Gal}(D_0/K)$ on this element is given by (3), since it extends to $J$ acting trivially on $L_m$. There are exactly six primes over $p$ in $B$, permuted transitively by this group: $C_m/K$ is totally ramified at its single $p$-place and $D_0/K$ splits there (the selected Frobenius fixes $R$). In particular their localizations are all unit multiples of one another after transport. Away from $p$ every localization is zero in $K_2^M(B_v)/p^k$ by (2) and the tame Hilbert formula for two units. Complex places give zero.

Since $\mu_{p^k}\subset B$, the norm-residue theorem in degree two and a choice of its generator identify $K_2^M(B)/p^k$ with $\operatorname{Br}(B)[p^k]$ with its indicated Tate factor. The Brauer–Hasse–Noether injection into the sum of all local Brauer groups is injective after finite free extension of coefficients. Consequently
$$
 \mathcal B_{m,k}(R)\ne0
  \quad\Longleftrightarrow\quad
   \operatorname{loc}_{v_0}\mathcal B_{m,k}(R)\ne0                      \tag{4}
$$
at the **specified** place $v_0$ used for (1). This statement is about divisibility of the displayed global class, not a sum of its local invariants. For $k\le3$, either side of (4) is sufficient for finiteness of the usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$. Formula (4) and the rank-zero identification (1) leave open whether the specified global class is nonzero for infinitely many $p$.