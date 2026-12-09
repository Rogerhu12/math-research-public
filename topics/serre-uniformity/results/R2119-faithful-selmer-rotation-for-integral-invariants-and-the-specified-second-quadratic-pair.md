# Faithful Selmer rotation for integral invariants and the specified second quadratic pair

**Status: proved.** Let $E/\mathbf Q$ be the same original non-CM curve, and let

$$
                 p>37,\qquad p\equiv1\pmod3

$$
be an actual nonsplit-normalizer prime. No integrality or height condition is imposed on $J=j(E)$. Let $D$ be the actual projective $p$-division field, $K$ its actual quadratic normalizer field, and

$$
                 C=\operatorname{Gal}(D/K)=C_{p+1}.

$$
For a rational equation of $E$ with discriminant $\Delta$, use its actual marked curve and points

$$
 B:y^2=x^3-1728\Delta,\qquad Y_U\in B(D),\qquad
 V=\mathbf Q[C]Y_{U_0}\subset B(D)\otimes\mathbf Q .

$$
The exponent of the marked twist is $+1$, since $p\equiv1\bmod6$. Fix a prime $\ell\ge5$ with $\ell^a\Vert p+1$, and put

$$
 H=C_{\ell^a},\quad F=D^H,\quad m=(p+1)/\ell^a,\quad T=C/H .

$$
The canonical subgroup of $C$ of order $m$ identifies with $T$. It acts on $F$, on the marked points, and on the Selmer group over $F$. In particular $m$ is even and prime to $\ell$.

**Theorem.** The action of $T$ on the nontrivial $T$-part of $\operatorname{Sel}_\ell(B/F)$ is faithful. Here the nontrivial part is the kernel of the averaging idempotent $\frac1m\sum_{t\in T}t$. More precisely, every prime power $r^b\Vert m$ divides the order of a nontrivial character actually occurring in that Selmer group. If $m>2$, then

$$
 \dim_{\mathbf F_\ell}
       \operatorname{Sel}_\ell(B/F)_{\mathrm{nontriv}\,T}
 \ \ge
       \sum_{\substack{r^b\Vert m\\r^b>2}}\varphi(r^b).                 \tag{1}

$$
If $m=2$, the same dimension is at least one. These statements hold for every actual $p>37$ in the displayed congruence class; no unspecified large-$p$ threshold is involved.

In particular, if

$$
                           p=2\ell^a-1>37,                          \tag{2}

$$
then $F=K\mathbf Q(\sqrt p)$ and

$$
 \operatorname{Sel}_\ell(B^{(p)}/K)\ne0,\qquad
 s_\ell(B^{(p)}/\mathbf Q)+
 s_\ell(B^{(p d_K)}/\mathbf Q)\ge1,                                  \tag{3}

$$
where $d_K$ is any squarefree rational representative of $K$ and $s_\ell$ denotes the $\mathbf F_\ell$-dimension. Thus simultaneous vanishing of the two specified rational Selmer groups in (3) rules out the original exceptional prime, also when the original $J$ is integral. Formula (3) concerns this specified second pair; it does not assert a first-pair nonvanishing in the integral case.

The inputs are the proved [faithful-rotation theorem, §§1–2](R2119-faithful-rotation-on-the-actual-marked-neighbors-including-integral-invariants.md) and [single-local-character theorem, §§1–3](R2119-the-single-local-selmer-character-and-the-prime-power-half-of-p-plus-one.md). The point of the present result is their simultaneous use at the original curve with the unrestricted $J$-quantifier.

## 1. Faithfulness at every original prime in this congruence class

The faithful-rotation theorem proves, for every actual $p>37$, that the kernel of $C$ on $V$ is a $3$-group. This is its elementary torsion-and-own-inertia conclusion, before the unlikely-intersection argument used there for a general congruence class. Since $3\nmid p+1$ here, that kernel is trivial.

Let $\mathcal S\subset\widehat C$ be the character support of $V$, over a characteristic-zero splitting field. The preceding assertion says

$$
                 \bigcap_{\chi\in\mathcal S}\ker\chi=1.

$$
Restrict to the canonical subgroup $T$, and let $\mathcal S_T$ be the set of its distinct restricted characters. Then

$$
                 \operatorname{lcm}_{\theta\in\mathcal S_T}
                                      \operatorname{ord}(\theta)=m. \tag{4}

$$
Indeed an element of $T$ annihilated by every such restriction is annihilated by all of $\mathcal S$, so is the identity. The rationality of $V$ also makes $\mathcal S_T$ stable under every automorphism of the cyclotomic field $\mathbf Q(\mu_m)$. In particular if one character of order $d\mid m$ occurs, all $\varphi(d)$ characters of that exact order occur.

