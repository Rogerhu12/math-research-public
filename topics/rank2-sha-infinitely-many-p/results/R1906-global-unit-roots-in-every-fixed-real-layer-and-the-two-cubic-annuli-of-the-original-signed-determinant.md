# R1906 — Global unit roots in every fixed real layer and the two cubic annuli of the original signed determinant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-global-unit-roots-in-every-fixed-real-layer-and-the-two-cubic-annuli-of-the-original-signed-determinant.md)。以下保留全部证明正文。

# Global unit roots in every fixed real layer and the two cubic annuli of the original signed determinant

Fix a sufficiently large sifted split prime $q=\lambda\bar\lambda$ for the coefficient-$225$ curve. Retain the marked Fourier value $g_n$, its [signed determinant](../notes/2026-12-11-a-signed-rational-determinant-on-each-tame-order-and-the-exact-transfer-on-the-original-trivial-order.md), and the [integral Dwork measure](../notes/2026-12-11-the-integral-dwork-annulus-readings-of-the-original-signed-determinant-and-its-old-vertical-parameters.md) of the original trivial tame branch. Write $m=n-1$, $F_m=\mathbf Q(\zeta_{q^m})^+$, $b=\lambda/\rho(\lambda)$, $\kappa=k_1^-$, and $A_n=A_{n,1}$. Fix compatible primitive roots $\zeta_m=\zeta_{q^m}$ and a generator of the principal units to specify the primitive character at level $m$. The readings below use this same choice at every level.

## Descent to each fixed base and integral powers of its actual units

Put
$$
 z_m=\frac{g_{m+1}(\chi_m)g_{m+1}(\chi_m^{-1})}{b^{m+1}}\in F_m,
 \qquad d_t=(1-\zeta_t)(1-\zeta_t^{-1}).
$$
For each fixed $t\ge1$ and $m\ge t$ set $N=q^{m-t}$ and
$$
 \eta_{m,t}=\mathrm N_{F_m/F_t}(z_m)\,d_t^{-\kappa}
                    \prod_{\ell=2,3,5}\ell^{2N\gamma_\ell}.          \tag{1}
$$
The exponents are integers, including at $3$. At sufficiently high levels $\eta_{m,t}$ is an algebraic integer in $F_t$ with rational norm $A_{m+1}$. Indeed the exact primitive valuations at the old places give $-2N\gamma_\ell$ for the first factor at every place above $\ell$. The unique $q$-adic place has valuation $2\kappa/\varphi(q^t)$ there, in the convention $v_q(q)=1$. The element $d_t$ has valuation $2/\varphi(q^t)$ and rational norm $q$. At all good exterior places the original sums are integral. This proves the assertion, including its norm with the indicated powers. For $m>t$ the objects (1) are compatible under the norm from base $F_{t+1}$ to base $F_t$, since that norm sends $d_{t+1}$ to $d_t$.

There are constants $C_t,H_t$ depending only on $q,t$ and the original input, with $C_t$ an integer, such that whenever $|A_{m+1}|=|A_{m+2}|=1$ at high levels, one has an equality of global units
$$
 \frac{\eta_{m+1,t}}{\eta_{m,t}}
           =\pm u_{m,t}^{q^{\,m-C_t}},\qquad
   u_{m,t}\in\mathcal O_{F_t}^{\times},\qquad h(u_{m,t})\le H_t(m+1).
                                                                    \tag{2}
$$
Here $h$ is absolute logarithmic Weil height. In a fixed basis of units modulo sign the exponent vector of $u_{m,t}$ has ordinary size $O_{q,t}(m+1)$.

We give the estimates used to extract the global root. At the place above $\bar\lambda$ put $X=1+T$. The original opposite Mellin transform is $P(T)U(T)$ with $P$ distinguished of degree $\kappa$ over $\mathbf Z_q$, and $U$ an integral unit. If $\varphi$ denotes the unramified Frobenius, then $\varphi U=X^c U$ for the original marking scalar $c$. Write
$$
 D(T)=q^{-1}\log\!\left(\frac{U(T)^q}{(\varphi U)(X^q-1)}\right)
                    \in\mathbf Z_q[[T]]
