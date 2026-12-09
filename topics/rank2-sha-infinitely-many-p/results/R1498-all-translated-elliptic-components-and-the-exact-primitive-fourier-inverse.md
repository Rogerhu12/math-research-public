# R1498 — 原两theta图的全部平移椭圆分量及primitive Fourier逆的精确整分母

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-translated-elliptic-components-and-the-integral-fourier-inverses-of-the-two-original-theta-graphs.md)。以下保留全部证明正文。

# All translated elliptic zeros of the two original theta graphs and the integral inverse on a primitive additive Fourier orbit

Use the original positive binary theta graphs in degree $(72,72)$ for $E:y^2=x^3+1$, with $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, period lattice $\Lambda=\Omega\mathcal O_K$ and $R=\Omega/3$. We take the actual finite phases of [the two conditional identities](R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md). The points $gR$, $g\in\mu_6$, are all distinct in $E[3]$ and exhaust the complement of $E[\delta]$; each $\mu_3$-orbit is a single coset of $E[\delta]$. The coordinate vectors below are columns in the analytic arguments. Thus $(2,1)=B^t(0,1)$ for the matrix $B=(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix})$ acting on the measures.

The two entire sections, up to nonzero scalar, are
$$
 H_i(z_1,z_2)=\sum_{g\in\mu_6}\sum_{j=1}^2 c_{i,j}\,
       U(gz_1)V_i(-\omega^j g z_2),\quad
 (c_{X,1},c_{X,2})=(\omega^2,-\omega),\quad
 (c_{S,1},c_{S,2})=(\omega,-\omega^2).
$$
Write $G=\sigma^8x(x^3+4)=\sigma(3z)/(3\sigma(z))$, $X=\sigma^2x$, $S=\sigma^2$. Their zero divisors on $E$ are respectively $E[3]-[0]$, $E[\delta]-[0]$ and $2[0]$, where a finite subgroup in a divisor denotes the sum of all its points. They are invariant under $\mu_6$ except that $S(gz)=g^2 S(z)$. In the common reduced Weyl convention $U(z)$ is a nonzero multiple of $(T^8_{-R}G)(3z)$, and $V_i(z)$ of $(T^2_R Y_i)(6z)$ with $Y_X=X,Y_S=S$. In particular with $S_T(z)=\exp(-\bar T z/A_\Lambda)\sigma(z+T)/\sigma(T)$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$, we have
$$
 U/U'(0)=\sigma(9z)/(9S_{-R}(3z)),\quad
 V_X/V_X(0)=S_{\delta R}(6\delta z)/S_R(6z),\quad
 V_S/V_S(0)=S_R(6z)^2.                                           \tag{1}
$$
All these are the original marked analytic functions, including their linear exponential rigidifications. We classify the zero lines of the complete sums.

## The classification with arbitrary transverse marking

Every translate of an elliptic curve in $E^2$ can be parameterized as $(P+uz,Q+vz)$ for primitive $u,v\in\mathcal O_K$ and $P,Q\in E(\mathbf C)$. Indeed the connected subgroup is isogenous to $E$ by a nonzero coordinate projection, and the endomorphism ring is the principal ring $\mathcal O_K$. Neither $P$ nor $Q$ needs to be torsion. The complete lists, with the order of a component in the divisor, are as follows.

| Source | Line | Multiplicity |
|---|---|---|
| $H_X$ | $z_1=P$, $P\in E[3\delta]$ | $1$ |
| $H_X$ | $z_1-2z_2=N$, $N\in E[\delta]$ | $1$ |
| $H_S$ | $z_1=P$, $P\in E[3\delta]\setminus E[\delta]$ | $1$ |
| $H_S$ | $z_1=P$, $P\in E[\delta]$ | $2$ |

First take $uv\ne0$. Use the parameter $Z=3z$ and put $A=3P$, $B_0=6Q$, $r_g=g^{-1}R$, $h=-\omega^j g$. On this line each summand, up to a nonzero scalar and a common linear exponential, is
$$
                  (T^8_{A-r_g}G)(uZ)\,(T^2_{B_0+r_h}Y_i)(2vZ).   \tag{2}
$$
Indeed one first writes the two original shifts as reduced translates, rotates their labels by $g^{-1},h^{-1}$ and composes with the shifts $A,B_0$. The Weyl products contribute scalar phases, including the $h^2$ for $S$. The multiplier from replacing ordinary translation by $A,B_0$ with reduced translation is common to all terms, since their degrees are the same. We only use ratios of the individual scalars at a place where they are fixed by the original identity at mark zero.

