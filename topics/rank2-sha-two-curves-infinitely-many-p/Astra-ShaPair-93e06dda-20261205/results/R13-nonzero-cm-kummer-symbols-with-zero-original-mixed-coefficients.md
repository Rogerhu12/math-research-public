# R13 — Actual CM norms with prescribed off-diagonal Kummer symbols and zero original mixed coefficients

**Proved intermediate result.** Let $V_{Q,L}$ be the normalized rational CM norm on the single fixed norm-219 tangent curve of [this session's moving-denominator result](R11-fixed-curve-cm-norms-with-exact-moving-denominators.md), with $L=(5,5,13)$. Fix a sufficiently large good split study prime $p$, excluding the fixed divisors of $2m[F:\mathbf Q]$. There exist genuine split auxiliaries $Q$ in the original generic Gaussian ray such that for a positive-density set of second genuine auxiliaries $R$ in that ray one has
$$
 V_{Q,L}^{(R-1)/p}\not\equiv1\bmod R,\qquad
 [T_QT_R]\Theta_{E_{137},QR}=[T_QT_R]\Theta_{E_{219},QR}=0
                   \quad\text{in }\mathbf F_p .                    \tag{1}
$$
Both group factors here are of order $p$. The coefficient is that of the actual period-normalized, usual Mazur–Tate element on the rational cyclotomic quotient, including its original modular-symbol character weights. This gives a counterexample to an unconditional direct implication from the new **fixed-direction** off-diagonal symbol to nonvanishing of either original mixed coefficient. The two characteristic-zero directions do not need to be compared for this statement. It leaves open whether a different corrected formula for the original coefficient is informative.

## Registered inputs and the new assertion

The single-row statement with the rational directional representative $U_Q^{\rm dir}$, and the genuine two-prime usual-Selmer determinant calculation, were already registered by [#85 R7](../../Astra-ShaPair-053b0974-20261205/results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md), commit `f899f517b4bd0c0d65923aa7746a0c4b201cffa4`. We use that result directly. The additions here concern the **actual characteristic-zero CM norm** $V_{Q,L}$ of our [R11](R11-fixed-curve-cm-norms-with-exact-moving-denominators.md), commit `22fa18e0bfa5154478a32d330ccd3277140cbabd`, and arbitrary simultaneous Kummer vectors at finitely many rows. We do not identify $U_Q^{\rm dir}$ with $V_{Q,L}$ as rational numbers. Our own [R12](R12-off-diagonal-kummer-readings-of-two-actual-cm-norms.md), commit `97689f781461350b9221f3a00fe31345b890227d`, had compared two directions but did not yet force the original mixed coefficients to vanish.

## A finite obstruction field and a fresh ramified Kummer class

Write $V_d=E_d[p]$, $t_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$. The absolutely simple nonisomorphic $V_d$'s and prime-to-$p$ joint division field $J$ are as in [#52 R36, §1](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md). Choose all usual residual Selmer cocycles $x_{d,i}$ and the normalized cochains $b_{d,ij}$ with $d b_{ij}=x_i\cup x_j$ of that result. They factor through a fixed finite Galois quotient. The choices at this point depend on $p$, before choosing $Q$. Let $S_0$ contain all ramification of this quotient, $J$, the two curve conductors, $p$, the fixed old ray data, and the support of the rational leading-constant corrections $N_{F/\mathbf Q}c_y$. The [original simultaneous Gaussian ray](../../Astra-ShaPair-371d49f5-20261204/results/R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md) and its [generic toric conditions](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md) specifying $z,\chi_d$, primary and dyadic conditions can be imposed in a finite Galois field $J_0\supset J$ of degree prime to $p$. Indeed the ray modulus has fixed old part (which can be made stable under conjugation) and first power of the split prime $p$; over $\mathbf Q(i)$ its varying local contribution divides $(p-1)^2$. The class number is one. Composing both conjugate ray fields and $J$ preserves prime-to-$p$ degree for all sufficiently large $p$. Include every ramified prime in $S_0$. This construction only imposes the original generic ray for the second auxiliary; extra higher-depth ramification is unnecessary.

Use the actual CM moving-denominator theorem with this $p$. Choose a pair $Q,P$ from arbitrarily large boxes with $Q,P\notin S_0$, $P\ne Q$, and
$$
                     v_P(V_{Q,L})=-2m[F:\mathbf Q]\not\equiv0\bmod p .
 \tag{2}
$$
The original generic ray at $Q$ has $Q=1\bmod p$ and a primary Gaussian generator with components $z,z^{-1}$ modulo $p$, $z\ne\pm1$. As $Q$ splits in the Gaussian field, the two residual eigenvalues for either $E_d$ are $z,z^{-1}$ up to their common quadratic-twist sign and the choice of CM convention. The source R31 fixes the unit ambiguity by its primary generator. In particular neither eigenspace has eigenvalue 1. This same property holds for the $R$'s constructed below.

Set $S_1=S_0\cup\{Q\}$,
$$
       F_1=\mathbf Q(\mu_p,\ s^{1/p}:s\in S_1),
$$
where $s$ ranges over rational primes. Choose an actual Frobenius $g_{\rm old}$ of $Q$ in $J_0$; it fixes $\mu_p$ and splits the Gaussian prime as prescribed. Since $F_1/\mathbf Q(\mu_p)$ is a $p$-extension and $J_0/\mathbf Q$ is of prime-to-$p$ degree, their intersection is $\mathbf Q(\mu_p)$. Hence there is $g$ fixing $F_1$ and restricting to $g_{\rm old}$ on $J_0$.

The joint image of the $x_{d,i}$ on $G_{J_0F_1}$ is still $W_0=\bigoplus_d V_d^{t_d}$. Indeed it is already this on $G_J$ by R36 §1, and adjoining the prime-to-$p$-degree $J_0/J$ does not shrink it. The abelian extension $J_0F_1/J_0$ has only one-dimensional cyclotomic composition factors under $\operatorname{Gal}(J_0/\mathbf Q)$, whereas all simple factors in $W_0$ have dimension two. The common quotient is therefore zero. Multiplying $g$ by an element of $G_{J_0F_1}$, prescribe $x_{d,i}(g)=0$ for both colors. The precise commutator of R36 §2, for $h,k\in G_{J_0F_1}$, gives
$$
 b_{ij}([h,k])=-e_p(x_i(h),x_j(k))-e_p(x_j(h),x_i(k)).
$$
These commutators leave all $x$'s zero on the multiplying element, fix $J_0F_1$, and realize arbitrary symmetric central corrections independently for the two colors; use full image $W_0$, nondegeneracy of the Weil pairing, and $p\ne2$. Since $b_{ij}(g)=b_{ji}(g)$ at the present $g$, take the corrections to arrange
$$
                         x_{d,i}(g)=b_{d,ij}(g)=0 .                 \tag{3}
$$
Only the initial Frobenius choice has changed from R36's inert proof. Here the old quotient has the prescribed split Gaussian Frobenius with neither endpoint representation having a 1-eigenvalue. The central correction formula uses no inertness.

Let $H$ be the compositum of $J_0F_1$ and the fixed finite quotient fields of all $x,b$. It is unramified at $P$ by construction: $F_1$ is unramified outside $S_1$, and the cochain fields were chosen before $P$. Put $D=\mathbf Q(\mu_p,V_{Q,L}^{1/p})$. By (2), $D/\mathbf Q(\mu_p)$ is cyclic of degree $p$ and ramified above $P$, since the valuation there is a $p$-unit modulo $p$. Thus
$$
                            D\cap H=\mathbf Q(\mu_p).
$$
Extend $g|_H$ to $HD$ with any prescribed nontrivial restriction to $D/\mathbf Q(\mu_p)$. Chebotarev supplies positive-density rational primes $R$ in its conjugacy class; select a prime of $HD$ above $R$ with this particular Frobenius. Condition (3) holds in the indicated local choices, all $s\in S_1$ are $p$-th powers modulo $R$, and $R$ has the same old Gaussian data up to the permitted choice of place. The first assertion of (1) follows. In particular all the fixed norm corrections are $p$-th powers at $R$. Hence the nonzero symbol also detects an actual field norm of $A_{Q,L}$, and some place over $R$ has nontrivial local $p$-power class of $A_{Q,L}$. No class-group hypothesis enters this construction.

## Applying the registered genuine two-prime Selmer calculation

We apply #85 R7, sections “Choosing the second auxiliary” and “The actual two-prime determinant”, to these actual $Q,R$. Its required conditions have just been constructed: the old generic Gaussian Frobenius is nonanomalous for both curves, all $x_{d,i}(g)$ and $b_{d,ij}(g)$ vanish, and every prime in $S_1$ is a $p$-th power modulo $R$. In particular the degree-$p$ cyclotomic character $\chi_R$ is zero at $Q$ as well as at the fixed bad places and $p$. That is stronger than the conditions used there.

For precision, the conclusion of the cited calculation is about
$$
 A=\mathbf Z_p[C_p\times C_p],\qquad
 X(M)=\operatorname{Sel}_{p^\infty}(E/M)^\vee,
$$
where $M$ is the compositum of the degree-$p$ cyclotomic fields of conductors $Q,R$. It is not a ground-field Fitting containment alone. The actual compact usual Selmer complex has a minimal two-term presentation $\mathcal D:A^t\to A^t$ with $t=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge2$ and entries in $(p,I)$. Its linear part modulo $p$ is $uB_Q+vB_R$, with $u=g_Q-1,v=g_R-1$. The vanishing cochain obstruction gives $B_R=0$ for each original curve. This uses the usual Kummer local conditions: local cohomology at $Q,R$ vanishes by nonanomalous Frobenius, the fixed bad local terms vanish outside fixed exceptions, and the ordinary nonanomalous formal line at $p$ agrees with Kummer over the unramified $p$-extension. The published proof supplies perfectness and derived base change over the possibly singular two-variable group ring.

If $t>2$, $\det\mathcal D$ is zero modulo $(p,I^3)$; if $t=2$, it is $u^2\det B_Q$ there. Every multiple of this determinant has zero $uv$ coefficient. The exact full-conductor comparison in #85 R7 identifies the actual period-normalized $\Theta_{E,QR}$ with a generator of $\operatorname{Fitt}_A X(M)$. Containment would already suffice. Equivalently one may use [#85 R2](../../Astra-ShaPair-053b0974-20261205/results/R2-original-squarefree-fitting.md), commit `728b41277c28965abe849a5cd923197c4de4bd74`: its integral imprimitive difference from $G_{QR}^{-1}\Theta_{E,QR}$ contains a group norm at $Q$ or $R$. On these order-$p$ quotients the norms are $u^{p-1},v^{p-1}$ modulo $p$, hence vanish modulo $I^3$ for $p\ge5$; the Gauss factor is a unit. Such a unit cannot create a mixed term from the sole possible quadratic term $u^2$. The coefficient is the original modular-symbol sum with the two original once-occurring weights $\kappa_Q(a)\kappa_R(a)$. Thus both equalities in (1) follow.

The local-duality and perfectness inputs in the registered proof are Adam Morgan and Alexander Smith, *The Cassels–Tate pairing for finite Galois modules*, arXiv:2103.08530v3 (2023), Definition 3.2 and Proposition 3.5; Jan Nekovář, *Selmer complexes*, Astérisque 310 (2006), Proposition 4.2.9 and §§6.3–6.4, 9.7; and Takenori Kataoka, *Fitting Ideals in Two-variable Equivariant Iwasawa Theory and an Application to CM Elliptic Curves*, Tokyo Journal of Mathematics 45 (2022), 237–261, Theorem 1.4. See the [Morgan–Smith text](https://arxiv.org/abs/2103.08530v3), [Nekovář text](https://numdam.org/item/AST_2006__310__R1_0.pdf), and [Kataoka text](https://arxiv.org/pdf/2008.02967).

Fresh ramification at $P$ makes the nonzero norm reading compatible with the zero genuine Selmer obstruction at $R$. This does not exclude a formula with further $R$-dependent correction terms; any such formula must cancel this specified nonzero fixed-direction reading on the actual auxiliaries.

## Arbitrary simultaneous readings at finitely many rows

For any positive integer $h$, a single set of $h$ distinct genuine auxiliaries $Q_1,\ldots,Q_h$ can be chosen so that **every** vector $a=(a_1,\ldots,a_h)\in\mathbf F_p^h$, including zero, occurs on a positive-density set of second auxiliaries $R$, while $[T_{Q_i}T_R]\Theta_{E_d,Q_iR}=0$ for both curves and every $i$. Fix $p$, the cochain fields, and $S_0$ before selecting the rows. Apply R11 inductively in successively larger boxes, taking the entire next box past the supports of all earlier $V_{Q_j,L}$, their witnesses $P_j$, all $Q_j$, and $S_0$. This gives distinct pairs $(Q_i,P_i)$ with $v_{P_i}(V_{Q_i,L})=-2m[F:\mathbf Q]$, $v_{P_i}(V_{Q_j,L})=0$ for $j<i$, and all $P_i$ distinct from every $Q_j$. Construct the same $H$ as above using $S_1=S_0\cup\{Q_1,\ldots,Q_h\}$. It is unramified at each $P_i$. For the old split Frobenius one may use the ray data of $Q_1$; the same $R$-direction calculation works with every $Q_i$, since each $Q_i$ is nonanomalous and $\chi_R$ is zero there.

Put $K_0=\mathbf Q(\mu_p)$, $v_i=V_{Q_i,L}$ and $D_h=K_0(v_1^{1/p},\ldots,v_h^{1/p})$. Given a nonzero $b\in\mathbf F_p^h$, choose integral representatives and let $j$ be the last index with $b_j\ne0$, taking the later representatives zero. At each place over $P_j$ the valuation of $\prod_i v_i^{b_i}$ is $b_jv_{P_j}(v_j)\ne0\bmod p$; $K_0/\mathbf Q$ is unramified there. Thus the $v_i$ are independent Kummer classes over $K_0$ and every degree-$p$ subfield of $D_h/K_0$, given by one of their nonzero Kummer lines, ramifies at a witness $P_j$. Any nontrivial intermediate field of this elementary abelian extension contains a degree-$p$ subfield. Since $H$ is unramified at all these witnesses, $D_h\cap H=K_0$.

Fix a single $\zeta_p\in K_0$. The Kummer pairing now permits extending the zero-obstruction $g|_H$ by the automorphism of $D_h/K_0$ sending $v_i^{1/p}$ to $\zeta_p^{a_i}v_i^{1/p}$ for every $i$. Chebotarev gives a positive-density conjugacy class of rational $R$; omit the finitely many $R$ in the supports and choose one prime of $HD_h$ above each $R$ with that exact Frobenius. Its restriction to $K_0$ gives a **single** reduction $\zeta_p\mapsto\bar\zeta_p\in\mathbf F_R$, for which $v_i^{(R-1)/p}\bmod R=\bar\zeta_p^{a_i}$ simultaneously. Without the chosen identification, the exponent vector is defined up to a common nonzero scalar. Equation (3) remains true for this same $R$. Applying the usual auxiliary complex and imprimitive comparison above at each $Q_iR$ proves the simultaneous vanishing claimed in the first paragraph.
