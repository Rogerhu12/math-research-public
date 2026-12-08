# R1413 — 双原高二进向量的完整四乘积与偶极原检验

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-four-complete-products-of-the-two-high-dyadic-rows-and-the-even-serre-test.md)。以下保留全部证明正文。

# The four products on the first odd three-adic projection of the two original high dyadic rows

Let \(E_c:y^2=x^3+c\), \(D=E_{-648}\), \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), and \(\omega=(-1+\delta)/2\). We use the true scalar-one old row of \(D\) in **both** coordinates of the positive binary comparison. Put \(M=\left(\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\right)\). Pull its tensor to scalar five by \(M\), apply the low odd three-adic projector in the **first** new coordinate, and average the two archimedean Hermite variables separately over \(\mu _6\). Denote the resulting entire section by \(\mathcal B(z,w)\); we use the common physical scaling on the two new arguments. In particular coefficients can be compared at any two nonnegative degrees divisible by six. We write \(\Theta_c\) for the unary section with the genuine compact lines of \(E_c\) determined below. We use fixed real Hermite normalizations wherever available; an independent multiplication of a section by a nonzero constant changes its coefficient in the identity.

There are four terms. For fixed nonzero constants \(k_0,k_1,k_2,k_3\), in the stated order of the two axes,
\[
\begin{aligned}
 \mathcal B(z,w)={}& k_0\Theta_{-200}(z)\Theta_{-45000}(w)
                  + k_1\Theta_{-20000}(z)\Theta_{-450}(w)\\
                  &+ k_2\Theta_{250}(z)\Theta_{36000}(w)
                  + k_3\Theta_{160}(z)\Theta_{56250}(w).                   \tag{1}
\end{aligned}
\]
The first two terms have even dyadic vectors in both coordinates and odd five-adic vectors. The last two have both parities reversed. Each constant is the product of the common nonzero three-adic overlap, the two explicit Fourier contractions described below, and the normalizing factors of the indicated pure vectors. The three last products at the center must sum to zero. A physical divisibility on the original single row \(D\) does not separately impose that divisibility on either of the odd dyadic terms. We first describe why this particular second high row enters the even polar test. [Original binary change and local normalizations](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md), [same full first three-adic projector for two old vacua](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md).

## The even simple poles and their actual two-adic components

On \(E=E_1\) use \(dz=dx/(2y)\). In \(H^0(2[O])\) write \(X=\sigma^2x,\ S=\sigma^2\). Let \(R=\Omega/3\) be the original point on the high three-adic orbit; \(x(R)^3=-4\). Take \(H=X^2S^2=\sigma^8x^2\). The fully normalized vacuum sections in degree eight satisfy
\[
 \begin{aligned}
 G_{-8}(w)&=X(w)X(\delta w)=H(w)\bigl(x(w)^2+4/x(w)\bigr),\\
 G_1(2w)&=X(2w)=H(w)\bigl(x(w)^2-8/x(w)\bigr),\\
 H/x&=(G_{-8}-G_1(2\,\cdot))/12.                                    \tag{2}
 \end{aligned}
\]
The first equality follows by telescoping \(X(w)=\sigma(\delta w)/(\delta\sigma(w))\); the second is the Weierstrass doubling formula. In the physical scalar-one coordinate both vacua acquire precisely the same reduced translate \(\mathcal T_{-R}^{8}\) and argument \(3z\). The values of the constants relating these two entire functions to the original finite vectors can be different; (2) fixes them by the displayed vacuum formulas. The six old center labels average the six rotations of each such single-center function. [Complete scalar-one centers, equations (2), (3) and (6)](../notes/2026-12-08-the-two-six-element-graphs-and-the-rank-zero-sections-at-the-original-three-division-point.md).

In particular (2) gives a genuine centered arithmetic test on the even meromorphic row \(1/x\) with its two opposite residues. Set \(q=-R,\ F_0=x^2-8/x\), and \(L_n(F)=j_n(\mathcal T_q^8(HF)(3z))\) with \(j_n\) the complete \(n\)-th invariant derivative at zero. Then for \(6\mid n,\ F=1/x\),
\[
 L_n(F)-\frac{F(q)}{F_0(q)}L_n(F_0)=L_n(x^2+4/x)/12.                \tag{3}
\]
Here \(F_0(q)=-12/x(q)\). The right side is the original \(D\) Hermite row up to a fixed nonzero scalar. This retains the full varying derivative of the true \(E_{81}\) reference in the left side. For the physical divided jets at \(n=p+1\) the entire equality can be divided by \(p\). The independent two-axis Serre test uses the second variable in degree two, with its specified first variable and slopes \(12,-6\); its evaluation is a different operation. [The two original Serre classes, equations (1)–(6)](../notes/2026-12-08-the-two-physical-serre-classes-on-the-full-degree-two-test-space.md).