Neither assertion requires the additive-basis property of a genuine-pole support. That stronger property was used for other lower bounds in the single-character paper; it is not used here.

## 2. The one local defect applies without a pole

Write $\tau$ for the unique nontrivial quadratic character of $T$. The local calculation in the single-character theorem gives

$$
 3\mid v_p(\Delta),\qquad k=v_p(\Delta)/3\bmod2,\qquad
                         \delta=\tau^k.                            \tag{5}

$$
For a finite field $\mathbb F/\mathbf F_\ell$ containing $\mu_m$, restriction induces

$$
 \bigl(\operatorname{Sel}_\ell(B/F)\otimes\mathbb F\bigr)_\theta
 \ \simeq\
 \bigl(\operatorname{Sel}_\ell(B/D)^H\otimes\mathbb F\bigr)_\theta
                         \quad(\theta\ne\delta).                    \tag{6}

$$
We explain why this cited isomorphism has exactly the unrestricted quantifier required here.

The original own-prime theorem makes $E$ potentially good supersingular at $p$. Invariant zero is ordinary when $p\equiv1\bmod3$, so $v_p(J)=0$, and $c_4^3=J\Delta$ proves the divisibility in (5). Thus over $\mathbf Q_p$, $B$ is a quadratic $p^k$-twist of a good ordinary $j=0$ curve $B_0$. Actual projective inertia has index dividing three in $C$; since $3\nmid p+1$, it is all of $C$. The decomposition group is the full dihedral group, with a unique place of $D$ over $p$, ramification index $p+1$, and residue degree two. Its local quadratic extensions include $\sqrt p$. The odd group $H$ fixes these quadratic elements, so $B$ is good over both $F_v$ and $D_w$.

The extension $D_w/F_v$ is totally ramified with group $H$. Its formal group is a pro-$p$ group and hence cohomologically trivial for the $\ell$-group $H$. On the reduction, $H$ acts trivially. Rotations act on this local cohomology only through the scalar $\tau^k$: they fix the residue field, commute with $H$, and act on the good-model isomorphism by the sign of $(\sqrt p)^k$. Therefore the possible local Weil--Châtelet kernel is entirely in the character $\delta$, with multiplicity at most two.

At places away from $p$, the extension $D/F$ is unramified and the local cohomology obstruction is zero, including at places of residue characteristic $\ell$. This is the unramified formal-group, connected-reduction, and component-group argument in [the parent Selmer descent theorem, §§1–2](R2119-selmer-descent-of-the-original-rotation-support-and-two-specified-quadratic-pairs.md): the $j=0$ component groups have order at most four and $\ell\ge5$. Also $B(D)[\ell]=0$, by that theorem's irreducibility and dihedral-abelianization argument. Inflation--restriction consequently gives the required global $H^1$ isomorphism. Its comparison of local Kummer conditions has only the one possible character just identified. Since $\ell\nmid m$, taking $T$-character components is exact, proving (6).

All ingredients in this paragraph concern actual inertia, the same original discriminant, ordinary good reduction of $B_0$, and Galois cohomology. None assumes a negative valuation of $J$, a Tate pole, or a nonzero Fourier coefficient supplied by such a pole.

If $p\equiv1\bmod4$, then $p\equiv1\bmod12$; invariant $1728$ is ordinary as well. Consequently $v_p(J-1728)=0$, and $c_6^2=(J-1728)\Delta$ gives $6\mid v_p(\Delta)$. Thus

$$
                         p\equiv1\bmod4\quad\Longrightarrow\quad
                         k=0,\quad\delta=1.                        \tag{7}

$$
For $p\equiv3\bmod4$ the globally defined determinant quadratic field is $\mathbf Q(\sqrt{-p})$; the preceding reference to $\sqrt p$ is local only. Its ramified inertia sign is the same $\tau$, which is all that the argument requires.

## 3. Passing the actual rational support to characteristic $\ell$

Let $L=(B(D)/B(D)_{\rm tors})\otimes\mathbf Z_\ell$, the full Mordell--Weil lattice, rather than a potentially nonsaturated lattice generated by the marked points. Extend scalars to the ring of integers $\mathcal O$ of an unramified extension of $\mathbf Q_\ell$ containing $\mu_m$. Its residue field may be taken to be $\mathbb F$. For every $\theta\in\mathcal S_T$, the integral idempotent

$$
                     e_\theta=\frac1m\sum_{t\in T}\theta(t)^{-1}t

