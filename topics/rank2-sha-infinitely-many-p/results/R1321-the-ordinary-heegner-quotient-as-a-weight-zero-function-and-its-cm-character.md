# R1321 — 普通 Heegner 商的零权函数与 CM 特征

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-ordinary-heegner-quotient-as-a-weight-zero-function-and-its-cm-character.md)。以下保留全部证明正文。

# The ordinary Heegner quotient as a weight-zero function, its CM types and its logarithmic support

Let $K=\mathbf Q(\sqrt{-3})$, $D=K(s_0)$ with $s_0^3=3$, and $\eta(g)=g(s_0)/s_0$. Write $A:y^2=x^3-72$, $B:y^2=x^3-8$, and $E:y^2=x^3-648$. The latter is rationally $3$-isogenous to the rank-two curve $E_{24}$. Use the two modular parametrizations of [the original Heegner comparison](R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). Their automorphic representations are $\pi_B,\pi_E$ and their old torus eigencharacters are $\xi_B=\eta,\xi_E=\eta^{-1}$. The cubic isomorphisms transport both targets to $A$ over $D$ and cancel the old Galois characters in the point comparison. The two good Hecke systems remain distinct. Both maps have nonzero pullbacks on the component containing the Heegner disk as in the [all-weight independence result](R1300-two-fixed-split-heegner-traces-and-independence-of-all-exponential-polynomial-multipliers.md).

Pass to a common principal fine tame level $N$ supporting the entire original projections. Include all components where needed. Let $f_i$ be the weight-two cusp form corresponding by Kodaira–Spencer to the pullback of the chosen invariant differential from $A$. Its old test vector and algebraic normalization are fixed. At sufficiently large split $p$ choose the same CM embedding, original marked canonical lift $x$ and Igusa frames as in [the ordinary two-map comparison](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md).

## Descent of the complete logarithmic moment

For a continuous multiplier $a:\mathbf Z_p\to\mathcal O$ let $\mathcal T_a f$ denote its action on Katz modular functions. At a Tate cusp the action multiplies the coefficient of $q^v$ by $a(v)$, including fractional exponents of denominator prime to $p$. On a framed Serre–Tate disk it applies the same multiplier to the Amice measure of the scalar form. This follows from the multiplicative translation on the disk and its Fourier transform. Inverting the Serre–Tate parameter changes $v$ to $-v$; the two odd multipliers below then each get the same sign.

