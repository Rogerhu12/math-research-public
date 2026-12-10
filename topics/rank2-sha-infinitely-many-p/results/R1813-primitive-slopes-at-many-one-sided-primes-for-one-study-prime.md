# R1813 — Primitive slopes at many one-sided primes for one study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-primitive-slopes-at-many-one-sided-primes-for-one-study-prime.md)。以下保留全部证明正文。

# Primitive slopes at many one-sided primes for one study prime

Put $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $f=90$, and take the same period $\Omega$ and Hecke character $\psi((z))=\epsilon(z)z$ as in [the single-prime integral bound](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md). Fix $2/3<b<0.6759$. There is a set of study primes $p$ of positive lower logarithmic density relative to all primes, and a fixed $\eta>0$, such that each sufficiently large $p$ in the set has at least $p^\eta$ distinct split rational auxiliary primes $q\le p^{1/b}$ with the following property.

Choose any nonempty subset of these auxiliary primes $q_i$, choose one of the two prime ideals $(\lambda_i)$ above each, and put $\mathfrak m=\prod_i(\lambda_i)$. There are $r$ chosen ideals. In the elementary abelian exponent-$p$ quotient $\Gamma$ of the ray class group of $\mathfrak m$, use a generator of each factor to write a character as $\theta_a$ with $a\in\mathbf F_p^r$ and values in $\mu_p$. For every prime above $p$ of the algebraic coefficient field considered below, there is an integer
$$
                      1\le s<3(p-1)/8
$$
such that on at least a proportion $1-s/(p-1)>5/8$ of the directions $[a]$ with all $a_i\ne0$ one has
$$
 v_{\zeta_p-1}\left(\frac{L(\bar\psi\theta_a,1)}{\Omega}\right)=s .
                                                                    \tag{1}
$$
In particular the primitive Hecke $L$-values on these directions are nonzero. Their characters have conductor precisely $\mathfrak m$ and are unramified at every conjugate prime $\bar\lambda_i$. This is one $L$-value on a composite conductor. The single-prime estimates enter by exact imprimitive specialization of its marked coefficients.

