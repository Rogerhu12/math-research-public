# R1301. The original cubic derivative in a single supersingular Hasse pole

The [source proof](../notes/2026-12-07-the-native-cubic-derivative-in-a-single-supersingular-hasse-pole.md) gives the full construction below.

Take the original source and conventions of the [single-residue formula](../notes/2026-12-07-the-strict-native-coefficient-as-one-residue-on-the-fixed-elliptic-curve.md) on $A:y^2=x^3-72$. Let $p\equiv5,23\bmod24$ be sufficiently large, $m=p+1$, and $L_\gamma=\log_p(\gamma/\bar\gamma)$ for a generator of the principal anticyclotomic local group. Thus $v_p(L_\gamma)=1$. Let $k$ be the fixed positive rational old coefficient from the [dyadic annulus](../notes/2026-12-07-the-explicit-dyadic-annulus-and-one-weight-one-relative-tangent-for-the-native-cubic-derivative.md). Exclude the finitely many primes of its numerator and denominator. We give a formula for the original $Q'_A(1)\bmod p$ as one finite supersingular sum, and a convergent calculation to every higher precision. The formula preserves the entire second angular slot of the original source.

## Classical approximations with the original angular normalization

Write $d_s=(p^2-1)p^s$ and $D_s=d_s/(p-1)=(p+1)p^s$ for $s\ge0$. In the actual integral lattice sum of the annulus, with its complete fixed finite weight $c(a+bj)$ and every old multiplicity, replace the second slot $\boldsymbol1_{p\nmid b}\log_p(b/\bar b)/p$ by
$$
                   \frac{b^{d_s}-\bar b^{d_s}}{p d_s}.                    \tag{1}
$$
Here $p\nmid b$ means that $b\in\mathcal O_{K,p}^\times$, including the convention that the original function is zero at $b=0$. The first slot and the extraction $U_2^2$ at $4n$ are the original ones. Call the resulting classical cusp form $P_s$. This definition by the whole weighted lattice also specifies the factors on the old nonunit strata. Equivalently apply (1) on every true component with its actual old dilation, including the power of the dilation in (1).

The two polynomials in (1) are harmonic of degree $d_s$ for $N(a)+N(b)$, as holomorphic and antiholomorphic monomials on its $b$-plane. Hence the lattice theta has weight $d_s+2$ on a fixed tame level. For cosets use the usual vector-valued lattice transformation by Poisson summation, then take the fixed finite linear combination. The congruence group killing the discriminant representation is independent of the harmonic degree. One can keep the descent to the original modular curve, or pull all sections to one fixed fine tame cover $X'$ and descend the comparison by finite trace divided by its degree. In the latter method pull back each original $\pi_i$ and divide its resulting trace by that same degree. All coefficients are taken in a fixed tame coefficient field unramified for sufficiently large $p$. See [Müller, Theorem 1.6.2 and its adelic proof](https://mkhmueller.de/thesis_mmueller.pdf#page=37).

For units in $\mathcal O_{K,p}$ the residue field has order $p^2$. Thus $b^{d_s}=\exp(d_s\log_p b)$ and similarly for $\bar b$. The terms of order at least two after division by $pd_s$ have valuation at least $s+1$. For nonunits (1) has valuation at least $d_s-s-1$, with zero at $b=0$. It follows coefficient by coefficient that $P_s$ is integral, and its entire Fourier series agrees with the genuine $U_2^2 F_{p,\mathrm{vert}}/p$ modulo $p^{s+1}$. In particular this uses the Bellaïche–Dimitrov tangent in its actual angular normalization. No assertion about a unit normalization of an ordinary family parameter enters this congruence.