$$
and use $D$ also for its bounded additive measure on $\mathbf Z_q$. For each $q$-power root of unity $w$ this gives
$$
 \log_q U(w-1)=q^{-1}\log_q U(w^q-1)+D(w-1).
$$
The logarithm of the marking phase is zero. Let $L_{m,a}=\sum_{w^N=\zeta_t^a}\log_q U(w-1)$ for $a$ prime to $q$. Summing this identity one level higher gives the exact equality
$$
 L_{m+1,a}-L_{m,a}
       =qN\int_{qN\mathbf Z_q}\zeta_t^{\,a x/(qN)}\,dD(x).         \tag{3}
$$
The right side has valuation at least $m+1-t$.

For each root $\alpha$ of $P$ put $x_\alpha=1+\alpha$. The two fibres with exponents $a$ and $-a$ contribute the following product from the distinguished polynomial, divided by the corresponding conjugate of $d_t^\kappa$:
$$
 \prod_\alpha
 \frac{(x_\alpha^N-\zeta_t^a)(x_\alpha^N-\zeta_t^{-a})}
      {(1-\zeta_t^a)(1-\zeta_t^{-a})}.                               \tag{4}
$$
The two signs in taking the polynomial norm cancel. For fixed $q,t,P$, write $O_v(j)$ for a quantity of $q$-adic valuation at least $j$; constants subtracted from $j$ below are independent of $m,a$. Eventually $x_\alpha^N=\exp(N\log_q x_\alpha)$, also when $x_\alpha$ is torsion. Since
$$
 (1-\zeta_t^a)^{-1}+(1-\zeta_t^{-a})^{-1}=1,
$$
the logarithm of (4) is $N\sum_\alpha\log_q x_\alpha+O_v(2(m-t)-C)$. This follows by the convergent exponential and logarithm expansions in this fixed finite extension. It holds as well for $P=1$ with an empty sum.

In the $a$th conjugate the remaining elementary factors of (1) are $b^{(m-1)N}$ and the displayed rational old powers. In fact each $g_{m+1}$ has opposite-place factor $b^m$, and the paired denominator is $b^{m+1}$. The $q$-adic logarithms of these elementary factors, and the differences of their logarithms on moving one level up, have valuation at least $m-t-O(1)$. Equations (3) and (4) give the same lower bound for the logarithm of $\eta_{m+1,t}/\eta_{m,t}$ at the unique $q$-adic place. In particular the pro-$q$ images of the $\eta_{m,t}$ have a local limit. If the rational norms are eventually units, the limit belongs to the image of $\mathcal O_{F_t}^{\times}\otimes\mathbf Z_q$, which is compact. The compatible limits belong to the projective limit of the global pro-$q$ unit groups. To see compatibility before passing to that inverse limit, use (1), continuity of the finite norm maps and the injectivity below. This assertion concerns pro-$q$ images and does not require convergence of the residue-field roots of unity.