For precision one can determine the entire degree-two contribution before applying \(M\). In the degree-eight frame \(\sigma^8P(x)\), the lift of translation by \((a,0)\), \(a^3=-1\), which fixes pullbacks from degree two under \([2]\), acts by
\[
     P(x)\ \longmapsto\
     \frac{(x-a)^4}{9a^4}
        P\left(a+\frac{3a^2}{x-a}\right).
\]
Indeed the translated \(x\)-coordinate is the argument shown, and \(S_{(a,0)}^8/\sigma^8=(x-a)^4\). The scalar is fixed by \([2]^*X\), whose monic polynomial \(x(x^3-8)\) has value \(9a^4\) at \(a\). These are the coherent deck lifts because each fixes the nonzero pullback section. Average all four deck elements. Applied to \(H/x=\sigma^8x\), this gives a \(\mu _6\)-invariant pullback, hence a multiple of \([2]^*X\): the other basis vector \([2]^*S\) has nontrivial angular character. Its leading \(x^4\) coefficient is \(\tfrac14\sum_{a^3=-1}a/(9a^4)=-1/12\). The complementary projection is thus \(G_{-8}/12\). Translating both degree-eight expressions beforehand transports this deck decomposition with its original commutator phases. In the known 27-term comparison, using (2) in the *first* factor and keeping the second reference simply recovers the already present rank-two row \(E_{-200}\) after centering. To access the complementary high component also in the second old coordinate one must deal with the actual two-high tensor.

## Complete dyadic projections

Adopt the scalar-five Schrödinger notation \(D_vD_w=\psi_2([v,w]/2)D_{v+w}\), with \([a+b\delta,c+d\delta]=15(ad-bc)\). In the half-integral vacuum \(V\) use \(u=e_0-c e_1\), \(e_0(t)=(-1)^t{\bf1}_{\mathbf Z_2}(t)\), \(e_1={\bf1}_{1/2+\mathbf Z_2}\), \(c=(1+\sqrt3)/\sqrt2\). The vacuum is fixed by \(D_{2\mathcal O_2}\), and the genuine \(\omega\)-operator fixes \(u\). In the input both high changes are \(\frac12\sum_{g\in\mu _6}D_{g/2}\) applied in scalar one to its corresponding vacuum. The transformation of the two vacuum factors by \(M\) gives \(u\otimes u\), including the signs on the mixed integral/half-integral cosets. The complete transformed double-high vector is therefore
\[
 \tfrac14\sum_{g,h\in\mu _6}
       D_{(g-2h)/10}u\otimes D_{(2g+h)/10}u .
\]
In each factor multiplication of the displacement by 5 changes it by an element of \(2\mathcal O_2\) lying on the same rational line, with zero alternating pairing. Each summand, with this replacement and then with its two Weyl factors separated, is exactly
\[
  \psi _2([g,h]/2)\,
       D_{g/2}D_{-h}u\otimes D_{h/2}D_gu .                             \tag{4}
\]
Both half-products have the same sign, and both contribute \(\psi_2([g,h]/4)\). Their product is essential for the two odd global rows.

Take \(g_j=\omega^j,\ j\in\mathbf Z/3\), \(I_j=D_{g_j}|_V\), and \(H_j^\pm=D_{g_j/2}\pm D_{-g_j/2}\) on \(V\). The operators \(I_j\) are involutions, and \(D_{-g_j}|_V=I_j\). Two distinct \(I_j,I_k\) anticommute: their commutator is \(\psi_2([g_j,g_k])=-1\). Conjugating the vacuum by the genuine \(\omega\)-action permutes \(I_j,H_j^\pm\) cyclically. The three half-cells labeled by \(j\) are mutually orthogonal. In the vacuum basis \(I_0\) is \(\operatorname{diag}(1,-1)\) up to a simultaneous sign convention; its two eigencomponents in \(u\) are nonzero. We take the convention of \(D_1 e_0=e_0,\ D_1 e_1=-e_1\). Write \(E_j=H_j^+u,\ O_j=H_j^-u\). Both are nonzero since \(H_j^\pm=D_{g_j/2}(1\pm I_j)\); the even and odd subspaces of each half-cell have dimension one. No division by their norms is implicit below.

