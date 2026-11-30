# The full integral research-prime filter and three actual primitive shells

**会话核验：2026-11-30。** T1–T5 及其真实边、评价、radial/Steinberg 记号见 [研究位高 harmonic Hecke 整格](R1082-actual-research-prime-harmonic-hecke-lattice.md)；原除 p theta 图见 [Legendre 完整整块](R1082-legendre-harmonic-lift-and-full-integral-block.md)。以下整滤波不再选任何辅助 Chebotarev 素数，并保三壳各自真正有限处测试。


Use the fixed quaternionic tame type, the physical place and the harmonic lattice $\mathcal H_{p-1}$ of (Z1)–(Z3). In particular $p=11\bmod56$, $n=p-1$, $k=\mathbf F_p$ (with the fixed unramified coefficient extension allowed), and the scalar fixed-tame module has the single old system $h$ of $E_1$. At the end retain the full prescribed $137$ norm twist, or transport it consistently through every edge to work on $E_{137}$. The integral comparison is on the proper finite Brandt set. A fixed tame type realized by a direct summand or by a line in a finite-dimensional tame representation is understood everywhere with its transports. We enlarge the fixed exceptional set if a fixed tame idempotent has a denominator. The residual away-Hecke maximal ideal of $h$ is $\mathfrak m$.

## T3. An integral filter without an auxiliary prime

On every other residual away-Hecke summand $\mathfrak m'\ne\mathfrak m$, the incoming trace in (T3) is **identically zero**, since its target is the fixed spherical module with support only at $\mathfrak m$. Reversal squares to the identity on the genuine edge values. Hence $E(T^2\bar F-\bar F)=0$ on this entire summand, and (T2) gives
$$
       \bar T^3=\bar T\quad\hbox{on the full $\mathfrak m'$ lattice mod $p$}.
$$
This proves $T(1-T^2)\in p\operatorname{End}_{\mathcal O}$ there. Squaring the integral endomorphism gives $T^2(1-T^2)^2\in p^2\operatorname{End}_{\mathcal O}$ without diagonalizing or passing to eigenlattices. Moreover the $\mathfrak m'$ part of $R_0$ is itself in $p$ times its integral lattice, since its reduction was the original radial $r$. On the original block $T^2\in p\operatorname{End}$ by (T2), and (T5) applies. Consequently
$$
               R_*=\frac{T^2(1-T^2)^2}{p}R_0                    \tag{T6}
$$
is integral, its original-block component reduces to $r$, and its entire complement has polynomial coefficients divisible by $p^2$. The first divided theta on the original block exists on **all** of it by (Z3). Therefore $\Theta(R_*)/p\bmod p$ is precisely its value on $r$, independent of the vertex mark lifts. It equals the original first coefficient supplied by (V1)–(Z1) with the original fixed normalization (divide the earlier three-shell filter by its residual unit if comparing raw filters). Formula (T6) uses the actual research-prime Hecke operator on the fixed tame Brandt set. In particular it permits a fixed choice of the norm-one lifts at the finitely many fixed vertices before varying $p$; one may choose $i$ in fixed rational Hamilton coordinates when the local lattices at all sufficiently large $p$ are the standard ones, then take the original finite stabilizer average at each vertex.

## T4. The three primitive norm shells with their tame tests

For an original tame test $\phi^{(p)}$ write $\phi_j^{(p)}(y)=\phi^{(p)}(p^{-j}y)$ at the prime-to-$p$ finite places. All finite frame transports are retained. Use the lattice at $p$ without an extra level. For every integral harmonic coefficient $F$ of degree $n$ and $a\ge1$ one has
$$
 [q^a]\Theta_{\phi}(T^j F)
     \equiv [q^{p^{2j}a}]\Theta_{\phi_j}(F)\pmod {p^n}.           \tag{T7}
$$
For $j=1$ count $(e,x)$ with $Q(x)=a$ and map to $y=B_ex$. Every $p$-primitive $y$ of norm $p^2a$ is nonzero nilpotent modulo $p$, determining a unique reverse line. In the displayed edge coordinates $y_{11}$ is divisible by $p$, $y_{12}$ is a unit, and $y_{21}$ is divisible by $p^2$ by the norm condition. There is precisely one integral inverse $x$. Tame factors agree because $\phi_1^{(p)}$ compensates the actual $p$-scaling. This is an equivariant bijection of the primitive-output terms, so the exact $1/|\Gamma_z|$ weights or the corresponding multiplicity counts agree. All other terms on either side have $y\in p$ times the local ternary lattice, and $F_w(y)$ is divisible by $p^n$. This proves the congruence also when $p\mid a$. Iterate on the integral coefficients $T^iF$ and the scaled tame tests to obtain (T7).

For a fixed $d$ on the original ray, put $c_1=1,c_2=-2,c_3=1$. The original radial divided reader is therefore
$$
   \frac{1}{p^2}\sum_{j=1}^{3}c_j
        [q^{p^{4j}d}]\Theta_{\phi_{2j}}(R_0)\pmod p.              \tag{T8}
$$
The **whole sum** is divided as stated. For these high norm shells there is a further elementary simplification. On the $p$-primitive vectors $y$, their reductions are nonzero isotropic and $t=(y,\widetilde b)$ is a unit for every transported nonsplit mark. In $Z_b(y)$ modulo $p^3$ only $d_n t^{p-1}$ survives, since $p^4\mid Q(y)$. Nonprimitive vectors give zero to this precision. On each complete primitive shell the simultaneous constant term $1$ in $t^{p-1}$ contributes zero: it is the norm-$p^{4j}d$ scalar old theta coefficient with the spherical $p$-Schwartz test for primitivity, hence vanishes as in (Z1) by $L(E_{137},1)=0$. The constant $1$ is independent of all marks and the stabilizer average of their weights is precisely $h(w)$. Writing $q_p(t)=(t^{p-1}-1)/p$ with the actual $p$-integral rational $t$ thus turns (T8) into
$$
 -\sum_{j=1}^3 c_j \!\!
   \sum_{w,\;Q(y)=p^{4j}d}^{p\text{-primitive}}
   \frac{h(w)}{|\Gamma_w|}\,
   \phi_{2j,w}^{(p)}(y)\;
   \operatorname{avg}_{b,w} q_p((y,\widetilde b))\pmod p.         \tag{T9}
$$
If the tame coefficient is vector-valued, write the same finite stabilizer pairing term by term in place of the scalar average in (T9). All the sums are over the actual rational lattice points and every fixed tame marking is present. Only the *complete constant coefficient* has been canceled, using its invariant $p$-test. A single unaveraged marked coordinate $q_p((y,\widetilde b))$ does not descend through the full $p$-compact group; the preceding scalar vanishing argument does not annihilate it. Whether (T9) is nonzero for infinitely many $p$ for some permitted $d$ remains the original nondivisibility question.

For the harmonic theta and its full good-prime correspondence see Sirolli–Tornaría, https://arxiv.org/pdf/2107.04483 , (3.1)–(3.3), Proposition 5.1, (5.2), Proposition 5.11 and (5.12). Equations (T1)–(T3) and the primitive-output bijection above give a direct check of the integral normalizations at the research prime; no division by $p+1$ or a class number in these full sums is needed.