Period translation in the variable $Z$ separates (2) by its flat character. Relative to the common factors from $A,B_0$, its label is
$$
     -8\bar u\,r_g+4\bar v\,r_h
        =(\bar u-\omega^{-j}\bar v)g^{-1}R\quad\text{in }E[3].
                                                                    \tag{3}
$$
Here dualizing the map $[u]$ applies $[\bar u]$ to the label. Section automorphy gives actual distinct period characters for distinct labels. After passage to a common sublattice, averaging their finite character projections forces every separate block to vanish if the whole restriction does.

If $\delta\mid v$, then $u$ is a unit at $\delta$ and the two coefficients of $g^{-1}R$ in (3) coincide and are units of $\mathcal O_K/(3)$. Thus each block has both $j$ with just one $g$. The first factor is common. The second has two different translated divisors: the two centers differ by a nonzero point of $E[\delta]$, which preserves neither the two-point divisor $E[\delta]-[0]$ nor $2[0]$. The pullback by $[2v]$ is surjective, so the two nonzero sections cannot cancel identically on the line.

Next suppose $\delta\nmid v$. The two coefficients in (3) are distinct, since their difference is a unit times $\delta\bar v$ modulo 3. In a given block a specified $g$ therefore occurs at most once. For this $g$ specialize $uZ=-A+r_g$. Its own first factor is nonzero; that of every other $g'$ in the block vanishes, since $0\ne r_g-r_{g'}\in E[3]$. For each $g$ and each of its two $j$ the associated second factor must consequently vanish on the whole fiber of $[u]$ over $-A+r_g$.

For $S$ this demands simultaneously $2vZ+B_0+r_{h_1}=2vZ+B_0+r_{h_2}=0$ for the two distinct points $r_{h_1},r_{h_2}$, impossible. For $X$ each must belong to $E[\delta]\setminus\{0\}$. The image of $\ker[u]$ under $[2v]$ must be trivial: no translate of a nontrivial subgroup can be contained in these two points, whose difference has order three. Therefore $[2v]$ factors through $[u]$, so $k=2v/u\in\mathcal O_K$. The two distinct second values now exhaust $E[\delta]\setminus\{0\}$. Summing them and using $r_{h_1}+r_{h_2}=r_g$ gives
$$
                   2(B_0-kA)+(2k+1)r_g=0\qquad(g\in\mu_6).
$$
Comparing $g$ and $-g$ shows $(2k+1)R=0$, hence $k\equiv1\bmod3$, because $R$ has exact $\mathcal O_K$-annihilator $(3)$. The displayed equation gives $2(B_0-kA)=0$, and the condition on a single second value puts $B_0-kA$ in $E[3]$. Thus $B_0=kA$.

Since $u,v$ are now units modulo $\delta$ with $u\equiv2v\bmod3$, the two coefficients in (3) are units. Each of the six blocks contains just two terms with different $g$ and different $h$, of the same sign modulo $\mu_3$ in either variable. In their first divisors the full coset of $E[3]$ is the same, with two different omitted points. In their second divisors the full coset of $E[\delta]$ is the same, again with different omitted points. Equality of the two product divisors therefore identifies a difference of fibers of $[u]$ with a difference of fibers of $[2v]$, up to sign. The positive and negative fibers on either side are disjoint. Equality of effective positive parts identifies two cosets of the kernels and hence identifies the kernels themselves. It follows that $k$ is a unit. The only element of $\mu_6$ congruent to $1$ modulo $3$ is $1$. We have proved $u=2v$ and $3P=6Q$.

