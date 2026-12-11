# R2183 — Every nontrivial tame moment of the full inert derivative as one complementary central determinant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-every-nontrivial-tame-moment-of-the-full-inert-derivative-as-one-complementary-central-determinant.md)。以下保留全部证明正文。

# Every nontrivial tame moment of the full inert derivative as one complementary central determinant

Keep $p,e=p+1,N=e/6$, the two original real degree-$90$ sections $C,B$, and the integral reciprocal moments $M_i$ of the [full signed row on each inert slope](../notes/2026-12-11-the-full-inert-derivative-on-the-reciprocal-tame-orbits-and-the-exact-signed-involution-on-each-slope.md). In particular $B(0)=1$, $C(0)=0$ and $M_0=-2\delta F'(0)$. The following formula is for every $0<i<N$, with $h=6i$. Its two characters have exponents $h$ and $e-h$.

Use the normalized angular parameter $w$ on the supersingular formal group, and an integral norm-one tame-invariant rigid frame $e_*$ of value one at zero. We can use the average linearizing the full Teichmüller group of the unramified quadratic ring. Write $E_j=w^j e_*$ for $0\le j<e$. Let $\Pi_j$ select the geometric pullback character $u^j$ of $\mu_e$. For the marked wild action $T$ write
$$
                 \Pi_j R=d_{j,R}(T-1)E_j,\qquad
                 d_{j,R}\in\mathcal O_{K_p}[[Y]] .                       \tag{1}
$$
Inverting the wild generator in every occurrence preserves the central values $d_{j,R}(0)$. The free angular coordinate (1) is the one used in the [tame elliptic-unit comparison](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md). For completeness, on $w^j\mathcal O[[w^e]]e_*$ the reduction of $T-1$ takes a leading power $w^{j+ae}$ to order $j+(a+1)e$ with the same nonzero frame coefficient as at $j=0$. Indeed the wild substitution on the parameter is the identity modulo $p$ through relative degree $e$: the correction from the height-two multiplication by $p$ begins at degree $p^2$, whereas the frame multiplier already has its nonzero linear term in $w^e$. The usual successive-coefficient inversion and $(p,w^e)$-adic completeness give (1); the characteristic-zero substitution has linear coefficient congruent to one modulo $p$.

There is a $p$-adic unit $u_{p,h}$, the same for $h$ and $e-h$ and independent of the input pair, such that
$$
 M_i=\delta u_{p,h}
 \left(d_{e-h,C}(0)d_{h,B}(0)-d_{e-h,B}(0)d_{h,C}(0)\right).            \tag{2}
$$
In particular there is no division by a possibly vanishing central coordinate of either physical reference branch. We give the integral pairing giving the unit, and a limit of characteristic-zero Taylor determinants at integer indices for the right side.

## The normalized trace on arbitrary integral formal test sections

The graph construction used for the physical sections extends to the $E_j$ in (1). On the formal kernel of $[p^b]$ write its finite flat algebra as $\mathcal A_b=\mathcal O[[t]]/([p^b](t))$, with $t$ a Néron parameter. All of the generic $p^b$-torsion is in this disk because reduction is supersingular. Let $W_b$ be the monic Weierstrass polynomial of $[p^b](t)$, whose other factor is an integral unit. At the kernel the invariant differential identity for $[p^b]$ gives
$$
                    W_b'(t)=p^b\,v_b(t)\quad\text{in }\mathcal A_b,
                    \qquad v_b\in\mathcal A_b^\times .
$$
It follows that $p^{-b}{\rm Tr}_{\mathcal A_b/\mathcal O}(xy)$ is an integral perfect pairing on $\mathcal A_b$. Indeed in the generic fiber the functional extracting the coefficient of degree $\deg W_b-1$ in the remainder is $\sum_{W_b(\xi)=0} f(\xi)/W_b'(\xi)$ by Lagrange interpolation. In the integral polynomial basis its multiplication pairing has ones on the antidiagonal and zeros on the smaller degrees. Multiplication by the unit $v_b$ gives exactly the asserted normalized trace pairing.