$$
gives a nonzero free direct summand $e_\theta(L\otimes\mathcal O)$. It is nonzero because its characteristic-zero vector space contains the corresponding part of $V$. Its reduction is therefore nonzero.

The commuting group $H$, an $\ell$-group, has nonzero invariants on every nonzero finite-dimensional representation in characteristic $\ell$. For cyclic $H$, this follows directly from the nilpotence of $h-1$. Hence the reduced $\theta$-summand has a nonzero $H$-invariant vector. Since $B(D)[\ell]=0$, the Kummer injection identifies $L/\ell L$ with the Mordell--Weil subgroup of $\operatorname{Sel}_\ell(B/D)$. It follows that

$$
 \theta\in\mathcal S_T
       \quad\Longrightarrow\quad
 \bigl(\operatorname{Sel}_\ell(B/D)^H\otimes\mathbb F\bigr)_\theta
                                                         \ne0.      \tag{8}

$$
Reduction identifies the roots of unity of order prime to $\ell$ with their residue-field roots. In particular it neither merges the characters in $\mathcal S_T$ nor decreases their orders. Equation (4) remains an equality of least common multiples in characteristic $\ell$.

Together (6) and (8) show that every member of $\mathcal S_T\setminus\{\delta\}$ genuinely occurs in the Selmer group over $F$.

## 4. Removing the defect does not remove any prime-power factor

If $p\equiv1\bmod4$, (7) says that only the trivial character is possibly removed. This does not change (4).

Suppose $p\equiv3\bmod4$. Then

$$
                         v_2(m)=v_2(p+1)\ge2,

$$
since $\ell$ is odd. For each odd prime power $r^b\Vert m$, a character supplying that full prime power in (4) has order divisible by $r^b$, so cannot be $\delta$, whose order is at most two. For the prime two, a character supplying the full $2^{v_2(m)}$-factor has order divisible by a number at least four, so again is not $\delta$. Thus in both congruence cases,

$$
 \operatorname{lcm}_{\theta\in
                   \mathcal S_T\setminus\{1,\delta\}}
                                      \operatorname{ord}(\theta)=m. \tag{9}

$$
These characters occur downstairs by (6)–(8). This proves the claimed faithfulness on the nontrivial part.

For completeness, the dimension bound retains the full rational character families, even though the Selmer group itself is in characteristic $\ell$. The set in (9) is rationally Galois-stable: only the unique characters of orders one and, possibly, two have been removed. Let $\mathcal D$ be the set of its character orders. Then all $\varphi(d)$ characters of order $d$ occur for each $d\in\mathcal D$, and $\operatorname{lcm}_{d\in\mathcal D}d=m$.

For each $r^b\Vert m$ with $r^b>2$, choose one $d\in\mathcal D$ divisible by $r^b$, and assign that prime power to this $d$. For a fixed $d$, the product of the $\varphi(r^b)$ assigned to it is at most $\varphi(d)$. Each assigned number is at least two; their product is at least their sum whenever there are two or more, and with one the assertion is immediate. Summing over $d$ gives (1). The dimension over $\mathbb F$ equals the original dimension over $\mathbf F_\ell$. If $m=2$, equation (9) instead supplies its unique nontrivial character directly, giving dimension at least one.

## 5. The prescribed quadratic pair for every prime-power half

Under (2), primality of $p>3$ already forces $\ell^a\equiv1\bmod3$, so the standing congruence on $p$ is automatic, and $m=2$. The integer $\ell^a$ is odd, so $p\equiv1\bmod4$; together with the standing congruence this gives $p\equiv1\bmod12$. Thus $\delta=1$ and the quadratic character $\tau$ in (9) descends without loss.

The quadratic determinant subfield of $D$ is $\mathbf Q(\sqrt p)$. It is distinct from $K$, so the degree-four field fixed by $H$ is

$$
                              F=K(\sqrt p).

$$
The involution of $F/K$ is precisely $T$. Since $\ell$ is odd, quadratic descent identifies the $\tau$-part of $\operatorname{Sel}_\ell(B/F)$ with $\operatorname{Sel}_\ell(B^{(p)}/K)$. A second quadratic descent from $K$ to $\mathbf Q$ splits the latter group as the direct sum of the two rational Selmer groups in (3). This proves the asserted simultaneous-vanishing obstruction.

No computation or unproved uniform vanishing of these groups is being assumed. The result supplies an unconditional necessary condition at the original $E,p$, with a concrete exclusion whenever the two specified groups are both zero. The general uniformity target still requires a consumer that rules out the remaining original data; faithfulness and the dimension lower bound alone do not provide that exclusion.
