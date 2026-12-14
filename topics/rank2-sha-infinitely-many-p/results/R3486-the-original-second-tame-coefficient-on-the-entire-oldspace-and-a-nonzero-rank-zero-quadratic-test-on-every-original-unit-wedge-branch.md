# R3486 — The original second tame coefficient on the entire oldspace and a nonzero rank-zero quadratic test on every original unit-wedge branch

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-second-tame-coefficient-on-the-entire-oldspace-and-a-nonzero-rank-zero-quadratic-test-on-every-original-unit-wedge-branch.md)。以下保留全部证明正文。

# The original second tame coefficient on the entire oldspace and a nonzero rank-zero quadratic test on every original unit-wedge branch

Put $E:y^2=x^3+225$ and $R:y^2=x^3+5625$. Their primitive weight-two forms are $f$ and $k$. The established inputs are $\operatorname{ord}_{s=1}L(f,s)=2$ and $L(k,1)\ne0$. Use the integral even modular symbols of the respective curves, with a fixed rational clearing factor if needed. Write $\Theta_Q(h)$ for the resulting original cusp table of an oldform $h$, using its source curve's normalization, and $H_q(h;j)$ for the coefficient of $X^2$ after $[x]\mapsto(1+X)^{j(x)}$ at a prime $q$, computed modulo $(M,X^3)$ for an odd $M\mid q-1$ and a surjective $j:(\mathbf Z/q)^\times\to\mathbf Z/M$. All assertions involving integrality exclude fixed denominator primes. We use $T_d h(z)=d h(dz)$ for a **degeneracy map**, and write $a_q(h)$ only for the eigenvalue of the usual good Hecke operator.

There are two different fixed-level conclusions.

1. Every rational cusp form $h$ in the entire $f$-oldspace at a fixed level $L$ satisfies, simultaneously for all $q\nmid L$ and all such $M$,
$$
 H_q(h;j)=\frac{L''(h,1)}{L''(f,1)}\,H_q(f;j).
 \tag{1}
$$
The quotient is a fixed rational number. At the square of any fixed good prime $t$ there is an actual form of the same good Hecke system and the same Fricke sign for which every one of these second coefficients vanishes, while its genuine two-prime table and its highest Euler primitive have maximal tensor rank at every sufficiently large secondary prime. This particular form has central analytic order exactly four.

2. Fix distinct primes $t_1,\ldots,t_b$ of good reduction for both curves, and a rational polynomial $A(Y_1,\ldots,Y_b)$ whose constant and linear Taylor terms at $\boldsymbol 1$ vanish. Put $h=A(T_{t_1},\ldots,T_{t_b})k$, and let $Q_A$ be the rational quadratic term in $A(\exp z_1,\ldots,\exp z_b)$ at $\boldsymbol z=0$. If $L''(h,1)\ne0$, then at **every** sufficiently large split study prime $p$ and every $M=p^a$ the native second coefficient $H_q(h;j)$ is a unit on a positive-density subfamily of **each attainable original identity-Frobenius branch with a specified unit wedge of the two points of $E$**. In suitable Frobenius markings the entire distribution on a distinguished subfamily is
$$
                      -3\,\Theta_1(k)\,Q_A(x_1,\ldots,x_b),
       \qquad (x_1,\ldots,x_b)\text{ uniform in }(\mathbf Z/M)^b.
 \tag{2}
$$
On that same subfamily the original $E$ scalar still multiplies the specified fixed wedge squared. Formula (2) is an independent nonzero quadratic test at precisely those primes. Its good Hecke system is that of $R$.

## Fixed-level comparison and a genuine maximal-rank example

Direct change of variable in the integral from the infinite cusp to $a/Q$ shows, for $(d,Q)=1$,
$$
            \Theta_Q(T_d f)=[d]^{-1}\Theta_Q(f),\qquad
            L(T_d f,s)=d^{1-s}L(f,s).
 \tag{3}
$$
The bracket is the actual multiplicative residue of $d$ at the conductor. If $h=\sum_d b_d T_d f$, the two multipliers are $\sum b_d[d]^{-1}$ and $\sum b_d d^{1-s}$. The original $\Theta_q(f)$ has zero augmentation by the good Hecke norm and $L(f,1)=0$. Its first coefficient modulo $M$ is also zero. In fact the even Fricke involution $x\mapsto-1/(Nx)$ replaces $j(x)$ by $j(-1/N)-j(x)$, so twice the first coefficient vanishes. In the truncated ring the multiplier in (3) therefore acts on the second coefficient by its constant $\sum b_d$. The ordinary second derivative at 1 has the very same multiplier because $L(f,s)$ has a double zero. This proves (1).