Such a line can be written $(N+2z,z)$ with $3N=0$. At $N=0$ the entire restriction vanishes by the complete first $E_{-200}$ factor of [the binary comparison](R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md), hence the two nonzero products in each block cancel with their actual scalar phases. Translation by $N\in E[3]$ in the native first slot multiplies $U(gz)$, relative to the same common fiber identification, by the deck character of the $[3]$ pullback of $T^8_{-r_g}G$. Two such scalars have quotient $e_3(N,r_g-r_{g'})^{\pm8}$, with the common sign depending on the order convention for the Weil pairing. In each pair the difference $r_g-r_{g'}$ generates $E[\delta]$. Its annihilator for the alternating nondegenerate pairing on $E[3]$ is that same line. Hence all six pair cancellations persist exactly for $N\in E[\delta]$. This proves the oblique part of the table with all phases relevant to vanishing retained.

## The two coordinate directions and the normal multiplicities

On a line $z_1=P$ the six second waves $V_i(hw)$ have independent deck characters: their classes before pullback by $[6]$ are the six distinct $2r_h$ in $\operatorname{Pic}^0(E)[3]$. Evaluation of the whole sum therefore requires
$$
 U(\omega gP)=c\,U(gP)\quad(g\in\mu_6),\qquad
                    c=\omega^2\ (X),\quad c=\omega\ (S).           \tag{4}
$$
If $9P\ne0$, the values $U(gP)$ are nonzero. Applying (1) shows that $S_{-\omega^2R}(3gP)/S_{-R}(3gP)=\omega/c$ at every $g$. The sigma addition identity gives
$$
 S_T(t)S_T(-t)=\sigma(t)^2\{x(t)-x(T)\};
$$
the exponentials cancel and the value at zero fixes the normalization. Thus
$$
 \frac{x(3gP)-\omega^2x(R)}{x(3gP)-x(R)}=(\omega/c)^2 .
$$
There is no pole in this case. Since $x(R)\ne0$, the ratio cannot be 1. Comparing $g$ and $\omega g$ now forces $x(3P)=0$ and the ratio $\omega^2$. For (4) the right side is respectively $\omega$ or $1$, a contradiction. If $9P=0$ but $3P$ belongs to the six high points $gR$, precisely one value $U(gP)$ is nonzero: this follows either by cancellation in (1) or by the divisor $E[3]-[0]$ of $G$. It violates (4). The remaining possibilities are exactly $3P\in E[\delta]$. There all six values are zero, proving the stated coordinate components.

For the opposite direction $z_2=Q$ use the six independent first waves $U(gz)$, distinguished before the $[3]$ pullback by their six flat marks $-8r_g$. Their equations give $V_i(\omega gQ)=c_i V_i(gQ)$ with $c_X=\omega$, $c_S=\omega^2$. All these values would have to be nonzero: a zero propagates around its $\mu_3$-orbit, but the three distinct shifts $r_h$ in that orbit cannot all lie in a translate of the two points $E[\delta]\setminus\{0\}$ or of the single zero of $S$. In particular $t=6gQ$ cannot satisfy $x(t)=x(R)$, since for such a point one of the zero values occurs. Put $R_0(t)=S_{\omega^2R}(t)/S_R(t)$. In the $X$ expression in (1) the numerator is rotation-invariant, since $\omega\delta R=\delta R$ on $E$. The equation on the opposite points therefore forces
$$
                (x(t)-\omega^2x(R))/(x(t)-x(R))=\omega .
$$
At $t=0$ on $E$ the ratio is 1. Comparing $t$ and $\omega t$ at a finite $x$ forces $x(t)=0$, which gives the different value $\omega^2$. For the $S$ expression the condition is $R_0(t)^2=\omega^2$. Its product with the condition at $-t$ puts the same displayed rational ratio in $\{\omega^2,-\omega^2\}$. The point at infinity is again impossible. If $x(t)\ne0$, the ratio cannot equal $\omega^2$, so it would have the fixed value $-\omega^2$ on all rotations; subtraction again forces $x(t)=0$. Thus only $6Q\in E[\delta]\setminus\{0\}$ requires checking.

Choose a lift $t=6Q$ there. Then $\lambda=(\omega-1)t$ is a period not divisible by $\delta$ in $\Lambda$. By the usual period law of the reduced sigma function the squared ratios $S_R(\omega gt)^2/S_R(gt)^2$ at $g$ and $-g$ have quotient
$$
 \exp\!\big(4(\overline{g\lambda}\,R-\overline R\,g\lambda)/A_\Lambda\big)
                         = e_3(R,g\lambda/3)^{\pm4}.
$$
The common lattice sign, the norm term and the bilinear term in $gt,g\lambda$ cancel in this quotient. The six $g\lambda$ span $\Lambda/3\Lambda$ because $\lambda$ is a unit there. Nondegeneracy of the pairing contradicts the requirement that all squared ratios equal the same $c_S$. Thus neither graph has a component in this second coordinate direction.

It remains to check the multiplicities on the lines just found. For $3P\in E[\delta]$ the first derivative at $gP$ is proportional to $\sigma'(9gP)/S_{-R}(3gP)$. The numerator is unchanged under all rotations, by $\sigma(gz)=g\sigma(z)$. If $3P$ is nonzero in $E[\delta]$, taking the first normal derivative inserts a factor $g$ into the six first values in (4). A necessary condition for its cancellation would make $S_{-\omega^2R}(3gP)/S_{-R}(3gP)$ constant over all $g$. Comparing $g$ and $-g$ by the same quasi-period computation gives the character $e_3(-R,g\lambda/3)^{\pm2}$, with $\lambda=(\omega-1)3P$ again a unit modulo $\delta$. Such a constant is impossible. These 24 components are simple for both graphs.

At $P\in E[3]$ the actual first reduced translate sends each $U(gz)$ to $\epsilon_g U(gz)$ up to a common scalar, with $\epsilon_g=e_3(P,-r_g)^{\pm8}$. Thus the first derivative in the $g$ term is proportional to $g\epsilon_g$. For $X$ equation (4) would require $\epsilon_{\omega g}/\epsilon_g=\omega$ for every $g$, impossible since the ratio is inverted by negation. For $S$ it requires this ratio to be 1, precisely $P\in E[\delta]$. At these three points the second derivative is proportional to $g^2\epsilon_g$, which no longer satisfies (4); $U''(0)\ne0$ by (1), or by the actual expansion in the [ordinary column calculation](../notes/2026-12-09-the-native-ordinary-column-measure-and-the-complete-elliptic-directions-of-its-first-unit-mask.md). This gives exactly multiplicity two. Reduced and ordinary translation give the same order since their exponential factors are nonzero.

On the oblique lines the unshifted restriction has transverse multiplicity one: the sixth Taylor polynomial of $H_X$ has the simple factor $z_1-2z_2$ with its other factors nonzero on that direction away from the origin. At $N\in E[\delta]$, the same order also follows directly from the raw projection. On passing to the binary output chart the shift $(N,0)$ becomes $(-N,N)$, since $B^t(-N,N)=(N,0)$ on 3-torsion. This is the full reduced shift, up to a common harmless scalar. The first-coordinate subgroup $E[\delta]$ in that chart acts trivially on the raw output: its three operators are the $D_{4e}^{(5)}$ of the first average in (6) of the binary proof. They fix the entire selected first low space and their average is already part of the 27-point projector. The remaining shift acts only on the complementary coordinate, so it preserves transverse order.

These verifications identify the true first logarithms on the listed affine components. At each native first mark with $3P\in E[\delta]$, translating $U(gz)$ changes its underlying degree-eight mark to $3gP-R\in -R+E[\delta]$, exactly the three rotations of $-R$. The Weyl factor is constant after reduced translation. Hence every translated first factor is a scalar multiple of a sixth-root rotation of the original $U$, and the bad condition of $E_{-648}$ annihilates its full first logarithm for every complementary test. In the binary chart all three oblique marks leave only a complementary translation, as above, so the same full conditional first logarithm is annihilated by the original bad condition of $E_{-200}$. An additional translation along a listed line only reparametrizes its complementary section. These are statements for reduced theta translates on a common integral prime-to-$p$ level where the ordinary measure is defined. The two reference factors in the centered output for $H_S$ have not been removed by this calculation.

## Positive residual sections and torsion evaluations

The table gives entire theta sections $R_X,R_S$ by the exact divisions
$$
 H_X=\sigma(3\delta z_1)\sigma(\delta(z_1-2z_2)) R_X,\qquad
 H_S=\sigma(3\delta z_1)\sigma(\delta z_1) R_S .                    \tag{5}
$$
They have no translated elliptic component in their divisors. Subtracting the two polarized pullbacks from $72I$ gives their positive Hermitian matrices
$$
           \begin{pmatrix}42&6\\6&60\end{pmatrix},
                       \qquad \begin{pmatrix}42&0\\0&72\end{pmatrix}.
$$
The lattice signs of the two sigma factors in either denominator agree, since $3\delta\equiv\delta\equiv1\bmod2$ and the other coefficient in the oblique linear form is even. Their product therefore has trivial semicharacter. The quotients have algebraic Taylor coefficients in the common algebraic differential normalization: the original germs do, their denominators have algebraic Taylor coefficients, and the known divisibilities make formal division over the same number field legitimate. Their orders at the origin are four by the original sixth-degree terms and the two simple sigma factors through zero, counting multiplicities.

For example outside torsion supported above one fixed auxiliary prime there are only finitely many residual torsion zeros. To see it directly choose a good inert prime $\ell$ of $E$ unramified in a fixed field of definition of the sections and their divisors. On prime-to-$\ell$ torsion a lift of Frobenius at $\ell$ has square equal to $[-\ell]$, since $a_\ell=0$. Some even power fixes the field of definition and acts as a fixed integer $m=(-\ell)^f$ of absolute value greater than one. A prime-to-$\ell$ torsion zero $P$ of a residual divisor $D$ then belongs to $\bigcap_{j=0}^h[m]^{-j}D$, with $h$ the geometric number of irreducible components of $D$. This intersection is finite: a curve in it would yield a component periodic under an iterate of $[m]$ by taking its successive images in $D$. On the normalization of such a component the induced self-map has degree $|m|^{2t}$ for some $t>0$, by restriction of a symmetric polarization. Riemann–Hurwitz gives genus at most one, and an abelian variety has no rational curves. A genus-one image in $E^2$ is a translate of an elliptic subgroup, already excluded. Thus the intersection is zero-dimensional. In particular a residual torsion zero whose order is prime to this fixed $\ell$ cannot have a nonzero $p$-primary component for arbitrarily large $p$.

There is a sharper statement at *all depths of the actual study prime*, keeping the additive Fourier reading of the original bounded measures. Let $p$ be any sufficiently large split prime on the ordinary ray, and put $v_p(p)=1$. Use the physical Igusa coordinate $T$ for the formal multiplicative group. In this coordinate the action of $a\in\mathbf Z_p$ is $[a](T)=(1+T)^a-1$. Boundedness and integrality below are after one fixed common nonzero algebraic normalization. The group law of the good CM curve and the normalized sections (1) are defined over a fixed number field; large study primes are unramified there. The height-one formal group can be identified with the multiplicative formal group over the completed maximal unramified integers $\mathcal O$: over the algebraically closed residue field the two groups are isomorphic and the universal deformation ring at height one has no parameters over its Witt ring. Changing this Igusa identification multiplies the logarithm by an element of $\mathbf Z_p^\times$ and preserves this field of definition. The ordinary differential period is a unit.

Use hats for the ordinary Amice germs. The ordinary sigma argument in [the split part of R1412, “All ordinary primes and the nonunit part of a moment”](R1412-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md) identifies the normalized complex sigma expansion with the integral ordinary sigma in the Néron parameter $t=-x/y$. Indeed the order-three automorphism kills the constant in $-D^2\log\sigma_p=x+c$. Both $\sigma_p(t)/t$ and $t(T)/T$ are integral units, so $\widehat{\sigma}(T)/T$ is an integral unit and the degree-two section $S=\sigma^2$ is integral in this chart. [Mazur, Stein and Tate, Theorem 1.3](https://ems.press/content/book-chapter-files/27479). The same holds after substitution by a study unit $a$, since $[a](T)/T$ is a unit. Equation (5) holds as an identity of integral germs: indeed $\widehat H_X$ is divisible integrally by $T_1$ and by $(1+T_1)/(1+T_2)^2-1$, its values on each corresponding formal line being zero, and the two primes are distinct. For $\widehat H_S$ the divisor is $T_1^2$ by the proven order. Dividing these factors and the displayed sigma units gives $\widehat R_X,\widehat R_S\in\mathcal O[[T_1,T_2]]$. We will evaluate these convergent Amice series directly, with no substitution of a torsion-point logarithm into a complex Taylor series.

For either residual section use its homogeneous Taylor polynomials $P_j(A,B)$ at zero in the original differential. There is a fixed finite degree $D$ such that $P_4,\ldots,P_D$ have no common projective zero over $\overline{\mathbf Q}$. Otherwise compactness of the projective descending algebraic sets gives a complex direction on which the entire restriction of the section vanishes. A complex line of non-$K$ slope is dense in $E(\mathbf C)^2$, and an elliptic image of $K$ slope cannot lie in the divisor. Both conclusions contradict the classification. Choose $D$ for the two sections and clear the finitely many denominator primes. The projective ideal contains powers of both coordinates, so the same absence of a common projective zero holds in all sufficiently large residual characteristics. For a primitive $(a,b)\in\mathbf Z_p^2$ define
$$
             j_i(\bar a:\bar b)=\min\{j\le D:P_{j,i}(a,b)
                                            \not\equiv0\bmod\mathfrak p\}.
$$
This is independent of the nonzero scalar chosen over the residue field. In the single ordinary variable $T$ the coefficients below $j_i$ of $\widehat R_i([a]T,[b]T)$ have valuation at least one and its coefficient at $j_i$ is a unit. Indeed the coefficients in the additive logarithm coordinate are the homogeneous evaluations times a common unit period to each degree; composing with $\log(1+T)$ is an integral triangular substitution through degree $D<p$. The remaining ordinary coefficients are integral by (5). Consequently at a primitive $p^n$-th root of unity $\xi$, all $n\ge1$,
$$
 v_p\!\left(\widehat R_i(\xi^a-1,\xi^b-1)\right)
                         = j_i(\bar a:\bar b)/\varphi(p^n).          \tag{6}
$$
For $p>D+3$ the term at $j_i$ is the unique least term, since $v_p(\xi-1)=1/\varphi(p^n)$. In particular the uniform statement now follows from ordinary Taylor coefficients of a *fixed algebraic residual section*.

For $v_n(c)=\min(n,v_p(c))$, the complete two-variable additive Fourier spectrum of the original graphs on $(\mathbf Z/p^n)^2$ follows. At a primitive character $(\xi^a,\xi^b)$ the value for $H_X$ is zero precisely when $a$ or $a-2b$ is zero modulo $p^n$. Its valuation at every other such character is
$$
 \frac{p^{v_n(a)}+p^{v_n(a-2b)}+j_X(\bar a:\bar b)}{\varphi(p^n)} .
                                                                    \tag{7}
$$
For $H_S$ the zero condition is $a=0\bmod p^n$ and the other valuations are
$$
              \frac{2p^{v_n(a)}+j_S(\bar a:\bar b)}{\varphi(p^n)}. \tag{8}
$$
These are exact values for the ordinary Fourier transform $\int \xi^{ax+by}\,d\mu$, by (5), the sigma units and (6). The trivial character gives zero for both, and lower-order characters are covered by their actual conductor. At all large $p$ each nonzero valuation in (7) or (8) is less than one.

## The exact cost on one rational additive Fourier component

Let $G_n=(\mathbf Z/p^n)^2$, $F=\operatorname{Frac}\mathcal O$ and $L=F(\xi)$. For a primitive pair away from the zero lines put $e=e_{(a:b)}\in F[G_n]$ for the idempotent of its complete cyclotomic Galois orbit. In the group algebra there is a unique $B$ supported on that orbit such that $B*\mu_i=e$, where $\mu_i$ is the original finite-level measure. Its value at the marked character is the reciprocal of the actual theta Fourier value $H$ in (7) or (8). Both $e$ and $B$ have exact denominator $p^{n+1}$:
$$
    \min\{t:p^t B\in\mathcal O[G_n]\}
     =\min\{t:p^t e\in\mathcal O[G_n]\}=n+1 .                      \tag{9}
$$
Here the same index also accounts for the descent to the marked unramified coefficient field. For clarity put $m_n=\varphi(p^n)$ and $A=m_n v_p(H)$. The totally ramified cyclotomic extension $L/F$ has degree $m_n$, uniformizer $\xi-1$ and different exponent $d_n=n m_n-p^{n-1}$, by differentiating $\Phi_{p^n}$ at $\xi$. The trace of the fractional ideal $H^{-1}\mathcal O_L$ is $p^{\lfloor(d_n-A)/m_n\rfloor}\mathcal O$ by inverse-different duality. For $p$ sufficiently large one has $0<A\le2p^{n-1}+D<m_n-p^{n-1}$, so that the exponent is exactly $n-1$. For $e$ the calculation uses $A=0$ and has the same exponent. The Fourier coefficients of the inverse element in the additive group basis are $p^{-2n}\operatorname{Tr}_{L/F}(\xi^k/H)$. As the basis element ranges over $G_n$ the exponents range over $\mathbf Z/p^n$, and their powers of $\xi$ span $\mathcal O_L$ over $\mathcal O$. At least one trace generates the indicated trace ideal. This proves both equalities and their sharpness. Thus after passing to an individual primitive ray the original theta value costs no additional power of $p$ beyond the integral cost of the ray idempotent itself.

The bad-primary hypotheses supply conditional integrals in the original normal directions. The classification pays them on all 27 marked fibers of $E_{-648}$ and on the three marked fibers of the $E_{-200}$ binary output, with the change at an allowed mark implemented inside the original finite theta spaces. Equations (6)–(9) instead control additive character readings and their inverses. They do not assert that arbitrary additive translations of the measure preserve its multiplicative logarithmic integral. To use (9) to force nonvanishing of an original first logarithm one still needs an arithmetic operator preserving the appropriate conditional identity while realizing the required additive group-algebra action.
