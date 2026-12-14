# R4179 — A single hypergeometric convolution of the unprojected norm correspondences reads both original Fermat first digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-hypergeometric-convolution-of-the-unprojected-norm-correspondences-reads-both-original-fermat-first-digits.md)。以下保留全部证明正文。

# A single hypergeometric convolution of the unprojected norm correspondences reads both original Fermat first digits

Let $p=6N-1$ be a sufficiently large prime and $q=19,37$. The [unprojected genuine definite correspondences](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md) define the Fourier coefficients $a_m(F_{q,p})$ of the [actual residual form](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md) at level $27$, weight $p+3$. There is one explicit series $\mathcal K(u)\in\mathbf Q[[u]]$, independent of both colors and all study primes, for which
$$
 \frac{U_{q,p}}p=-2\,\frac{\displaystyle [u^N]\mathcal K(u)
              \sum_{j=0}^{N}a_{3j+1}(F_{q,p})u^j}
       {\displaystyle [u^N]\mathcal K(u)
              \sum_{j=0}^{N}(3j+1)a_{3j+1}(f_0)u^j}\pmod p.             \tag{1}
$$
Here $f_0=\eta(3z)^2\eta(9z)^2$ and the denominator is a unit for every such $p$. All coefficients of $\mathcal K$ through $N$ are $p$-integral. Formula (1) applies to the signed marked digits. A nonzero numerator at a given prime implies that the entire usual $p$-primary group of that original Fermat cubic is finite.

Put $E(u)=\prod_{n\ge1}(1-u^n)(1-u^{3n})$ and define
$$
 v(u)=u^{-1}\prod_{n\ge1}\left(\frac{1-u^n}{1-u^{3n}}\right)^{12},
 \qquad J(u)=-\frac{v(u)+729/v(u)+54}{108},\qquad x(u)=1/J(u).