Sum the two independent signs on \(g,h\) in (4). If \(j=k\), the phase is one, and \(H_j^+I_j=H_j^+\). The resulting even-even vector is \(\frac14\sum_j E_j\otimes E_j\). If \(k=j+1\), \([g_j,g_k]=15/2\); for \(k=j-1\) its negative occurs. Put \(\iota_2=\psi_2(15/4)\), a primitive fourth root of unity. A sign change in exactly one label multiplies this phase by \(-1\). Thus off-diagonal cells produce only odd-odd vectors. For \(k\ne j\) there is a scalar \(b_{k-j}\ne0\) with \(H_j^-I_ku=b_{k-j}O_j\). Indeed \(I_k\) exchanges the two eigenspaces of \(I_j\), so \((1-I_j)I_ku\ne0\), and the image line is fixed; covariance gives the dependence on \(k-j\) alone. In particular the product of the two scalar coefficients is \(b_+b_-\) for either cyclic ordering. The remaining vector is
\[
 \frac{\iota_2 b_+b_-}{4}
    \sum_j(O_j\otimes O_{j+1}-O_j\otimes O_{j-1}).                     \tag{5}
\]
For each of \(V_j=E_j,O_j\) choose Fourier lines \(V[k]=\sum_j\omega^{-kj}V_j\). The even contraction has coefficient \(1/12\) on each \(E[k]\otimes E[-k]\). On \(O[k]\otimes O[-k]\) the coefficient of (5) is
\(\iota_2b_+b_-(\omega^{-k}-\omega^k)/12\).
Thus both nontrivial inverse cubic pairs occur in the odd block; its trivial cubic pair vanishes identically. Changing all character labels by inversion exchanges the two nontrivial lines without changing their supports.

These are full dyadic torus statements. On \(T_2=K_2^1\cap(1+4\mathcal O_2)\) a high vector in the half-cell \(g_j/2\) has the vacuum scalar times its stabilizer phase: \((t-1)g_j/2\in2\mathcal O_2\). This phase is independent of \(j\), since norm and the alternating form are invariant under the unit rotation, and it is unchanged by the sign in \(H_j^\pm\). The remaining part of \(T_1=K_2^1\cap(1+2\mathcal O_2)\) is generated modulo \(T_2\) by \(-1\). Indeed the linear trace of the residue of \((t-1)/2\) is zero in \(\mathbf F_4\) and its two possible values are represented by \(1,-1\) in \(T_1\). Thus the common principal part and the two sign parities, together with the exact spectrum at \(\omega\), determine the full compact character. No unexamined wild dyadic lines remain.

## The complete projections at three and five