Put $H=E_{p-1}$ normalized to constant term one. Its expansion belongs to $1+p\mathcal O[[q]]$. Thus $H^{D_s}\equiv1\bmod p^{s+1}$ at the cusp. On the ordinary formal locus form the differential associated by Kodaira–Spencer to $F_s=P_s/H^{D_s}$. The $q$-expansion principle gives integrality of $P_s$ on the smooth integral model. It likewise gives
$$
 P_{s+1}-P_sH^{D_{s+1}-D_s}\ \in\
 p^{s+1}H^0\bigl(X',\omega^{d_{s+1}+2}\bigr).                           \tag{2}
$$
For a fine level with several components apply this on the selected geometric component, and use the conjugate cusp at the other components, or sum their normalized traces. The components and residue weights in this construction are fixed tame data. The actual strictly overconvergent differential divided by $p$ equals the limit on the closed ordinary affinoid. Indeed (2) gives a uniformly convergent sequence there, and the limit agrees with the actual form on the Tate disc. The ordinary curve on each component is connected. The equality continues to it by the identity principle. For the integral expansion and Hasse invariant see [Katz, Corollary 1.6.2 and §§2.0–2.1](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf).

## Integral traces and losses in the one boundary kernel

Apply the complete finite trace $T=m^{-1}\sum_i s_i[m]_*\pi_{i,*}$ of the single-residue formula, including the normalization for a fine cover if used. Denote the resulting differentials by $B_s$. Their ordinary limit is the unaveraged original differential $\mathscr B_p^0/p$. We give the estimate permitting their use in the cup product, since convergence on the closed ordinary affinoid alone does not imply convergence after integration.

At $O$ choose $z=x^{-1/2}$ with $z=-x/y+O((-x/y)^7)$. This is an integral change of formal parameter at all our primes. A fixed primitive of $x\omega_A$ has the expansion
$$
 Z=-z^{-1}+\sum_{n\ge1}\frac{c_n z^{6n-1}}{6n-1},
 \qquad
 c_n=\binom{2n}{n}18^n,\qquad
 \omega_A=(1-72z^6)^{-1/2}dz.                                            \tag{3}
$$
If $r=v_p(6n-1)$ then $v_p(c_n)\ge\lfloor r/2\rfloor$. Indeed, for every even $j$ with $1\le j\le r$, the least nonnegative residue of $n$ modulo $p^j$ is $(5p^j+1)/6$, because $p\equiv-1\bmod6$. Doubling this residue gives a carry across the $p^j$ place. The valuation of the central binomial coefficient counts all such carries. Thus the loss on this coefficient of $Z$ is at most $\lceil r/2\rceil$.

Fix a positive integer $D$. Suppose an input differential is integral with denominator $H^D$. On the formal tube at a supersingular point of a fine tame model, trivialize the Hodge line, and use the local expression $v=H$ as formal parameter after an unramified base change. This is possible because the Hasse invariant has simple zeros. Equivalently, on a full auxiliary level including $2$, pull back the Legendre coordinate, where the Hasse polynomial is $\sum_{j=0}^{(p-1)/2}\binom{(p-1)/2}{j}^2\lambda^j$. It is nonzero at $0,1$ and has simple zeros elsewhere: its hypergeometric differential equation forces a repeated zero of a polynomial of degree less than $p$ to vanish successively to all orders in that degree range. The finite étale tame-level structure does not change the parameter at a smooth elliptic object. We can use a fixed cover of sufficiently large fine level to remove all automorphisms. At every point over the target $O$ the pullback of $z$ lies in $(v,p)$, and at an ordinary point in that fibre the input is already regular. For $h\ge1$,
$$
                z^{D+h-1}v^{-D}
     \quad\hbox{has a regular representative modulo }p^h                 \tag{4}
$$
on the punctured tube. Write $z=av+pb$ and expand. All terms with less than $h$ factors of $p$ have at least $D$ factors of $v$. Finite flat trace on differentials of smooth curves preserves regularity by trace on the relative dualizing line, also at ramification points and after reduction modulo $p^h$. The pushforward at the tube of $O$ sums exactly the traces from the source points above it. The choice of $m$ sends every supersingular point to $O$, and the finite cover degree, $m$ and the denominators of the $s_i$ are units. On the preimage of the ordinary formal affine target, the Hasse denominator is a unit at every special-fibre point, so the input is integral there. The relative dualizing trace is integral on that entire formal affine. Its expansion in the completed punctured local ring therefore has integral Laurent coefficients in every degree. Combining this lower bound with (4), the output coefficient of $z^{-j}dz$ has valuation at least $\max(0,j-D)$. This also proves boundedness of the integral trace on the ordinary locus before taking limits.

By (2) the difference $(B_{s+1}-B_s)/p^{s+1}$ satisfies this estimate with $D=D_{s+1}$. Pairing with (3) gives
$$
 v_p\operatorname{Res}_O Z(B_{s+1}-B_s)
       \ \ge\ s+1-\left\lceil\frac{s+2}{2}\right\rceil
       \ =\left\lfloor\frac s2\right\rfloor .                              \tag{5}
$$
Indeed when $6n\le D$ we have $6n-1<p^{s+3}$ and the loss is at most $\lceil(s+2)/2\rceil$. For $6n=D+j$, $j\ge1$, the inequality $D+j-1<p^{s+3+j}$ bounds the loss by $\lceil(s+2+j)/2\rceil$, and the coefficient gains $j$. The term $-z^{-1}$ has no loss. For each fixed $s$ the same estimates tend to infinity with $n$, so the pairing converges. For $s$ tending to infinity the estimates tend to infinity uniformly in $n$. Therefore one may sum all the coefficient differences in either order. Their coefficientwise limit agrees with the Laurent expansion of the actual traced form: the morphism from the integral model of the affine target to its formal boundary is continuous for the $p$-adic topology (expand on the completed punctured local ring). This proves (5) also as an error estimate for approximating the actual residue by $B_s$. In particular $s=2l-2$ suffices for the original $Q'_A(1)$ modulo $p^l$ for every $l\ge1$, since its conversion from the normalized residue multiplies by $p$ times a unit.

## The highest pole and its supersingular sum

For $B_0$ the denominator is $H^{p+1}$. In $p\,\operatorname{Res}_O Z B_0\bmod p$ the unique surviving *possible* index of (3) is $6n=p+1$. For $6n\le p+1$ this follows directly from (3); for $6n>p+1$ the gain $6n-p-1$ in (4) compensates every loss. For example $6n=p+1+j$ implies $6n-1<p^{2+j}$ and hence the loss is at most $\lceil(1+j)/2\rceil\le j$. By (5) all differences after $B_0$ contribute zero at this precision. Write $b_{-p-1}$ for the coefficient of $z^{-p-1}dz$ in $B_0$ modulo $p$. The denominator in the unaveraged residue formula is $-1$, so it gives the exact congruence
$$
     12 k(L_\gamma/p)Q'_A(1)
              =c_{(p+1)/6}\,b_{-p-1}\pmod p .                             \tag{6}
$$
The central binomial coefficient in this formula is a unit since $2(p+1)/6<p$.

There is an intrinsic finite formula for $b_{-p-1}$. Write $h_*=\sum_i s_i h_i$ for the fixed old weight-two form given by the Gram row. Let $D H$ at a supersingular point denote the Kodaira–Spencer derivative of the reduced Hasse invariant at that zero. It is a nonzero section of $\omega^{p+1}$ there and needs no connection choice. On a fixed fine cover of degree $e$ the sum is
$$
              b_{-p-1}=\frac{m^{p-1}}{e}
             \sum_{P\ {\rm supersingular}}
             \frac{\bar P_0(P)\,h_*(P)^p}{(D H(P))^{p+1}}.                \tag{7}
$$
All sections are pulled back to that cover. Use the sum over geometric points, including conjugates at nonsplit residue fields, or equivalently the residue-field trace of each closed point. The fixed old coefficients $s_i$ are rational, so $\sum s_i h_i^p=h_*^p$ modulo $p$. To check (7) take the local coordinate $v$, a frame $\xi$ of $\omega$, write $H=h(v)\xi^{p-1}$ and $\operatorname{KS}(\xi^2)=\kappa(v)\,dv$. If the map $[m]\pi_i$ is unramified, the target parameter has derivative $\lambda=m h_i(P)\kappa(P)$ in this coordinate since $dz=\omega_A$ at $O$. Rewriting the leading source differential in $z$ multiplies the coefficient by $\lambda^p$. Division by $m$ yields (7), since $D H=h'(P)/\kappa(P)$ in the chosen frame. At a ramified point $h_i(P)=0$. It contributes zero to the highest pole: multiplication of the source differential by $z^p$ already makes it regular modulo $p$, since the pullback of $z$ has order at least two. At ordinary points the differential is regular. The numerator and denominator in (7) have the same weight $(p+1)^2$.

Thus reduction of the actual angular coefficient is a supersingular pairing of the weight-two section $\bar P_0/(D H)^{p-1}$ with the Frobenius of the fixed Gram differential. The numerator $\bar P_0$ is a specified divided harmonic theta with the full ordered marks. Formula (7) does not establish nonvanishing of this sum at infinitely many primes.