For the global divisibility in (2), choose a basis $e_1,\dots,e_{d-1}$ of the units modulo sign in $F_t$, where $d=[F_t:\mathbf Q]$. The map with columns $\log_q e_j$ from $\mathbf Q_q^{d-1}$ to $(F_t)_q$ is injective by Leopoldt for abelian fields; there is only one place above $q$. Choosing a left inverse shows that if an integral exponent vector has image of valuation at least $m-C$, all its coordinates are divisible by $q^{m-C_t}$ for one fixed $C_t$. In the two unit levels the ratio of (1) is an actual global unit, so its coordinates are ordinary integers. Dividing these integers produces (2). For the precise injectivity input see Miyake, *On the units of an algebraic number field*, §5, Theorem (Ax–Brumer), p. 519, and Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124. [Miyake](https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-34/issue-3/On-the-units-of-an-algebraic-number-field/10.2969/jmsj/03430515.pdf#page=5) [Brumer](https://doi.org/10.1112/S0025579300003703)

At every complex embedding the absolute value of a single $g_{m+1}$ is at most $\exp(O_q(m+1))$: sum the fixed marked function over the grid of $O(q^{m+1})$ points; its poles are simple and the $90$-torsion polar set is separated from this grid by at least a constant times $q^{-(m+1)/2}$ in the complex uniformization. The same bound holds at each conjugate, since it is another character and marking, allowing complex conjugation of the original fixed curve and lattice. Hence the positive parts of the archimedean logarithms of $\eta_{m,t}$ are $O_{q,t}(N(m+1))$. In the unit case the negative parts are bounded by the sum of the positive parts at all other embeddings. The same argument one level up gives $h(\eta_{m+1,t}/\eta_{m,t})=O_{q,t}(N(m+1))$. Dividing by the power in (2) gives its height estimate. Dirichlet's archimedean unit lattice converts that estimate to the asserted ordinary coefficient bound.

## The two cubic readings lie exponentially close to one small Eisenstein integer

Every sifted split $q$ has $3\mid(q-1)/2$, so $F_1$ contains a real cyclic cubic field $F$. Let $\psi$ be a nontrivial cubic character of $(\mathbf Z/q)^\times$ and choose $\sigma$ generating $\mathrm{Gal}(F/\mathbf Q)$. The character is even. Choose an embedding of its values in $\mathbf Q_q$ and denote its conjugate character by $\bar\psi$. Define
$$
 M_{\psi,m}=\int_{q^m\mathbf Z_q^\times}
                         \psi(x/q^m)^{-1}\,dD(x),\qquad
 \tau(\psi)=\sum_{a\in(\mathbf Z/q)^\times}\psi(a)\zeta_1^a .
$$
These are exactly the two cubic readings of the original Dwork measure, not cubic twists of the original elliptic curve. Write $\mathcal E_\psi(y)=\sum_{a\in\mathrm {Gal}(F/\mathbf Q)}\psi(a)\sigma_a y$ on $F_q^{\rm loc}=F\otimes\mathbf Q_q$, where $\sigma_a\zeta_1=\zeta_1^a$ denotes the induced automorphism on $F$.

Let $W_m$ be the norm to $F$ of $\eta_{m+1,1}/\eta_{m,1}$. Take the $\psi$-projection of its logarithm and divide by $q^m$. The norm to $F$ followed by this three-term sum is exactly a sum over $(\mathbf Z/q)^\times/\{\pm1\}$ on the two original fibres. The elementary $b$ and old terms are constant in $a$. The first term $N\sum\log_q x_\alpha$ of (4) is constant there as well, at both levels. The error after division has valuation at least $m-C$. The pair of roots in (3) turns this half-sum into the full primitive Gauss sum. Thus at all high levels
$$
       q^{-m}\mathcal E_\psi(\log_q W_m)
                      =\tau(\psi)M_{\psi,m}+O_v(m-C),                 \tag{5}
$$
and likewise for $\bar\psi$. The finite Gauss sum is zero on the nonunits, giving precisely the indicated annulus without a missing contribution from its smaller central ball.

Modulo sign, $\mathcal O_F^\times$ is free of rank one over $\mathbf Z[\omega]$, with $\omega^2+\omega+1=0$ acting by $\sigma$. The norm relation annihilates this module by $1+\sigma+\sigma^2$. After tensoring with $\mathbf Q$ its underlying dimension is two and the trivial component is zero, so it is torsion-free of rank one over the Eisenstein integers. Their being a principal ideal domain proves the statement. Choose a generator $\epsilon$ and put $L_\psi=\mathcal E_\psi(\log_q\epsilon)$. Both $L_\psi$ and $L_{\bar\psi}$ are nonzero by the same abelian Leopoldt injectivity.

Whenever the two rational determinants are units, (2) and its norm to $F$ write
$$
 W_m=\pm(\epsilon^{a_m}(\sigma\epsilon)^{b_m})^{q^{m-C_1}},
             \qquad |a_m|+|b_m|\ll_q m+1.
$$
With the fixed scales $c_\psi=q^{C_1}\tau(\psi)/L_\psi$ and $c_{\bar\psi}$ defined the same way, (5) therefore gives
$$
 \begin{aligned}
 c_\psi M_{\psi,m}
        &=a_m+b_m\psi(\sigma)^{-1}+O_v(m-C'),\\
 c_{\bar\psi} M_{\bar\psi,m}
        &=a_m+b_m\bar\psi(\sigma)^{-1}+O_v(m-C').
 \end{aligned}                                                       \tag{6}
$$
These scales belong to $\mathbf Q_q^\times$: Gauss sum and projected logarithm transform by the same inverse character in the local cubic field. In particular the product on the left of (6) agrees, to valuation at least $m-O_q(1)$, with the ordinary nonnegative integer
$$
                a_m^2-a_mb_m+b_m^2\ \ll_q\ (m+1)^2.                 \tag{7}
$$
Either $a_m=b_m=0$ and both readings have valuation at least $m-O_q(1)$, or each scaled reading has valuation at most $2\log_q(m+1)+O_q(1)$. In the latter case use the nonzero integer in (7) and the integrality of the two Eisenstein embeddings. In particular intermediate valuation in either actual annulus at infinitely many levels forces infinitely many levels with exterior support. The exponent, the height bound, and both annulus congruences follow from the same adjacent pair of original rational determinants. They do not by themselves prove the occurrence of the intermediate valuations or of infinitely many nonzero study derivatives.

## Common short relations and a determinant gap without choosing a logarithmic scale

For integers $r,h\ge1$, form the two $r$ by $h$ matrices with entries $M_{\psi,m+i+j}$ and $M_{\bar\psi,m+i+j}$, $0\le i<r$, $0\le j<h$. Suppose all adjacent determinant pairs required by (6) on this block are units. There are at least
$$
 \max\{0,\ h-\lceil 2r\log_2(C_q h(m+r+h))\rceil\}
$$
linearly independent rational column relations with entries in $\{-1,0,1\}$ which hold for both actual matrices to valuation at least $m-C_q$. Indeed column $j$ has an integral vector of $2r$ entries $a_{m+i+j},b_{m+i+j}$, all of size $O_q(m+r+h)$. The $2^h$ subset sums take at most $(C_q h(m+r+h))^{2r}$ values. An affine flat of dimension $k$ meets the binary cube in at most $2^k$ points, by an injective projection to $k$ coordinates. The largest fibre therefore supplies the stated number of independent differences of binary vectors. Their dot products with all the stacked integer rows vanish exactly, so (6) proves the two simultaneous congruences. The constants introduced by removing the two fixed scales have been included in $C_q$.

For a square block of side $h$, let $\Delta_\psi$ and $\Delta_{\bar\psi}$ denote the two determinants of those original readings. There is a single Eisenstein integer $z$ such that
$$
 c_\psi^h\Delta_\psi=\iota_1(z)+O_v(m-C_q),\qquad
 c_{\bar\psi}^h\Delta_{\bar\psi}=\iota_2(z)+O_v(m-C_q).
$$
Here $\iota_1,\iota_2$ are the two embeddings at $q$. Take the determinant of the matrix of $a_{m+i+j}+b_{m+i+j}\omega$, and apply (6). The entries of the scaled matrices are integral at high levels, so the determinant congruence loses no precision as $h$ increases. Hadamard's inequality gives
$$
             |\mathrm N(z)|\le [C_q^2 h(m+2h)^2]^h .
$$
If the valuation of either scaled determinant exceeds $h\log_q(C_q^2 h(m+2h)^2)$ and this threshold is below $m-C_q$, then $z=0$ and both scaled determinants have valuation at least $m-C_q$. A nonzero norm of a global Eisenstein integer bounded as displayed could not be divisible by a larger power of $q$. For the unscaled matrices one only has to account for the two fixed scale valuations multiplied by $h$. These statements give finite tests on the actual sequences in a unit block. They require a separate estimate of their local values to force a contradiction.