The two scalar-one high rows at 3 coincide. Replacing the old reference \(E_{81}\) by \(D\) retains this local row: their ratio of coefficients is \(-8=(-2)^3\), and \(-2\) is a square in \(\mathbf Q_3\). Both inputs give \(\sum_{g\in\mu_6}f_{(\delta/9)g}^{(1)}\). Consequently the previously computed 27-term first low odd projector applies unchanged. In the first new coordinate it selects \(\sum_{e=\pm1}e f_{-e/3}^{(5)}\); in the second it selects \(\sum_{k\in\mu_6}\xi'(k)f_{(\delta/9)k}^{(5)}\), \(\xi'(-1)=-1,\ \xi'(\omega)=\omega^2\). Its full overlap in the old vacuum norm is \(6(\psi_3(1/6)-\psi_3(-1/6))\). Relative to the displayed nonunit-length output rows one divides this overlap by their product of squared norms to obtain the projection coefficient. All four outputs use the same choice. This retains the nonintegral old centers and their half-pairing, including the local character on the ramified uniformizer in the underlying splittings. The surviving old pairs are the two graphs \(h/g=-\omega,-\omega^2\). All their entries have nonzero unit labels.

At 5 both old inputs are spherical. In the scalar-five finite model the transported vector is \({\bf1}_{i=-2j}\) on \(\mathbf F_5^2\). Write \(Jv(i)=v(2i)\). The finite Weil cubic has two distinct odd lines and three distinct even lines; its real and imaginary parts are commuting symmetric real matrices, so each admits a real eigenvector. Its \(J\) conjugates the cubic spectrum; the full principal subgroup is trivial on this finite model. For every real eigenvector \(v\), the contraction with \(Jv\otimes v\) equals \(\sum_jv(-4j)v(j)=\sum_jv(j)^2>0\). Distinct partners have zero contraction by cubic covariance and orthogonality within the fixed parity. Thus in the output normalization \(Jv\otimes v\) the projection coefficient is \(1/\|v\|^2\), where \(\|v\|^2=\sum_j v(j)^2\); if the sign of an odd \(Jv\) is reversed its coefficient changes with it. Both three-adic waves are odd, all spherical factors at good primes are even, and the archimedean degrees are multiples of six. The rational \(-1\) relation in each coordinate pairs the even-even dyadic sector with the two odd five-adic lines and the odd-odd dyadic sector with the three even five-adic lines. One can fix all common genuine-splitting signs by comparison with the exhibited pure \(E_{-200}\) and \(E_{-45000}\) component, then apply the relative quadratic twist below. [Complete odd five-adic contractions](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md), [complete even five-adic contractions](../notes/2026-12-08-the-eight-rank-zero-products-in-the-even-parts-of-the-positive-binary-comparison.md).

For completeness identify the global labels, not only the supports of the finite Fourier vectors. In the even dyadic sector let \(a,c\in\mathbf Z/3\) be the exponents of 2 and 5 in the cubic parameter of the first component. Use the conventional bases \(0,1,2\) for these exponents. Both coordinates retain the high quadratic \(-8\), and the total dyadic and five-adic cubic exponents are zero. The two-coordinate three-adic cubic exponents are \(0,1\), respectively: the first has the low \(E_{25}\) line, the second the high \(E_{5625}\) line. Hence the first parameter is \(u_1=2^a5^c\) and the second is \(u_2=3\cdot2^{[-a]_3}5^{[-c]_3}\), up to rational cubes. Here \([b]_3\) is the representative \(0,1,2\). At 3 matching the first compact line requires \(u_1/5\) to be a local cube, i.e. \(a-c=-1\bmod3\) since 2 and 5 are inverse modulo \(\pm1\) in \((\mathbf Z/9)^\times\). Then the second parameter automatically agrees locally with \(75\) modulo cubes. These assertions check the full characters at 3. At 5 the odd block has \(c=1,2\); at 2 the matching genuine character of \(\omega\) is fixed by the principal rational \(\omega\), since the twist is trivial on finite unit groups outside 2 and 5 and is trivial at 3. The two reciprocal dyadic lines in (4) occur for \(a=0,1\). We take the common spherical vectors at the other primes, retaining their primitive Hecke factors. The resulting coefficients \((-8u_1^2,-8u_2^2)\), modulo rational sixth powers, are \((-200,-45000)\) and \((-20000,-450)\).

In the odd dyadic sector the quadratic twist changing both local parities and retaining the entire ramified type at 3 is the rational twist by \(-5\) in each factor. More explicitly its induced torus character at each finite place sends \(t=b/\bar b\) to the quadratic character of \(N(b)\) for \(\mathbf Q(\sqrt{-5})/\mathbf Q\); changing the preimage by a rational scalar has no effect. At \(t=-1\) one may take \(b=\delta,\ N(b)=3\). The local values at 2 and 5 are both \(-1\), from the quadratic Hilbert symbols \((-5,3)_2=-1,\ (-5,3)_5=(3/5)=-1\). At 3 the element \(-5\) is a square. At 2 any \(t\in T_2\) has Cayley parameter \((t-1)/(t+1)=2b'\delta,\ b'\in\mathbf Z_2\); its Hilbert-90 representative \(1+2b'\delta\) has norm \(1+12b'^2\equiv1\bmod4\), on which this quadratic is trivial. At 5 the character is trivial on the principal subgroup. Its value at the order-three element \(\omega\) is one. Thus relative to the previous sector this twist has exactly the required changes on the full compact torus at each place.

The five-adic even lines now allow \(c=0,1,2\). The condition \(c=a+1\) at 3 still applies. The odd dyadic anti-symmetric matrix (5) requires \(a\ne0\): the missing trivial Fourier component is exactly the cubic-trivial twist, since the new quadratic has trivial value on \(\omega\). The orientation of the two inverse nontrivial cubic labels follows as before from the rational \(\omega\) constraint and the specified first low line. Equivalently, starting with the known first type \(E_{-200}\), a change \(a\) multiplies its cubic parameter by a power of \(10\), a cube in \(\mathbf Q_3\); at 5 its restriction changes the cubic by that exponent and at 2 by the forced inverse. Both even and odd dyadic spectral blocks are invariant under simultaneous rotations; hence the second label is the inverse. This leaves \((a,c)=(2,0),(1,2)\), with coefficients \(1000u_i^2=(-8)(-5)^3u_i^2\), i.e. \((250,36000),(160,56250)\) after rational-sixth-power reductions. For \((a,c)=(0,1)\) the proposed pair \((25000,360)\) has coefficient zero already at 2. This also explains why merely restricting the global parity without performing the odd dyadic Fourier contraction would spuriously give a fifth term. Since \(h_K=1\), matching all compact local conditions and the real type leaves no additional unramified finite class character in either unary representation. The unramified good split Hecke factors belong to the primitive character associated with the indicated rational curve.

Combining (4), (5), and these good and bad local computations proves (1). More explicitly, normalize each dyadic Fourier vector by the displayed \(E[k]\) or \(O[k]\) and the paired five-adic vectors by \(Jv,v\). Before independently rescaling the two unary functions, the coefficients are the common three-adic projection coefficient times \(1/(12\|v\|^2)\) in the two even sectors; in the two odd sectors this is multiplied by \(\iota_2b_+b_-(\omega^{-k}-\omega^k)\) with their respective nontrivial \(k\). The factors \(b_{\pm}\) were fixed as ratios in the *same* vacuum basis, so this formula does not treat the two odd coefficients as independent arbitrary signs. The centers of the actual scalar-one degree-72 inputs are the high functions \(U(gz)\) with \(U(0)=0\) for every \(g\in\mu_6\). Pulling the three-adic projector back first to its two old six-element graphs thus gives \(\mathcal B(0,0)=0\) term by term. The two and five projections above exhaust exactly the components which survive global theta evaluation, so
\[
 k_1\Theta_{-20000}(0)\Theta_{-450}(0)+
 k_2\Theta_{250}(0)\Theta_{36000}(0)+
 k_3\Theta_{160}(0)\Theta_{56250}(0)=0.                              \tag{6}
\]
The omitted \(k_0\) contribution has \(\Theta_{-200}(0)=0\). Each of the three displayed contributions is nonzero.

## Exact rank and central-value checks

The following are the outward-rounded intervals on the original models. All eight root numbers are \(+1\) and all eight rational torsion orders are one. For \(E_{-200}\) the displayed two-descent bounds are attained by \((6,4)\) and \((9,23)\); the interval contains zero, and the analytic rank-zero theorem and its positive algebraic rank give \(L(E_{-200},1)=0\).

| \(c\) | Conductor | Cremona label | Two-descent bounds | Interval for \(L(E_c,1)\) |
|---:|---:|---|---|---|
| \(-200\) | 43200 | 43200kl1 | \([2,2]\) | \([-0.000000000001,0.000000000001]\) |
| \(-45000\) | 388800 | 388800o1 | \([0,0]\) | \([2.443322977025,2.443322977026]\) |
| \(-20000\) | 43200 | 43200kd1 | \([0,0]\) | \([4.195359916437,4.195359916438]\) |
| \(-450\) | 388800 | 388800jt1 | \([0,0]\) | \([2.631989890327,2.631989890328]\) |
| \(250\) | 43200 | 43200ct1 | \([0,0]\) | \([3.351961352169,3.351961352170]\) |
| \(36000\) | 388800 | 388800oj1 | \([0,0]\) | \([4.392311933709,4.392311933710]\) |
| \(160\) | 43200 | 43200dv1 | \([0,0]\) | \([1.805395454189,1.805395454190]\) |
| \(56250\) | 388800 | 388800jx1 | \([0,0]\) | \([2.038730602524,2.038730602525]\) |

The [successful GitHub Actions job](https://github.com/Rogerhu12/math-research-public/actions/runs/48076404370/job/147512464081) ran the independent [fixed-pair workflow at commit 2d6106a1a4d10ae27f166400996f2fef188b79a5](https://github.com/Rogerhu12/math-research-public/blob/2d6106a1a4d10ae27f166400996f2fef188b79a5/.github/workflows/rank2-double-high-cubic-packet.yml). It uses PARI 2.15.4, pari-elldata 0.20210301-1, and the [exact conductor, descent and interval routines](../scripts/certify_fixed_sixteen_cubic_packet.py) with SHA-256 f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab. The outward-rounded rational arithmetic library has SHA-256 7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5. After Tate's algorithm the calculation uses \(8(\lfloor\sqrt N\rfloor+1)\) exact Hecke coefficients and bounds the whole tail by \(4q^{T+1}/(1-q)\), \(q=\exp(-2\pi/\sqrt N)\). The nonzero central values therefore certify seven nonzero genuine theta masses via the primitive central-value formula on their full compact lines. In particular both odd dyadic products in (6) contribute. Their derivatives and all their other Hermite coefficients are still separate terms on the right side of (1); (6) alone gives no common bound on a nonconstant physical coefficient or any new infinite-prime usual-primary assertion.
