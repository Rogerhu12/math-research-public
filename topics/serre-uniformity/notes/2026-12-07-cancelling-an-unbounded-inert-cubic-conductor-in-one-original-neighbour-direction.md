# Cancellation of arbitrarily large inert cubic conductor primes in one actual Eisenstein neighbour direction

Fix $\varepsilon>0$. Let $p>37$, $p\equiv23\bmod24$, and suppose a non-CM rational elliptic curve has exceptional prime $p$ with actual Cartan field $M=\mathbf Q(\sqrt{-3})$. Suppose its integral invariant is $J=a u^3$, with $a>0$ cubefree and $(a,6p)=1$. Assume
$$
 a\equiv\pm4\bmod9,\qquad v_3(J)\ge6,\qquad
 t_2=\sqrt[3]{J}\in\mathbf Z_2,\quad t_2\equiv20\bmod32 .
 \tag{1}
$$
Assume every $q\mid a$ inert in $M$ is a quadratic nonresidue modulo $p$. Put
$$ R_{\rm sp}=\prod_{\substack{q\mid a\\ q\equiv1\bmod3}}q. $$
Then $R_{\rm sp}\le p^{1-\varepsilon}$ is impossible for all sufficiently large $p$, with threshold depending only on $\varepsilon$. The inert product, $a$, $u$ and $J-1728$ have no size restrictions. In particular $a$ may be a single arbitrarily large prime $q\equiv5\bmod9$ with $(q/p)=-1$ and then $R_{\rm sp}=1$.

## 1. The same linear marking at $p$ and all inert cubic places

Take the model $E_*$ with $k=J/(J-1728)$ and equation $y^2=x^3-3kx-2k$, and the actual rational cubic twist $A_b:y^2=x^3+b^2$ of $A_1$. As in §1 of the [simultaneous marking argument](2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md), R21 and finite-field Hilbert 90 give one $\mathbf F_p$-linear marking $T$ such that
$$
 T\rho_{E_*}(g) T^{-1}=m_{\kappa(g)}\rho_{A_b}(g),\qquad
 \kappa|_{G_M}=\nu_4,\quad \kappa(c_\infty)=1,\quad
 \psi_{A_b}=\psi_1\nu_3,\quad \lambda_{\rm lin}=\psi_1\nu_3\nu_4 .
$$
The quartic discrepancy takes values in $\mu_4$; an element outside $G_M$ acts on it by inversion. $T$ has a fixed Legendre square class of Weil multiplier. For $p\equiv23\bmod24$, any correction $m_x$ with $x^{p-1}\in\mu_4$ has square determinant, since $(N x/p)=(x^{p-1})^{(p+1)/2}=1$.