In the graph formula the product of the two frames at a norm-$(-1)$ slope is an integral unit in this algebra. To check the use of the physical rigidification, take the fixed normalized nonvanishing translated frame $H$ of the theta line. For a geometric slope $\theta$ of norm $-1$, approximate it by global integral CM multipliers preserving the old marking. The normalized multiplication functions $H(az)/H(z)^{N(a)}$ are integral germs with constant one. Coefficientwise convergence as $a\to\theta$ and $N(a)\to-1$ gives the integral germ $H(z)H(\theta z)$, of constant one. On the kernel the evaluation is the physical graph product: once the multiplier agrees modulo $p^{2b}$ the graph labels and phases agree, and the remaining power of the common rigidifying principal unit tends to one. This is the [opposite-graph integral calculation](../notes/2026-12-08-the-linear-tangent-moment-of-the-mixed-table-and-the-original-supersingular-first-digit.md), applied also to a wild multiple of the fixed tame slope. Multiplying by arbitrary integral formal coefficients in the two slots composes one coefficient with the integral CM automorphism and multiplies both by the same unit frame on the graph. Thus the single-slope normalized trace is integral for these tests. No old finite-alphabet bound is required for the formal $E_j$.

Single-slope signed division now works for these formal test pairs by the same calculation as for $C,B$. Indeed the characteristic-zero wild cycle support belongs to the grid action, and the projection in depth uses only the division kernels and the same frame at a lower-order point. Denote the resulting signed series by $a_\lambda^{R,S}(\tau)$. Its augmentation is $R(0)S(0)$. If a formal input in (1) is taken as a limit of polynomials in $T-1$, the graph identities extend to that limit. At finite level $T-1$ is topologically nilpotent on the finite integral wild module (its eigenvalues are $p$-power roots minus one and the module is finite free). The group-ring evaluations and the compatible signed quotients are continuous.

## The universal simple zero and the sign between the two slots

In the following Fourier projection denote by $\theta$ the geometric tame multiplier in the second variable. For Weyl labels $\lambda$ acting in the opposite CM orientation it is $\bar\lambda$. Either choice of geometric labeling gives the same final reciprocal moment because inversion has no effect after the rational trace and the exponents are multiples of six. Write
$$
 \mathscr A_h^{R,S}(\tau)=\frac1e\sum_{\theta^e=-1}\theta^{-h}
                                     a_\theta^{R,S}(\tau).
$$
The notation $a_\theta$ relabels the same signed row and keeps the marked wild-index orientation. The projection selects $\Pi_hS$ in the second slot and $\Pi_{e-h}R$ in the first. This follows by rotating the second argument and then rotating both integration labels simultaneously. Translating the first input by $T$ multiplies the group-ring output by $\tau^{-1}$, and translating the second multiplies it by $\tau$, from the pairing $[R,T^{-j}S]$. Hence (1) gives exactly
$$
 \mathscr A_h^{R,S}(\tau)=
 d_{e-h,R}(\tau^{-1}-1)d_{h,S}(\tau-1)
                 \mathscr A_h^{E_{e-h},E_h}(\tau).                     \tag{3}
$$
At nontrivial $h$ the last series has zero augmentation. Its first derivative at $\tau=1$ is a unit $u_{p,h}$. To see this already at level one, in the orbit formula for the first label moment the stabilizer character is $\epsilon^{kn}$, $n=cN_Kx$ for a fixed $c\ne0$. The two formal tests have a product with geometric Lie expansion on the tame graph starting with $\theta^h z^e$. In the integral angular parameter the coefficient at $w^e$ is still $\theta^h$. The average over the $e$ norm-one choices at fixed nonzero $n$ retains this first coefficient; subsequent surviving terms start at $w^{2e}$ and are integral. In the sum of $k$ times the normalized trace the geometric sum gives the denominator $\epsilon^n-1$ as in the mixed first-label formula. The residue of $w(P_n)^e/(\epsilon^n-1)$ is a common nonzero unit $\kappa_p$ for all $n\ne0$. Thus the individual slope derivative reduces to $-e\kappa_p\theta^h$ in that labeling, up to the common sign if the opposite wild index is used. Its $\theta^{-h}$ projection is a unit. This proves the simple zero over the integral Iwasawa algebra, with $\mathscr A_h^{E_{e-h},E_h}(\tau)/(\tau-1)$ a unit.

Swapping the two slots corresponds to inverting the slope and the wild generator. This follows at finite level by substituting the second grid label for the first. Inverse lifts modulo $p^{2b}$ give the same rigidified product. All test sections here are even, and on the norm-$(-1)$ coset inverse slope and conjugate slope differ by a sign. The reciprocal factor from the missing signed levels is removed by the common half-exponent of the full signed-row theorem. For the derivative of $\mathscr A_h$ this centering factor has no effect because its augmentation is zero. Since $\theta^e=-1$ and $h$ is even, we conclude
$$
           (\mathscr A_{e-h}^{S,R})'(1)=(\mathscr A_h^{R,S})'(1).