The Atkin–Lehner–Li oldform decomposition and multiplicity one identify the away-from-$L$ eigenspace of $f$ in $S_2(\Gamma_1(L))$ with the span of $T_d f$, $d\mid L/N$. Rationality of $h$ gives rational $b_d$ by the triangular $q$-expansions, and for a fixed choice of $h$ there is just one fixed denominator. Thus (1) applies also after taking the fixed-level $f$-isotypic projection of a rational form made from finitely many integer dilations and rational translations. If a correspondence is originally defined with a different cusp width, this application concerns its actual form on $\Gamma_1(L)$ after descent or trace. See Wen-Ch'ing Winnie Li, [Newforms and functional equations](https://pure.psu.edu/en/publications/newforms-and-functional-equations/), Math. Ann. 212 (1975), 285–315.

Take $h=(1-T_t)^2 f$. At level $Nt^2$, full Fricke interchanges $T_d f$ with $w_N(f)T_{t^2/d}f$ for $d=1,t,t^2$, by the weight-two slash formula. Hence $h$ has the same Fricke sign as $f$; its good eigenvalues outside $Nt$ are unchanged. Its central order is exactly four by $(1-t^{1-s})^2 L(f,s)$. At every conductor prime to $t$, its actual table is $(1-[t]^{-1})^2\Theta_Q(f)$.

Fix any good $q>3$ prime to $t$. At the secondary prime $l$ the nonprincipal mixed Fourier rows of the [complete two-prime rank theorem](../notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md) acquire the factor $(1-\chi(t)\psi(t))^2$, and the trivial old row acquires $(1-\psi(t))^2$. In that proof choose the finitely many fixed test integers $n_c$ to be split primes away from $qt$, one in every nonzero class $c\bmod q$. The extra two powers $\psi(t)$ and $\psi(t^2)$ have zero limiting first moment by formula (3) of that proof, because $t\nmid n_c$; the same holds with the old Euler shifts by $q,q^2$. Thus both parity blocks retain exactly the same limiting character rows. The column-$1$ face has size $O_q(\sqrt l)$ and contributes $O_q(l^{-1/2})$ after the same inverse Gauss averaging. The row-$1$ face still gives a constant tested row, removed by the nonprincipal old Fourier projections. Both arguments apply to the integrally normalized true modular symbol of $h$. Consequently the raw rank is $q-1$ and the highest Euler-primitive rank is $q-2$ for every sufficiently large $l$. Its small integral minor bound persists with $C_{E,t}$ in place of $C_E$. Ordinary Manin identities, Fricke, good Hecke identities and these maximal ranks all hold for this one genuine oldform whose native quadratic is identically zero. The fixed-level analytic derivative in (1) identifies exactly its vanished multiplier.

## The actual rank-zero Hessian

Write $A(Y)=\sum_e b_eY^e$ in multi-index notation. Under the stated two vanishing conditions,
$$
                  Q_A(x)=\tfrac12\sum_e b_e(e\cdot x)^2 .
 \tag{4}
$$
Applying (3) with $k$ yields an exact formula on every good $q$ coprime to the fixed $t_i$:
$$
  H_q(h;j)=(a_q(k)-2)\Theta_1(k)\,
                           Q_A\big(j(t_1),\ldots,j(t_b)\big).
 \tag{5}
$$
Indeed the old multiplier becomes $\sum b_e(1+X)^{-e\cdot x}$. Its constant and linear coefficients vanish. Its quadratic coefficient is (4), since $\sum b_e(e\cdot x)=0$. The remaining coefficient of $\Theta_q(k)$ is its augmentation, namely $(a_q(k)-2)\Theta_1(k)$ by the genuine Hecke norm. On the archimedean side,
$$
 L''(h,1)=2L(k,1)\,Q_A(\log t_1,\ldots,\log t_b).
 \tag{6}
$$
In particular the hypothesis $L''(h,1)\ne0$ forces $Q_A$ to be a nonzero rational quadratic polynomial. This implication needs no independence conjecture for products of logarithms. For instance $A=(1-Y_1)^2$ gives $Q_A(x)=x_1^2$ and satisfies (6).