This common sign is positive. Use $L=\mathbf Q_p(p^{1/12})$ as in §2 of the [local multiplier comparison](2026-12-07-fixing-the-eisenstein-symplectic-multiplier-at-the-residual-prime.md). The two curves acquire good supersingular reduction over $L$, with the same original residue field $\mathbf F_p$. The relative character $\kappa$ is trivial on $I_L$: it is tame of exponent at most four on $I_p$. A degree-one Frobenius $g$ acts by inversion and satisfies $\kappa(g^2)=1$, so multiplication by an $x$ with $x^{p-1}=\kappa(g)$ makes $T$ an actual isomorphism of $G_L$-modules. (Here and below inverting $x$ with the opposite marking convention has identical determinant sign.) Raynaud full faithfulness, $12<p-1$, gives an isomorphism of the special $p$-kernels preserving the same Weil multiplier. For a supersingular elliptic curve over $\mathbf F_p$ every automorphism of this finite group scheme has square multiplier: on its two-dimensional Dieudonné module, Frobenius is a nonzero rank-one nilpotent $\mathbf F_p$-linear operator, so matrices commuting with it have square determinant. Compare with any separable $\mathbf F_p$-isogeny between the two supersingular fibres, which exists since their Frobenius polynomials are both $X^2+p$. For each odd prime $s$ dividing its degree to an odd power, removing scalar $[s]$ factors leaves an $\mathbf F_p$-rational $s$-line, forcing $(-p/s)=(s/p)=1$. Also $(2/p)=1$. Its degree, prime to $p$ by supersingularity and separability, is consequently square modulo $p$. This proves the sign claim. The two special-fibre facts are also Freitas–Mocanu, Proposition 8.5 and Lemma 8.12 ([primary paper](https://arxiv.org/pdf/2509.04294)).

At each $q\mid a$ inert in $M$, the original inertia has order three or six. The reference $A_b$ has order three there; its cubic inertia is the cubic projection of $\lambda_{\rm lin}$ and the base $A_1$ has good reduction. Twist $E_*$ locally by a quadratic character clearing the possible scalar quadratic inertia of $\kappa$. As in §3 of the first linked note, the adjusted relative cocycle then kills $G_{\mathbf Q_q}\cap G_M$: it is unramified and trivial on the square of the outer Frobenius. A correction $m_x$ with $x^{p-1}\in\mu_4$ therefore gives an actual local isomorphism of the two defect-three torsion modules. This has sign $+1$, the same sign just computed from $T$ at $p$. By Freitas–Kraus, Theorem 1(i), this sign is $(q/p)^r(3/p)^t$, where $r=0$ exactly for equal discriminant valuations modulo three. Here $(3/p)=+1$ and $(q/p)=-1$. Thus $r=0$. A quadratic twist does not change the discriminant valuation modulo three, and at these $q$ the two valuations are $2v_q(J)$ and $4v_q(b)$. Hence, simultaneously at every such prime,
$$
                        v_q(b^2)\equiv v_q(a)\pmod3. \tag{2}
$$
[Freitas–Kraus, Memoirs AMS 277 (2022), no. 1361, §4.1](https://arxiv.org/pdf/1607.01218).

## 2. One common oriented cubic factor loses the entire inert support

Use the genuine label and one fixed CM embedding of R2034/36, so
$$
 \lambda_{\rm proj}=\delta\eta\,\kappa_m\xi,\quad
 \kappa_m=\psi_{m^{-2}}/\psi_1,\qquad
 \operatorname{cond}(\xi)\mid(2p).
$$
Here $\delta=\chi_{J-1728}|_M$, $\eta=\chi_d|_M$, $d=-1$ by (1). The displayed factorization uses only local markings and $h_M=1$; it has no upper bound on $a$. In those earlier proofs an upper bound was used to ensure $q\mid a$ is not a denominator prime. Integrality of the present $J$ guarantees this directly. Since $p\nmid a$, the full $p$-rotation has order $p+1$ by R2029/R66.

At each $q\mid a$, $q\ge5$, the two quadratic characters are trivial on cubic inertia and $\xi$ is unramified. In fact $\delta$ is unramified there, since $J-1728$ is a unit. The restriction of $\kappa_m$ is the cubic inertia of $\lambda_{\rm proj}$. To see the importance of using the same orientation, the passage from the fixed linear $\mathbf F_{p^2}$ marking to **one** faithful character of its projective Cartan is $v\mapsto\operatorname{Teich}(v^{(p-1)h})$ for a single $h$ coprime to $p+1$. The possible interchange of physical CM embeddings replaces this by its conjugate, again globally. Thus on all cubic inertia groups the ratio between its exponent and that of $\nu_3$ in the chosen CM convention is the **same** $+1$ or $-1$; $p-1$ is prime to three. Equivalently, at all these places the tame Kummer classes from $m^{-2}$ and $b^2$ are the same up to a single common inversion. This assertion follows directly by comparing the two geometric cubic twist cocycles, which are powers of the same $G_M$ character on this set. The tame Kummer inertia at a prime of $M$ above $q\ne3$ detects the exponent of a rational radicand modulo three; using either prime at a split place conjugates both sides. Therefore (2) implies that **one** $i\in\{-1,+1\}$ satisfies
$$             v_q(a m^i)=0\bmod3\qquad
                  \text{for every inert } q\mid a. \tag{3}
$$
There is no need to choose that sign explicitly. At $q\nmid6pa$ the integral $J$ has $3\mid v_q(J)$, so the tame defect has no cubic part and no new cubic conductor appears in $m$. Consequently the prime-to-$6p$ conductor of the surviving finite cubic twist is supported on a divisor of $R_{\rm sp}$. There is no Euler factor to remove at any large inert $q$ in (3): one is evaluating the $L$-function of the product character after the two cubic factors have cancelled on inertia. An unramified value at $q$ is simply part of that character.

## 3. Fixed local signs and the original nonzero packet

Since $a$ is odd, $J$ is a cube in $\mathbf Q_2$ and the finite cubic angle of the original rotation at $2$ has no cubic inertia: the three partition roots of the $3$-marking are defined over $M_2$, whereas a geometric automorphism of order three remains nontrivial on projectivized $3$-torsion ($\deg(\zeta_3-1)=3<9$). Thus $\kappa_m\xi$ has no cubic part there. This is the cancellation with the genuine $\tau_2$ of R2034 §2/R2036 A§1. For both odd indices $i=\pm1$ in (1) of R2036 the actual binary root number is $-1$, and $d=-1$ from $t_2=20\bmod32$.

At $3$ write $k=J/(J-1728)$ as above. The hypothesis $v_3J\ge6$ gives $v_3(k)\ge3$. The root $y=\sqrt{1-k}$ close to $1$ is in $\mathbf Q_3$. The Cardano class producing the two-torsion over $M_3$ is
$$ k(1+y)\sim_3 -2J/1728\sim_3-2a, $$
since $J/1728$ has valuation at least three, $1+9\mathbf Z_3$ consists of cubes, and $1728=12^3$. To check the two-torsion assertion without a field convention, take $z^3=k(1+y)$; the three roots of $x^3-3kx-2k$ are $\zeta_3^j z+\zeta_3^{-j}k/z$. Under (1), $-2a\equiv\pm1\bmod9$, and so $E_*[2]$ is rational over $M_3$. Any actual geometric inertia of order three would act nontrivially on these two-torsion points, since $\deg(\zeta_3-1)=3$ is odd. Therefore the original $p$ rotation and $\kappa_m$ have no cubic inertia there. The anticyclotomic unramified cubic character at the ramified quadratic $M_3/\mathbf Q_3$ is trivial. Hence $m$ is a cube in $M_3$ and in $\mathbf Q_3$ (the restriction of rational classes modulo cubes across a quadratic extension is injective). The ternary cubic classes $a m^{\pm1}$ are both $\pm4\bmod9$ up to cubes. The true ternary factor in the odd row is $w_3(-d^3(am^i)^4)=w_3((am^i)^4)=+1$, by the Mordell table of R2029 and R2036. The infinity, local-$p$ and binary signs in R2036 now give the odd global sign $O_i=+1$ for the index of (3), as every remaining $q$ is split in $M$.

For this one actual index the heat kernel length on each required primitive $M$-coefficient orbit is $O(pR_{\rm sp})$, and its lower bound is a fixed positive constant times $p$; the factors at $2,3$ range over the previously bounded types. All the hypotheses in the first-moment proof of R2034 §3 hold with the actual prime-to-$6p$ conductor radical $R'\mid R_{\rm sp}$, including the scalar main term and the allowed removal of Euler factors precisely at $q\mid R'$. All finite angle phases are those of the product $\psi_{a^{-2}}\kappa_m^{-r}$ with the $p$-only lift; the character on rational principal idèles is unchanged, and $a$ and $m$ are not estimated separately. The class order, primitive orbit and ray multiplicity bounds depend on the fixed slot $r$, not the cancelled conductors. Thus $R_{\rm sp}\le p^{1-\varepsilon}$ suffices for central nonvanishing on the required single CM orbit. If $i=-1$ this gives $F_1=0$ and contradicts the first neighbour coefficient; if $i=1$, it gives $F_5=F_{11}=F_{17}=0$, excluded for each genuine non-CM source by R2034 §4. This closes the stated alternative.

For each fixed $p$ in the indicated progression, the single-prime examples $a=q$ can be arbitrarily large by Dirichlet: impose $q\equiv5\bmod9$ and a nonresidue class modulo $p$. The congruence on $t_2$ can always be met by choosing $u$ modulo $32$ since every odd $2$-adic unit is a cube; $u$ can simultaneously be a multiple of $9$. These give unbounded integral noncube invariants satisfying (1) with no restriction on $q$ relative to $p$. This last existence statement concerns the rational inputs of the exclusion test and does not assert an exception in any Cartan field. The result uses no scan of residual primes.