For $r\ge2$ one may also prescribe a nontrivial value $\zeta_p^t$ on any specified $g\ne0$ in $\Gamma$. At least $p^{r-1}-(s+r)p^{r-2}$ of all characters with this value still have exact conductor $\mathfrak m$ and satisfy (1). This bound is positive when $r=o(p)$, for example when $r=\lfloor p^{\eta'}\rfloor$ for any fixed $0<\eta'<\min(1,\eta)$. The bound on projective directions without this constraint holds for all $r$.

## The integral many-prime ray element

Use the population in [the study-prime Frobenius argument](../notes/2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md). Each $q_i$ has $p=P^+(q_i-1)$, $p>q_i^b$, and $p\nmid \#E(\mathbf F_{q_i})$. The one-prime bound holds for both choices of $\lambda_i$, for every extension of the marked place. Class number one, the Chinese remainder theorem and $p\nmid6$ identify the exponent-$p$ ray quotient with the direct product of its $r$ cyclic factors. For instance the full ray group has the product of the local unit groups modulo the diagonal global units, and projecting to exponent $p$ kills that diagonal. A primitive local component has conductor exponent exactly one.

Let $d_{\mathfrak m}$ denote the pushforward of the one-sided marked orbit to $\Gamma$. Explicitly, if $m=\prod_i\lambda_i$ is the selected generator, its coefficient at $g$ is
$$
  \frac{1}{6fm}\sum_{\substack{z\bmod fm,\ (z,fm)=1\\[z]_{\Gamma}=g}}
        \bar\epsilon(z) E_1^*(z\Omega/(fm);\Omega\mathcal O_K).
                                                                    \tag{2}
$$
Here the lattice normalization is the one in [the fixed-field trace construction](../notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md). Summing over the prime-to-$f m$ generators of each ideal and the six units gives
$$
            \theta(d_{\mathfrak m})=L^{(\mathfrak m)}(\bar\psi\theta,1)/\Omega .
                                                                    \tag{3}
$$
This is valid for both the primitive directions and the directions where some Euler factors have been deliberately removed. All coefficients are integral at $p$ in an unramified coefficient field. Indeed the same addition formula for $E_1^*$ used in the single-prime construction separates an $f$-torsion argument and an $m$-torsion argument by the Chinese remainder theorem. The constant at the $m$-argument vanishes upon summation against the nontrivial old character. The remaining old constants come from a fixed finite list. The slope terms have denominators given by differences of the $x$-coordinates of these two torsion arguments. These differences are units at $p$ since both marks are nonzero of coprime order and remain so on reduction at a good prime $p\nmid fNm$. All factors $6fm$ are units at $p$. Good reduction gives an unramified extension on adjoining the prime-to-$p$ torsion. The finitely many primes needed for the old constants and coordinates were already excluded. In particular before adjoining $\zeta_p$ we can work over an unramified discrete valuation ring $\mathcal O$ with uniformizer $p$ and residue field $k$.

Let $\operatorname{pr}_i$ kill all the cyclic factors except the $i$th. Write $d_i$ for the original one-sided marked orbit of $(\lambda_i)$ projected onto its order-$p$ quotient, using the same period and normalization. Character evaluation of (3), including its value at the trivial character, gives the characteristic-zero group-ring identity
$$
  \operatorname{pr}_i d_{\mathfrak m}
     =d_i\prod_{j\ne i}
       \left(1-\frac{\bar\psi((\lambda_j))}{q_j}
                          [\operatorname{Art}_i((\lambda_j))]\right). \tag{4}
$$
The coefficient field for comparison may be enlarged by an unramified extension. Equality follows by finite Fourier inversion in characteristic zero and hence also holds in the integral lattice. Each factor on the right is a unit at $p$. Its augmentation is $1-\bar\epsilon(\lambda_j)/\lambda_j$; divisibility at either place above $p$ forces $p\mid\#E(\mathbf F_{q_j})$. In a group ring over this local ring of a $p$-group, unit augmentation implies a unit. The one-prime initial order $s_i$ is therefore unchanged by (4). If both Euler factors above each rational $q_i$ are removed, the additional factors from the $\bar\lambda_i$ are units for the same reason. This also specifies the normalization needed for the original both-Euler orbit.

## The first homogeneous form and true primitive directions

Put $X_i=\sigma_i-1$ for generators of the factors of $\Gamma$. Reduction of (2) defines an element in
$$
                 k[\Gamma]=k[X_1,\ldots,X_r]/(X_1^p,\ldots,X_r^p).
$$
Its augmentation is zero by (3) and the untwisted central zero. The projection onto the $i$th coordinate axis has first nonzero coefficient in degree $s_i<3(p-1)/8$ by (4) and the one-prime result. There is consequently a nonzero initial homogeneous form $P_s\in k[X_1,\ldots,X_r]$ of total degree $1\le s\le\min_i s_i$. Since $s<p-1$, no truncation relation intervenes in this initial form.

Along a direction $a$ one substitutes $X_i=(1+T)^{a_i}-1$. Its linear term is $a_iT$, and the coefficient of $T^s$ in the specialization is $P_s(a)$. If this coefficient is nonzero then the group-ring binomial expansion has first nonzero reduced coefficient in degree exactly $s$. At $T=\zeta_p-1$ the earlier coefficients divisible by $p$ all contribute order at least $p-1$ and the later coefficients all contribute order at least $s+1$. The term in degree $s$ therefore gives exactly (1). This argument uses the unramified integral coefficient field; reduction of the complex central values alone would not specify the first index.

On $(\mathbf F_p^\times)^r$ the elementary polynomial zero bound gives at most $s(p-1)^{r-1}$ zeros of $P_s$, also when $k$ is a finite extension of $\mathbf F_p$. It follows by induction on the number of variables and ordinary univariate root counting. Homogeneity makes every nonzero scalar multiple of a surviving vector survive; all its values have the same valuation. On the indicated grid the omitted primes in (3) are exactly the new primes of ramification, so (1) uses the primitive $L$-value with its true new conductor.

Write $g$ in coordinates $g_i$. On the affine hyperplane $\sum g_i a_i=t\ne0$ the restriction of $P_s$ is nonzero as a polynomial. Apply an invertible linear change over $\mathbf F_p$ taking the defining linear form to the first coordinate; dehomogenizing a nonzero homogeneous form at $t\ne0$ is injective in a fixed degree. The zero bound on the hyperplane gives at most $sp^{r-2}$ excluded vectors. It is contained in no coordinate hyperplane since $t\ne0$, so removing the coordinate hyperplanes costs at most a further $rp^{r-2}$. This proves the prescribed value assertion. The same count at $t=0$ requires that the given linear form does not divide $P_s$ and that its hyperplane is not a coordinate hyperplane. There are at most $s$ distinct exceptional projective linear factors, apart from that coordinate restriction. No unrestricted conclusion for a specified trivial Frobenius value follows from dehomogenization. On the population used here the rational ideal $(p)$ has nonzero image in each ray factor, so it is one possible $g$ in the assertion with $t\ne0$.

## A separate local correlation of two of the original values

For two distinct rational witnesses, choose their markings so that a single chosen place $v\mid p$ has full residue degree in both cyclic ray fields $D_i/K$, as in the study-prime Frobenius argument. These fields are disjoint over $K$. Write $\tau_i=\operatorname{Fr}_v$ in each factor, $\Delta=\langle(\tau_1,\tau_2)\rangle$, and $M=(D_1D_2)^\Delta$. The place $v$ splits in $M$; its $p$ places are indexed by $\tau_2^j$. Use the actual original both-Euler values $z_i=\operatorname{Tr}_{K(\lambda_i)/D_i} b_{i,1}$ and form the single algebraic trace
$$
                    t=\operatorname{Tr}_{D_1D_2/M}(z_1z_2).
$$
Identify the two unramified local residue extensions with $k'/k_v$ of degree $p$ using a place above $v$ of their compositum. Its Frobenius is $\tau$. The residues of $t$ at the $p$ places, in cyclic order, are
$$
                 t_j=\operatorname{Tr}_{k'/k_v}(\bar z_1\tau^j\bar z_2).
$$
For $B_i(X)=\sum_{l=0}^{p-1}\tau^l(\bar z_i)X^l$, these are the coefficients of $B_1(X^{-1})B_2(X)$ in $k'[X]/(X-1)^p$. Hence the polynomial $\sum_j t_j X^j$ has order exactly $s_1+s_2<3(p-1)/4$ at $X=1$. The first nonzero leading coefficients multiply, because the sum of the two orders is less than $p$. The cyclic shifts of the split residue vector span a space of dimension $p-s_1-s_2>p/4$ over $k_v$. At least $s_1+s_2+1$ distinct residues $t_j$ are nonzero: otherwise the first $h$ divided derivatives at $1$, where $h$ is its positive support size, would be an invertible system on that support with zero right hand side. Its determinant is a Vandermonde on $h$ distinct residues divided by $\prod_{i=0}^{h-1}i!$, a unit. This trace concerns a product of two original single-ray values. Formula (3) supplies the distinct composite-conductor object.

The estimates here allow all original quadratic and cubic tests to vanish. The nonzero orders are bounded in proportion to $p$ and the directions can have arbitrarily many places of ramification. Finiteness of the whole usual primary group for infinitely many study primes still requires a constraint at the original low orders.