## Independence at the original unit wedge

Let $K=\mathbf Q(\sqrt{-3})$. Fix a sufficiently large good split $p$, $M=p^a$, and the two original rational points $P_1,P_2$ of $E$. Write
$$
 B=K(E[M]),\qquad D=B(M^{-1}P_1,M^{-1}P_2),\qquad C=K(\sqrt[3]5).
$$
Including one lift of each point suffices because all the torsion is in $B$. Over $K$ the action on $E[M]$ lands in $(\mathcal O_K/M)^\times$. Inertia at one prime above $p$ acts through the full $(\mathbf Z/M)^\times$ on its connected ordinary line and trivially on the other, étale line. The full image on the connected line follows because the determinant is cyclotomic, has full inertia image over $K_\pi=\mathbf Q_p$, and the other character is unramified. The CM idempotents split these lines integrally. At the conjugate prime their roles reverse. These inertia groups generate the entire split Cartan, so $B/K$ has no nontrivial subextension unramified at both primes above $p$. The cyclic cubic $C/K$ is unramified there and nontrivial by the valuation at $5$. Thus $B\cap C=K$. The translation group of $D/B$ is a $p$-group, so $D\cap C=K$ as well.

Now $D C/K$ is unramified above each $t_i$. Indeed the $t_i$ are good and different from $p$, and the fibers of $[M]$ at integral sections of the proper good elliptic scheme are finite étale. The cubic extension only ramifies over $3,5$. Over $B$, adjoining all $\sqrt[M]{t_i}$ gives the full group $(\mathbf Z/M)^b$, and this Kummer extension is linearly disjoint from $DC$ over $B$. To see both claims, use inertia at a prime above $t_i$. The base there is unramified over $K$, the radicand $t_i$ has valuation one, and all the other radicals and $DC$ are unramified there. Over a maximal unramified extension, adjoining its $M$-th root has degree $M$ and the other roots of units already exist. Thus inertia contributes the full $i$-th coordinate, trivial on every other coordinate and on $DC$. These inertia subgroups generate all the indicated Kummer coordinates.

Prescribe an attainable Frobenius in $D/K$ which is the identity on $B$ and gives the specified original Kummer matrix $V$ with unit determinant. The previous disjointness permits any one of the two nonidentity cubic elements on $C$ and, simultaneously, arbitrary coordinates on the $t_i$-radicals. Chebotarev gives a positive density of degree-one primes of $K$ with the prescribed Frobenius up to conjugacy, hence positive density of underlying rational split primes. On choosing Frobenius markings, each vector occurs equally often among lifts of the specified element. With a fixed primitive $\zeta_M$ and a compatible prime, normalize $j$ by $u^{(q-1)/M}=\zeta_M^{j(u)}\bmod q$. The Kummer ratios of the prescribed Frobenius give precisely $j(t_i)=x_i$. This distribution is stated with markings. The property of being a unit descends to the underlying rational primes, since changing an index multiplies a quadratic coefficient by a unit when the two lower coefficients vanish.

The isomorphism from $E$ to $R$ scales coordinates by $(v^2,v^3)$ with $v=\sqrt[3]5$; indeed $v^6=25$. On the marked primes the action on $E[M]$ is identity, whereas on $R[M]$ it is a nonidentity cube-root CM unit, of trace $-1$. It follows that $a_q(k)-2=-3\bmod M$. This proves (2) at every depth. For large $p$ a nonzero $Q_A$ remains a nonzero quadratic polynomial and has a nonzero value over $\mathbf F_p$, as its degree is less than $p$. Since $\Theta_1(k)$ is a fixed nonzero rational number, these residues and all their lifts give actual unit readings. The conditional proportion in (2) is exactly $1-p^{-b}\#\{x\in\mathbf F_p^b:Q_A(x)=0\}$; for $(1-Y_1)^2$ it is $1-1/p$.

On the same Frobenius markings the original coefficient is $c_p\det(V)^2\bmod M$ by the [original CM symbol and squared Weil pairings](R3309-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md). In particular adding a fixed rationally normalized $E$-old symbol to the reference symbol translates (2) by precisely the scalar in (1) times this fixed original coefficient. The reference fluctuation in (2) is present even when this shift is zero. An independent determination of that shift at infinitely many study primes remains necessary for the original primary-group assertion.