$$
Indeed the sign from wild inversion cancels the one in $\theta^{-(e-h)}=-\theta^h$. In particular $u_{p,e-h}=u_{p,h}$. For the physical pair, coefficient conjugation takes the single-slope first derivative to its negative at the conjugate slope. The rational trace defining $M_i$ consequently gives $\delta((\mathscr A_h^{C,B})'(1)-(\mathscr A_{e-h}^{C,B})'(1))$. Differentiating (3) proves (2), including at a self-complementary index where the determinant vanishes.

## The central arguments and a simultaneous integer-index approximation

Here all Taylor coefficients refer to the Lie variable in the original holomorphic frame. Put $\beta=90p[z^e]\log(\sigma(z)/z)$ and
$$
 D_{R,j}(X)=\sum_{l\ge0}(X)_l(p/\beta)^l
                [z^{le+j}]\exp(-\beta z^e/p)R(z),\qquad 0\le j<e .
$$
These are the restricted Newton series of the [carry-free transport](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md), now in degree $90$. For the formal $E_j$ the same coefficient estimate applies. Indeed its coefficient relative to the integral local rigidifier is in $\mathcal O[[t]]$. In the proof of the corrected-sigma estimate only integrality of this formal coefficient and the bounds on the exponential-coordinate substitution are needed. Thus $D_{E_j,j}\equiv1\bmod p$ in the restricted algebra because $E_j$ has leading term $z^j$. The same estimate shows all nonconstant coefficients of $D_{R,j}$ are in $p\mathcal O$.

For positive weights $n=ae+j$, the true wild pullback acts by $g^{\pm n}$ on the $n$th Lie coefficient; the sign is the chosen pullback convention. Formula (1), or its polynomial approximants, gives the ratio of that coefficient for $R$ and $E_j$ as $d_{j,R}(g^{\pm n}-1)$. The division is allowed because $a!(p/\beta)^a[z^{ae+j}]E_j=D_{E_j,j}(a)$ is a unit. Letting the nonnegative integers $a$ tend $p$-adically to $-j/e$ proves
$$
                   d_{j,R}(0)=
       \frac{D_{R,j}(-j/e)}{D_{E_j,j}(-j/e)} .                         \tag{4}
$$
In particular (2) is, up to the common unit for that complementary pair, the determinant of the two Newton vectors at $-h/e$ and $h/e-1$. Their arguments sum to $-1$. The basis denominators in (4) are the same for the two orders of the pair.

There is a direct approximation by the single characteristic-zero array of ordinary Taylor coefficients, in the original degree-$90$ frame. Write $c_n=[z^n]C$, $b_n=[z^n]B$. Choose integers $d>0$, $j=ae+h$ with $0<j<de$ and $a\ge0$. Put
$$
 Z_{d,j}=\frac{c_{de-j}b_j-c_jb_{de-j}}
                   {p\,d{d-1\choose a}b_{de}} .
$$
The exact Newton identity gives
$$
 Z_{d,j}=
 \frac{D_{C,e-h}(d-a-1)D_{B,h}(a)
                    -D_{C,h}(a)D_{B,e-h}(d-a-1)}
      {\beta D_{B,0}(d)}.
$$
If $p^k\mid d,j$, then $a\equiv-h/e\bmod p^k$. Also $d-a-1\equiv h/e-1\bmod p^k$, and $D_{B,0}(d)\equiv1\bmod p^{k+1}$. All evaluations on the right can therefore be replaced by their central limits modulo $p^{k+1}$, by the divisibility of the nonconstant coefficients. It follows that
$$
 M_i\equiv
 \frac{\delta u_{p,h}\beta}
      {D_{E_h,h}(-h/e)D_{E_{e-h},e-h}(h/e-1)}\, Z_{d,j}
                                                        \pmod {p^{k+1}} . \tag{5}
$$
The multiplier is a unit and is identical for $h$ and $e-h$. For example $d=2p^{2k}$, $j=h p^{2k}$ realizes the same total weight for all compatible nontrivial $h$ at once. The nontrivial moments are thus complete signed center readings of the genuine mixed pair. Formula (5) does not identify their units at different tame orbits or different study primes, and supplies no assertion of nonvanishing for the distinguished mass.