[Howe, *A unipotent circle action on p-adic modular forms*, §§5, 6 and Theorem 7.1.1](https://www.ams.org/btran/2020-07-06/S2330-0000-2020-00052-1/S2330-0000-2020-00052-1.pdf).

On $\mathbf Z_p^\times$ write $\langle v\rangle=v/\omega(v)$; extend the following multipliers by zero on $p\mathbf Z_p$. Put
$$
 V_i=\mathcal T_{v^{-1}}f_i,\qquad
 L_i=\mathcal T_{v^{-1}\log_p\langle v\rangle}f_i,\qquad
 W_i(s)=\mathcal T_{v^{-1}\langle v\rangle^s}f_i,\quad s\in\mathbf Z_p .
 \tag{1}
$$
The uniformly convergent exponential of $s\log_p\langle v\rangle$ gives $W_i(0)=V_i$, $W'_i(0)=L_i$ in the space of Katz functions. For positive integers $m$ divisible by $p-1$, $W_i(m)=\theta^{m-1}f_i^{[p]}$ with the entire $p$-depletion and $\theta=q\,d/dq$. This function has weight $2m$ in the convention in which a classical weight $k$ transforms by $u^k$. By continuity at all $s$, the Igusa diamond on $W_i(s)$ is $\langle u\rangle^{2s}$, since the indicated $m$ form a dense subset of $\mathbf Z_p$. In the inverse convention all the diamond exponents change sign.

We obtain on the ordinary modular curve two functions
$$
 J_p=V_E L_B-V_B L_E,\qquad
 D_p=J_p/V_E^2
   =\left.\frac{\partial}{\partial s}\frac{W_B(s)}{W_E(s)}\right|_{s=0}.
 \tag{2}
$$
Indeed $J_p$ is the linear coefficient of $W_B(\varepsilon)W_E(-\varepsilon)$ over the dual numbers, whose two diamond factors multiply to one. Equivalently, translations of $L_i$ add $2\log_p\langle u\rangle V_i$ with the same convention for both slots. Consequently $J_p$ is invariant under the *entire* Igusa group; descent along the Igusa torsor gives an ordinary weight-zero function, integral up to the original fixed denominators. $D_p$ is defined wherever $V_E\ne0$, and is meromorphic on each component under discussion. This is descent on the ordinary locus; it supplies no bound on poles or extension across the supersingular locus.

At the original canonical lift, $V_i(x)$ and $L_i(x)$ are respectively the $v^{-1}$ and $v^{-1}\log_p\langle v\rangle$ moments of the genuine measure of the projected map, restricted to $\mathbf Z_p^\times$. In detail, the primitive whose average on the $p$ translates is zero is the original elliptic logarithm $g_i(q)$ minus $p^{-1}\sum_{\epsilon\in\mu_p}g_i(\epsilon q)$. Its logarithmic derivative is the unit part of the entire original measure, so it equals $V_i$. The full vertical neighbor formula at the center is
$$
 V_i(x)=(1-w_i\alpha_i/p)(1-w_i/\alpha_i)\log_A P_i .
$$
Here $w_i$ is the oriented old horizontal value and $\alpha_i$ is the ordinary unit root of $i$. $P_B=0$ in the point lattice and $P_E$ is a fixed nonzero multiple of $(6,12)$. Both Euler factors are nonzero by their complex absolute values. Thus $V_B(x)=0$, $V_E(x)\ne0$ also at the allowed anomalous primes. The bounded Mellin comparison of the two actual old projections uses the multiplier $(1+t)^{\log_p\langle v\rangle/\log_p\langle b\rangle}$ for a principal-unit generator $\langle b\rangle$. In that variable it gives exactly
$$
 J_p(x)=V_E(x)L_B(x),\qquad
 D_p(x)=\log_p\langle b\rangle\, F'_p(0).
 \tag{3}
$$
A common inverse-variable or unit-power convention contributes its nonzero derivative. Infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ forces (3) to vanish. In particular infinitely many different split primes with nonzero $D_p(x)$ would solve the fixed-curve problem.

## The Hecke deformation and its CM characters

The prime-to-level geometric Hecke operator acts by
$$
 T_\ell W_i(s)=(a_\ell(i)/\ell)\langle\ell\rangle^s W_i(s).
 \tag{4}
$$
For the later arguments one can restrict to $\ell\equiv1\bmod N$, when $T_\ell$ preserves the connected component and the tame cusp marking used in the Fourier formula. At the dense weights $m$ above the two terms of $T_\ell$ use the coefficients at $\ell n,n/\ell$ with second factor $\ell^{2m-1}$. Substitution of the multiplier $(n/w)^{m-1}$ at a cusp of width $w$ gives $\ell^{m-1}$ times the weight-two Hecke equation, including the unchanged unit cutoff. For a general good $\ell$, the tame diamond or translated cusp in the second term occurs on both sides and commutes with this multiplier. The Fourier principle and continuity give (4). In particular $T_\ell V_i=(a_\ell(i)/\ell)V_i$, while $T_\ell L_i=(a_\ell(i)/\ell)(L_i+\log_p\ell\,V_i)$. The use of a common geometric Hecke operator is essential: fixing a classical weight-zero Fourier formula before differentiating would discard the change of the diamond weight in the second term.

In the arithmetic Frobenius convention write $N_p=\chi_{\rm cyc}$ and $V_p i$ for the rational Tate representation of the curve. The traces in (4) at $s=\varepsilon$ are realized by
$$
 (V_p i)N_p^{-1}(1+\varepsilon\log_p N_p).
 \tag{5}
$$
Its determinant over the dual numbers, after removing its ordinary character, is the self-extension with cocycle $2\log_p N_p$. Its Sen operator is a nonzero nilpotent Jordan block: on an open cyclotomic subgroup the matrix is $1+2\log_p N_p(\gamma)e_{12}$ and its cyclotomic logarithmic derivative is $2e_{12}$. A Hodge–Tate representation has semisimple Sen operator. The underlying rational determinant over the dual numbers is a quotient of the rational exterior square, so (5) cannot itself be Hodge–Tate as a rational representation. The obstruction also applies to a dual-number representation of the same rank with these good Frobenius traces, since density determines its trace and $(\operatorname{tr}(g)^2-\operatorname{tr}(g^2))/2$ determines its determinant. Restriction to the finite cyclotomic field trivializing the tame level would already suffice. The two **opposite** infinitesimal twists cancel on the diagonal Galois group when their representations are tensored. The single-slot obstruction therefore does not apply to the complete two-slot expression.

On $G_K$ let $\psi_E=\psi$, $\psi_A=\psi\eta$, $\psi_B=\psi\eta^2$, and $\bar\psi=N_p/\psi$ using the geometric orientation of the original comparison. Each Tate representation restricted to $G_K$ has the listed character and its conjugate. After coefficient extension the induced representations over $\mathbf Q$ are therefore
$$
 V_pB\otimes V_pE\,N_p^{-2}
   \simeq \operatorname{Ind}(\psi_A^2/N_p^2)
      \oplus\operatorname{Ind}(\eta^2/N_p),\qquad
 \operatorname{Hom}(V_pE,V_pB)
   \simeq\operatorname{Ind}(\eta^2)\oplus\operatorname{Ind}(\psi_A^2/N_p).
 \tag{6}
$$
Each induction is from $G_K$. Indeed the equal-embedding products give $\psi_A^2$ and its conjugate; the opposite-embedding products give $N_p\eta^{\pm1}$. In the dual convention $H^1_{\rm et}(B)\otimes H^1_{\rm et}(E)(2)$ is the dual of the tensor displayed in (6), whose Artin summand becomes $(\operatorname{Ind}\eta)(1)$. The finite Hom constituent instead comes from the *equal*-embedding quotient $\psi_B/\psi_E$. The isomorphism $E\to B$ over $D$ given by $(x,y)\mapsto(x/s_0^4,y/s_0^6)$ pulls $\omega_B$ back to $s_0^2\omega_E$. This exhibits the cubic character independently of $p$.

For the actual two test forms one can check the slots directly. Apply CM target endomorphisms $[u_B],[u_E]$ separately to the maps. Each $V_i,L_i$ is multiplied by $\iota(u_i)$ in the *same* embedding, since the source operations are linear and both maps use the holomorphic invariant differential. Thus $J_p$ transforms by $\iota(u_B)\iota(u_E)$, with eigenvalue $\iota(\zeta_3)^2$ for simultaneously multiplying both by $\zeta_3$. Both mixed Artin product lines have simultaneous eigenvalue one. A direct equivariant projection of this bilinear test to the mixed Artin constituent is zero. Its old torus character is $\xi_B\xi_E=1$. On its domain $D_p$ instead scales by $\iota(u_B)/\iota(u_E)$ and its old torus character is $\xi_B/\xi_E=\eta^2$ (simultaneously invert old characters in the inverse convention). It has the same target scaling as the finite Hom line in (6). This transformation law alone is not a realization of the meromorphic quotient as a Kummer class.

For comparison the Beilinson–Flach syntomic regulator of Bertolini–Darmon–Rotger, Theorem 4.2 and (53), tests one holomorphic vector and one unit-root vector after an ordinary projection, and uses a modular unit on the diagonal of the self-product. That formula does not identify the quotient of the two same-embedding primitives at the fixed Heegner point in (3). The projected unit line of the cubic field, with nonzero logarithm, is explicit in [the ordered tame boundary](R1282-the-complete-ordered-cubic-tame-boundary-and-its-actual-weight-one-tangent.md). A comparison would have to give the value at $x$, including the reference period and the change from the Hom line to the required Tate twist.

[Bertolini–Darmon–Rotger, *Beilinson–Flach elements and Euler systems I*, Theorem 4.2](https://web.mat.upc.edu/victor.rotger/docs/BDR1.pdf).

## A fixed nonzero cusp term

Fix a cusp of the component above and write $f_i=\sum_{r\ge1} b_{i,r}Q^r$, $Q=q^{1/w}$. Its coefficients lie in a fixed number field. Both forms are nonzero and are not proportional on this component: the suitable good primes preserving it have distinct eigenvalues, as proved below. The full Fourier formula for (2) is
$$
 [Q^n]J_p=w^2\sum_{\substack{r+s=n\\p\nmid rs}}
                 \frac{b_{B,r}b_{E,s}}{rs}\log_p(r/s).
 \tag{7}
$$
If the first nonzero exponents of $E,B$ are respectively $r,s$ and are distinct, the first term of (7) has degree $r+s$ and coefficient
$$
  \frac{w^2 b_{E,r}b_{B,s}}{rs}\log_p(s/r).                        \tag{8}
$$
If the two leading exponents agree, replace $B$ **in (7) only** by $f_B-cf_E$ with $c$ the ratio of the leading nonzero coefficients. Alternation leaves $J_p$ unchanged and nonproportionality ensures that the new first exponent $s$ exists and is larger than $r$. Formula (8) holds using the new coefficient. Thus (8) is one fixed nonzero algebraic constant times the logarithm of a fixed positive rational number different from one. Its logarithm is nonzero at every sufficiently large $p$, since the only rational units of finite order are $1,-1$. On prime sets satisfying the hypotheses of [the bounded-depth theorem](R1239-bounded-depth-of-fixed-algebraic-logarithms-on-prescribed-primes.md), that theorem applies to the genuine leading cusp coefficient (8). It does not compare it with $J_p(x)$.

## Infinitely many independent rational-prime logarithms

Restore both original eigenvectors, without taking their difference. Let $d$ be the smaller of their two leading exponents in $Q$. First suppose both $b_{B,d}$ and $b_{E,d}$ are nonzero. Let $\ell>d$ be prime to $Np$ with $\ell\equiv1\bmod N$, and take $n=\ell d+d$. In (7) expand each logarithm as its sum of valuations against the formal generators $[\lambda]$ for rational primes $\lambda$. To contribute $[\ell]$ requires $r=j\ell$ or $s=j\ell$, $1\le j\le d$. For $j<d$ both relevant coefficients are zero: the usual unramified Hecke equation at this cusp gives $b_{i,j\ell}=a_\ell(i)b_{i,j}=0$. For $j=d$ the other index is exactly $d$. Hence the full coefficient of $[\ell]$ is
$$
 \frac{w^2 b_{B,d}b_{E,d}}{\ell d^2}\big(a_\ell(B)-a_\ell(E)\big).
 \tag{9}
$$
If only one row, say $B$, has nonzero coefficient at $d$, let $r>d$ be the first exponent of $E$. Take $\ell>r$ and $n=\ell d+r$. For a multiple $j\ell$ again $j<d$ contributes nothing; the term from $b_{E,\ell d}$ is zero. The remaining coefficient is $w^2 b_{B,d}a_\ell(B)b_{E,r}/(\ell dr)$. If $E$ is first reverse the roles and the sign. The unit cutoff in (7) retains each listed contribution for every $p$ outside the fixed divisors of the leading indices and $\ell\ne p$.

There are infinitely many eligible $\ell$ also satisfying $a_\ell(B)\ne a_\ell(E)$ and $a_\ell(B)a_\ell(E)\ne0$. Indeed $D/\mathbf Q$ is $S_3$ with unique maximal abelian subfield $K$. We may take $3\mid N$, whence $D\cap\mathbf Q(\mu_N)=K$. Chebotarev in the compositum gives infinitely many split primes of $K$ trivial on $\mathbf Q(\mu_N)$ and inducing a nontrivial cubic automorphism of $D/K$. With $\mathfrak l\mid\ell$ and $\alpha=\psi_E(\mathfrak l)$ in the algebraic Hecke character convention, the traces are $\alpha+\bar\alpha$ and $u\alpha+u^{-1}\bar\alpha$ for a nontrivial cube root $u$. Equality would make $\alpha/\bar\alpha$ a root of unity. Its fractional ideal is $\mathfrak l/\bar{\mathfrak l}$, or the inverse in the opposite convention, so this is impossible. A zero trace is excluded by the same ideal argument. This also proves nonproportionality on the chosen component.

Now fix any one sufficiently large split $p$. Choose the $\ell$ successively larger than all indices previously used. Each new coefficient of $J_p$ introduces a new prime logarithm with nonzero algebraic coefficient. The $p$-adic logarithms of distinct rational primes other than $p$ are linearly independent over $\mathbf Q$, since a vanishing integral relation gives a positive rational $p$-unit with zero logarithm, necessarily one. Baker–Brumer then gives independence over the algebraic numbers in the chosen embedding; fixed powers of any finite set of primes suffice to put them in its convergence domain. Thus the cusp coefficients of $J_p$ span an infinite-dimensional space over $\overline{\mathbf Q}$. So do those of $D_p$ as a Laurent series at this cusp, since $V_E^2$ has algebraic Fourier coefficients and its product with $D_p$ is $J_p$.

In particular an identity of these **entire cusp germs** with a component of a horizontal section of a finite-rank linear system over fixed algebraic modular functions is impossible. For such a component a scalar nonzero linear differential equation over $\overline{\mathbf Q}((Q))$ follows from finite rank and linear dependence of its successive derivative rows; algebraic functions and local parameter changes at this Tate cusp have algebraic Laurent coefficients. After clearing the initial power of $Q$, write the operator as $\sum_{j\ge0}Q^j P_j(Q\,d/dQ)$, $P_0$ a nonzero polynomial. For all sufficiently large $n$, $P_0(n)\ne0$, so each series coefficient is determined from earlier ones with algebraic factors. Its coefficients would span only a finite-dimensional space over $\overline{\mathbf Q}$. The argument does not rule out an arithmetic comparison of **the one CM value** with a fixed class, or one using nonlinear or varying-level operations.

[Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124](https://doi.org/10.1112/S0025579300003703).

The nonvanishing of (3) for infinitely many different split primes, or the corresponding original inert assertion, remains sufficient for the goal. The fixed nonzero cusp term and the finite character of the properly normalized quotient provide no evaluation of (3) on the CM section.