$$
Then the kernel, whose constant term is one, is
$$
 \mathcal K(u)=E(u)^{-3}\frac{u x'(u)}{x(u)}
     \sum_{d\ge0}(-1)^d\frac{(1/3)_d(1/6)_d}{(1/2)_d^2}\,x(u)^d.       \tag{2}
$$
Only the correspondences of norm $m\equiv1\bmod3$ up to $(p+3)/2$ occur. They are computed on the original unprojected seed and divided active test at the cusp at infinity. Neither a high-weight projector nor expansions at other cusps are needed. In the effective range all such $m$ are good at $3p$ and the classical-to-definite coefficient multiplier $(m/p)m^{(p+1)/2}$ reduces to $m$.

## The full quotient at the six cusps

Work on $X=X_0(27)$, with cusp at infinity as elliptic origin. Write $s:z\mapsto z+1/3$, $w:z\mapsto-1/(27z)$. Both normalize the modular group in $\mathrm{PSL}_2(\mathbf R)$. This follows from conjugation, using $a=d\bmod3$ for a matrix of $\Gamma_0(27)$. The group $G$ which they generate acts transitively on the six cusps. Indeed $w$ joins infinity to $0$, $s$ gives the two additional representatives $\pm1/3$ from $0$, and $w$ gives $\pm1/9$ from them. The stabilizer of infinity contains $s$ of order three.

Under $z\mapsto 3z$ the two generators induce ordinary translation and the Fricke involution of level three. The modular function $v=(\eta(z)/\eta(3z))^{12}$ on $X_0(3)$ is a uniformizer of its rational function field, with a single simple pole at infinity, and Fricke interchanges $v$ and $729/v$. Indeed the eta transformation and the two cusps give these assertions. The map $X_0(27)\to X_0(3)$ given by $3z$ has degree $36/4=9$ by the modular indices. Thus $J$ displayed above, evaluated at $u=e^{2\pi i3z}$, has degree $18$. It is invariant under $G$, which has at least $6\cdot3=18$ elements, hence is the quotient coordinate. In particular every cusp has ramification index three. At the elliptic point of order three of $\Gamma_0(3)$ the value of $v$ is $-27$, as follows from $j=(v+27)(v+243)^3/v^3$ and its ramification. This formula can also be obtained by the two polar parts and finitely many Fourier coefficients; see [Elkies, the level-three model](https://abel.math.harvard.edu/~elkies/M263.12/index.html). The Fricke fixed point with $v=27$ is the image of $i/\sqrt3$ and is not an elliptic point of $\Gamma_0(3)$. Consequently the respective ramification orders on $X\to X/G$ there are six and two. They give the respective $J$ values $0$ and $-1$.

Write $\omega=f_0\,dQ/Q$ where $Q=e^{2\pi iz}$, $D=d/\omega$, and let $b$ be the [fixed projective potential](../notes/2026-12-14-one-fixed-second-order-differential-equation-reduces-both-fermat-first-digits-to-twelve-coordinates-and-computes-their-common-denominator.md). For $g\in G$ write $g^*\omega=c_g\omega$. The image of $c$ has order six: $s$ has multiplier $\zeta_3$ by the Fourier expansion and $w$ has multiplier $-1$, since it is a nonidentity involution with a fixed point. The kernel has order three and acts by translations. Divide $X$ by this kernel to form $E'$. On $E'$ take as origin the unique fixed point of a generator of the cyclic group of order six. Such a point exists uniquely since $1-\zeta_6$ is a CM unit. In coordinates $Y^2=X_1^3+C$ on $E'$ the quotient now acts by $(X_1,Y)\mapsto(c_g^{-2}X_1,c_g^{-3}Y)$. The cusp images are the two nonzero points fixed by the order-three subgroup, hence $X_1=0$. It follows from the pole at these points and the two labeled branch values that
$$
                              J=C/X_1^3 .
$$
This identification works over an algebraic closure. The eta expression already gives the descent of $J$ to $\mathbf Q$.

Write the descended differential as $a\,dX_1/(2Y)$. The potential transforms by $g^*b=c_g^{-2}b$. For example $e=\eta(3z)\eta(9z)$ and $ze$ solve $D^2S=bS$ and their two-dimensional solution space is preserved under a fractional linear change by a normalizer with $g^*\omega=c_g\omega$. Taking two derivatives gives this transformation. The only poles of $b$ are doubles at the cusps, with leading coefficient $-1/4$ in a local primitive of $\omega$. Thus on $E'$ the function $b$ is exactly $-C/(a^2X_1^2)$. In fact that function has the prescribed equivariance and double pole coefficient. A remaining simple pole would have to have leading character $c_g^{-1}$ on the order-three stabilizer, which differs from $c_g^{-2}$; a constant of the latter weight vanishes. The cusp-leading coefficient also follows at infinity from $e=Q^{1/2}(1+O(Q))$ and any invariant local primitive there.

## The exact moment recurrence

Use the trace $\tau_p(R)=\sum_{H=0}R/(DH)^3$ of the preceding comparison, where $H=A/f_0^{(p-1)/2}$ for the Hasse invariant $A$. The exact eigenvalues also give a direct proof of normalizer invariance. In compatible Hodge frames the Hasse section is preserved by a good isogeny. With the determinant-normalized slash one rescales the frame by the square root of its degree or its inverse; its $(p-1)$st power gives the same Legendre sign in either convention. Thus $A|w=(27/p)A$, while realizing $s$ by the integral matrix with rows $(3,1),(0,3)$ gives degree nine with rational square root $3$, hence $A|s=A$. We have $f_0|w=-f_0$ and $f_0|s=\zeta_3 f_0$. As $(p-1)/2\equiv2\bmod3$ this gives $s^*H=\zeta_3H$ and $w^*H=(-27/p)H=-H$. Both are exactly the multipliers of the invariant differential, so $DH$ itself is fixed and $\tau_p(g^*R)=\tau_p(R)$ without any reference to $\tau_p(1)$. This is geometric invariance over the algebraic closure of the residue field; it does not require the individual automorphisms to be rational at $p$.

Set $\mathscr L=D^2-b$ and $r=3d+1$. From $(aD)X_1=2Y$ and $(aD)Y=3X_1^2$ we obtain
$$
 a^2\mathscr L(C^d X_1^{-r})
       =2(3d+1)(6d+1)J^d+(6d+3)^2J^{d+1}.                               \tag{3}
$$
For $0\le d<N$ the input has cusp pole order $3d+1\le 3N-2$. The previous residue identity annihilates the entire left side under $\tau_p$. All the leading coefficients $(6d+3)^2$ are $p$-units. The independent [weight-two supersingular pairing](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md) gives $\tau_p(DH)\ne0$. The invariant function $DH$ has poles of order at most $(p+1)/2=3N$ at the cusps and no others, so is a polynomial of degree at most $N$ in $J$. If $\tau_p(1)$ vanished, (3) would annihilate every one of these powers and hence $DH$, a contradiction. This gives a second verification of the nonzero scalar from the [weight-three comparison](../notes/2026-12-14-one-fixed-rational-linear-functional-reads-both-moving-fermat-digits-via-the-holomorphic-line-of-a-weight-three-cm-motive.md). Induction yields
$$
 \frac{\tau_p(J^d)}{\tau_p(1)}
       =(-1)^d\frac{(1/3)_d(1/6)_d}{(1/2)_d^2}
                       \quad(0\le d\le N).                                \tag{4}
$$
In particular for every polynomial $P(J)$ of degree at most $N$, its normalized trace equals the constant term in the coordinate $x=1/J$ of $P(1/x)$ times the series in (2) before substitution. Residues are invariant under the substitution $x=x(u)$; $x(u)=-108u+O(u^2)$. This explains the logarithmic Jacobian $ux'(u)/x(u)$.

## The actual unprojected coefficients at infinity

The fixed residual form $F_{q,p}$ was constructed inside the characteristic-zero packet with prescribed local type at $3$, using its full integral Fourier lattice. Every form in the packet is $3$-new of exponent three and has zero coefficients at multiples of $3$. The normalized Fricke involution acts on the entire packet by one common sign, since the local representation at $3$ is fixed (with the same unramified twist for the given weight) and the newvector is unique. Twisting at the good primes by $\chi_{-3}$ preserves this local representation: it is induced from $K_3$ and the inducing quadratic character is trivial upon restriction to $K_3^\times$ by norm. At other primes the twist preserves spherical level. Thus the twist of each newform again has level $27$ and that same Fricke sign. The Fourier projector onto $m=1\bmod3$ is $(1+\otimes\chi_{-3})/2$ on these expansions. Call its value $F_+$. It commutes with Fricke on the packet. These verifications descend to the full integral Fourier lattice away from $2,3$.

Let $k=p+3$ and consider $R=F_{q,p}/f_0^{k/2}$. Averaging by $s$ gives $F_+/f_0^{k/2}$ because $f_0|s=\zeta_3 f_0$ and $k/2\equiv1\bmod3$. This average is also invariant under $w$. To check its sign, use the actual marked form $\theta(D_K^{p+2})$ in the same local type. Its reduction is $\Theta f_0$ and it has support $m=1\bmod3$. The function $(\Theta f_0)/f_0^{k/2}$ is a nonzero constant multiple of $DH$ with nonzero $\tau_p$ by the supersingular pairing. Invariance of $\tau_p$ forces its Fricke sign to be $+1$ as a *function*, giving the required sign on every $F_+/f_0^{k/2}$. This argument keeps the weight normalization on both the numerator and denominator. By invariance its trace is the original $\tau_p(R)$. All its poles are at the cusps and have order at most $k/2-1=3N$. As a rational function of $J$ it is therefore a polynomial of degree at most $N$.

Finally $e=Q^{1/2}E(Q^3)$ and $f_0=e^2$. At infinity this polynomial is
$$
 u^{-N}E(u)^{-p-3}\sum_{j\ge0}a_{3j+1}(F_{q,p})u^j .
$$
In characteristic $p$, $E(u)^{-p}=E(u^p)^{-1}=1+O(u^p)$, so it contributes just one to the stated constant term. Apply (4) and the change of coordinate above. The same calculation on $\Theta f_0$ gives the denominator in (1), since its coefficients are $m a_m(f_0)$. The underlying marked projection is $-2$ times the ratio with that form, proving the sign and normalization in (1). For $d\le N$ the odd factors in the denominator of (4) are at most $2N-1<p$. The integral eta products and logarithmic Jacobian after division by their fixed leading units then prove the asserted integrality of (2) through $N$.

This formula removes every prime-dependent projection coefficient from the linear combination of the genuine norm correspondences. Nonvanishing of that combination for infinitely many $p$ remains open.
