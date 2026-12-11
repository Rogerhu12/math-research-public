# R2041 — The original divided inert coefficient in a mixed weight-one theta series with a fixed algebraic numerator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md)。以下保留全部证明正文。

# The original divided inert coefficient in a mixed weight-one theta series with a fixed algebraic numerator

Retain $C=a_{225}$ and the actual axis sum $S$ of the [marked projection](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md). Thus $C(0)=0$, $S(0)=2G_0\ne0$, both degree-$90$ sections are invariant under the sixth roots of unity, and the original numerator at weight $n$ is $u_n(C)\overline{u_n(S)}$, with $u_n=\partial_z^n|_0$. The bar acts on the algebraic coefficients before embedding at a finite place. Put $d=90$, $\Lambda=\omega_0\mathcal O_K$, $A_\Lambda=\sqrt3|\omega_0|^2/2$, $c=\pi d/A_\Lambda$, $\rho=-4/27$ and $\alpha=(\bar\omega_0/\omega_0)/(6d)$. The last quotient of periods is a sixth root of unity since $\bar\Lambda=\Lambda$.

We construct an algebraic series $f_0(x)$, determined by the original sections and a fixed old level. Define
$$
 A(x)={}_2F_1(1/12,7/12;2/3;x),\qquad
 B(x)={}_2F_1(5/12,11/12;4/3;x),\qquad
 J(x)=\frac{f_0(x)A(x)}{(1-x)B(x)^2}=\sum_{k\ge0} j_k x^k .
$$
For every sufficiently large inert $p$, $h=(p-5)/3$ is an integer, $j_h$ is integral at every chosen place over $p$, and
$$
 \rho^h j_h\equiv
 -\alpha^{p+1}\overline{\gamma_p S(0)}\,\frac{u_{p+1}(C)}p
 \pmod p.                                                              \tag{1}
$$
Here $\gamma_p=-90D^{p-1}x_E(O)$ means the constant from the supersingular curvature calculation for $x_E=\wp$; $D^{p-1}x_E$ in characteristic $p$ is a constant function. In particular $\gamma_p S(0)$ is a unit. The genuinely original signed tangent is nonzero if $j_h$ is a unit. An infinite usual primary group forces $j_h=0\bmod p$. The argument below proves that $j_k$ itself is nonzero in characteristic zero at **every** sufficiently large index. A further arithmetic bound would be needed to exclude $p\mid j_h$ for infinitely many study primes.

## A mixed theta numerator and a weight-zero quotient

For unaries $F,H$ let $N_{F,H}(t)=\sum_{n\ge0}u_n(F)\overline{u_n(H)}t^n/n!$. The compact Hermitian metric is $e^{-c|z|^2}$ and its inner product is linear in the first argument. Set $\tau_0=i/(2d\sqrt3)$, $\tau(t)=\tau_0(1+ct)/(1-ct)$. With $T_yF(z)=e^{-c\bar y z-c|y|^2/2}F(z+y)$ one has
$$
 N_{F,H}(t)=(1-ct)^{-1}\Psi_{F,H}(\tau(t)),\qquad
 \Psi_{F,H}(\tau)=\sum_{a\in\mathcal O_K}
       \langle T_{\omega_0a/d}F,H\rangle e^{2\pi i\tau N(a)}.           \tag{2}
$$
Indeed the Fourier coefficient of $e^{-c|z|^2}F(z)\overline{H(z)}$ at $\lambda=i\omega_0 a/A_\Lambda$ is $e^{-\pi^2|\lambda|^2/(2c)}\langle T_{\omega_0a/d}F,H\rangle$. This follows by polarizing the Gaussian projection in [the physical Hermitian norm](../notes/2026-12-11-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md), and uses one complex coordinate. Integrating against $(\pi t)^{-1}e^{-|z|^2/t}$ gives (2). The weight in the sum is periodic modulo $2d$, including the fixed sign at $2$. The theta transformation for the positive binary norm lattice therefore makes $\Psi_{F,H}$ a holomorphic modular form of weight one on a fixed principal subgroup. Its coefficients are algebraic up to a single scalar, by the invariant Hermitian form of the finite theta group.

In particular $N=N_{C,S}$ has a zero of order at least six at zero. It is not identically zero. A constant nonzero function fails the period multiplier of a positive-degree theta section, so $S(0)\ne0$ implies that some $u_n(S)$ at a positive multiple of six is nonzero. At each such weight $u_n(C)\ne0$ by the [fixed split prime $19$](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). If $R=a_{22500}/a_{22500}(0)$ and $D_G(t)=\sum G_n t^n/n!$, the same identity and the true weight-two Gram also give the meromorphic modular function
$$
       \frac{N(t)N_{R,R}(t)}{D_G(t)}
           =\frac{\Psi_{C,S}(\tau(t))\Psi_{R,R}(\tau(t))}{\Theta(\tau(t))}.
$$
Its germ is regular at $\tau_0$ because $D_G(0)=G_0>0$. The numerator series $N$ alone suffices in (1).

## The algebraic parameter and the scale of the periods

Move to $\sigma=3d\tau-1/2$ so that $\sigma(0)=\sigma_*=(-1+i\sqrt3)/2$ and $(\sigma-\sigma_*)/(\sigma-\bar\sigma_*)=ct$. Pulling back the actual theta form by this fixed rational affine change retains every old component and gives a holomorphic modular form at a fixed commensurable level. Use the family
$$
 E_v:\ y^2=x_E^3+vx_E+1,\qquad
 \omega_v=dx_E/(2y),\quad \eta_v=x_E\omega_v,\quad D(v)=27+4v^3.
$$
Choose transported cycles with periods $I_1(0)=\omega_0$, $I_2(0)=\sigma_*\omega_0$ for $\omega_v$ and put $\sigma(v)=I_2(v)/I_1(v)$. The de Rham connection on $(\omega_v,\eta_v)$ has rows $(-v^2,9/2)/D(v)$ and $(3v/2,v^2)/D(v)$. For example to reduce $\partial_v\omega_v$ modulo exact forms, multiply by $2y^3/dx_E$ and solve
$$
 -x_E/2=(a+bx_E)(x_E^3+vx_E+1)+P'(x_E)(x_E^3+vx_E+1)
                           -P(x_E)(3x_E^2+v)/2.
$$
The quartic and cubic terms give $P=-2bx_E^2+2ax_E+g$, and the lower terms give $a=-v^2/D,\ b=9/(2D)$. Replacing the left side by $-x_E^2/2$ gives the second row. Elimination yields $D I''+12v^2 I'+(7/4)vI=0$. At zero $I_j'(0)=-\pi\overline{I_j(0)}/(6A_\Lambda)$, since the period of $\eta_0=\wp(z)\,dz$ is the negative zeta quasiperiod and the hexagonal lattice has no holomorphic quadratic correction.

Set $x=\rho v^3$. The two solutions with initial jets $(1,0)$ and $(0,1)$ are $A(x)$ and $K(v)=vB(x)$, as direct substitution in the equation shows. Their normalized Wronskian is $W(v)=A K'-A'K=(1-x)^{-1}$, with derivatives in $v$. More precisely $A=(I_2-\bar\sigma_* I_1)/((\sigma_*-\bar\sigma_*)\omega_0)$. The other linear combination $(I_2-\sigma_* I_1)/((\sigma_*-\bar\sigma_*)\omega_0 c)$ has derivative $\alpha$ and value zero at the origin. Thus $t=\alpha K/A$, for the same $t$ and $c$ as in (2).

Define $f(v)=N(\alpha K/A)/A$. It equals
$$
     \frac{\omega_0}{I_1(v)}\,
       \Psi_{C,S}\!\left(\frac{\sigma(v)+1/2}{3d}\right).
$$
Up to a common nonzero complex factor this is the algebraic modular form evaluated on $(E_v,\omega_v)$ with the transported finite level structure. This follows directly from weight one: a period basis makes the analytic differential $I_1(v)\,dz$ on $\mathbf C/(\mathbf Z+\sigma(v)\mathbf Z)$, and the change between $dz$ and the algebraic Fourier normalization is constant. The lattice theta form has algebraic Fourier coefficients up to the fixed metric scalar, so the Fourier expansion principle gives the algebraic form on the finite level cover. It is regular at every smooth fiber where $\omega_v$ generates invariant differentials. The common factor here is algebraic after use of the displayed $\omega_0$: the initial series $N(\alpha K/A)/A$ has algebraic coefficients and is nonzero, while any algebraically normalized branch on that same finite cover has algebraic Taylor coefficients in $v$. Compare their first nonzero coefficient. Hence $f$ itself is an algebraic germ over a fixed number field. The order at least six, the powers $v^3$ in both $A,B$, and the support $6\mid n$ of $N$ give $f(v)=v^6 f_0(\rho v^3)$ with an algebraic $f_0$ regular at zero. This identity fixes its scalar and branch.

## The original first divided digit

Changing variable in the coefficient residue gives the following identity at every nonnegative $n$:
$$
 \alpha^n\,\frac{u_n(C)\overline{u_n(S)}}{n!}
       =[v^n]\,f(v)\frac{W(v)A(x)}{B(x)^2}
                        \left(\frac{A(x)}{B(x)}\right)^{n-1}.          \tag{3}
$$
Indeed $N=A f$ and $d(K/A)=W\,dv/A^2$. For $n=p+1$ the last exponent is $p$. The algebraic germ $f$ has integral coefficients after excluding a fixed finite set of primes (Eisenstein's theorem for algebraic power series). The first-order period system is regular at the origin, so its two solutions through $v$-degree $p-1$ are $p$-integral by recursive integration. In $B=K/v$ this guarantees integrality through degree $p-2$. Since $f=O(v^6)$, (3) needs $A,B,(A/B)^p$ only through degree $p-5$. Thus $(A/B)^p$ has reduction $1$ in the entire required window by Frobenius and $A(0)=B(0)=1$. The right side reduces to $\rho^h j_h$.

The actual curvature gives $u_{p+1}(S)\equiv\gamma_p S(0)\pmod p$ and $u_{p+1}(C)\equiv0\bmod p$. Wilson's theorem gives $p/(p+1)!\equiv-1\bmod p$, proving (1). Finally the native unary Newton identity has $M_C(1)=(p/B_p)N_p(1)$ with $N_p(1)\equiv N_p(0)\bmod p$ and $B_p=p[z^{p+1}]90\log(\sigma(z)/z)$ a unit. Thus $u_{p+1}(C)/p=((p+1)!/p)N_p(1)$, a unit precisely when $N_p(0)$ is one. This is the first divided digit; finiteness can also occur with a nonzero tangent of positive valuation.

## The outside denominator of the fixed matrices

Write $J=N_0/D_0$ with $N_0=f_0 A/(1-x)$ and $D_0=B^2$, whose constant term is one. The first $m$ coefficients of $N_0,D_0$ have a common rational denominator at most $\exp(O(m))$ in the fixed number field. For the two hypergeometric series each coefficient up to $m$ is a ratio of products of two arithmetic progressions by two such products of the same length, with fixed parameters of denominator dividing $12$. At $l>3$ the counts in each progression at $l^a$ differ by at most one. The loss is at most $2\log(12m+20)/\log l$ and vanishes for $l>12m+20$. Chebyshev's estimate for the prime counting function bounds the total common denominator exponentially. At $2,3$ the fixed rational parameters and factorial bounds cost $O(m)$ in each valuation. The algebraic factor $f_0$ has a common denominator of the same order by Eisenstein's theorem. Products and prefix sums retain the bound.

In particular the full outside denominator of the leading $m$ by $m$ Hankel determinant of $J$ has absolute logarithmic size $O(m^2)$, including every finite prime. Indeed the bivariate kernel
$$
 Q(X,Y)=\frac{X N_0(X)D_0(Y)-Y N_0(Y)D_0(X)}{X-Y}
       =D_0(X)D_0(Y)\sum_{i,j\ge0}j_{i+j}X^iY^j
$$
has its leading square obtained by two unit diagonal Toeplitz multiplications of the original square. Its determinant is exactly the same. The coefficients on this square are finite sums of products of numerator and denominator coefficients of degree at most $2m$, as follows by division by $X-Y$ on each homogeneous part. A common denominator $\exp(O(m))$ per entry therefore suffices. This applies to the actual kernel testing (1); an additional implication on several rows would be needed to turn the one studied coefficient into a determinant rank drop.

## Nonvanishing at every sufficiently large characteristic-zero index

Analytically continue the branch of $f_0$ from zero to the slit plane cut along $[1,\infty)$. The only singular fibers of the family in the $v$-line are $v^3=1/\rho$ and infinity. Finite level structures form an étale cover in the smooth locus, and the evaluated modular form is holomorphic there. In passing to $x=\rho v^3$ there can also be monodromy about zero, but the original integral-power series defining $f_0$ has trivial monodromy there. Thus the continuation is single-valued and holomorphic throughout the slit plane. At $x=1$ it has a convergent Puiseux expansion with nonzero leading term $a(1-x)^\mu$ for some rational $\mu$ and $a\ne0$. This is a finite algebraic order since $f_0$ is a nonzero algebraic function. The Euler integral for $B$ has positive density and exponent $-5/12$ on $1-tx$, so its integrand has positive real part on the slit. In particular $B$ has no zero there.

The two hypergeometric functions have parameters satisfying $a+b=c$ in their respective equations. At $x=1$ each has a convergent expansion of the form a holomorphic function times $L=\log(1/(1-x))$ plus a holomorphic function. The logarithmic coefficients at $1$ are the positive beta reciprocals: this also follows by isolating the integrable difference from the logarithmic integrand at the endpoint in the Euler integrals. Consequently in a dented disk about $1$ the leading singular term of $J$ is
$$
               a_*(1-x)^{\mu-1}/L,\qquad a_*\ne0.
$$
The full local expansion permits arbitrary further powers of $1/L$ and strictly higher fractional powers of $1-x$. There is no other singularity on the unit circle. The transfer theorem for powers and logarithms, including the case of a zero of reciprocal gamma, now gives
$$
 j_k\sim
 \begin{cases}
 \displaystyle\frac{a_*}{\Gamma(1-\mu)}\,\frac{k^{-\mu}}{\log k},
                 &\mu\notin\mathbf Z_{>0},\\[6pt]
 \displaystyle-a_*(1/\Gamma)'(1-\mu)\,
                  \frac{k^{-\mu}}{(\log k)^2},
                 &\mu\in\mathbf Z_{>0}.
 \end{cases}                                                           \tag{4}
$$
For the second line substitute $x=1-t/k$ in the coefficient contour. The term $1/\log k$ has Hankel integral $1/\Gamma(1-\mu)=0$. The next term of $1/(\log k-\log t)$ contributes the integral of $\log t$, namely $-(1/\Gamma)'(1-\mu)$; it is nonzero since reciprocal gamma has a simple zero. Higher inverse powers of $L$ have zero leading term in the same resonant case and only affect lower orders. The uniform error transfer follows by keeping two further terms of the full local expansion. These are the hypotheses of [Flajolet–Odlyzko, Theorem 3A](https://algo.inria.fr/flajolet/Publications/FlOd90b.pdf). Formula (4) gives actual nonzero coefficients on the sequence in (1), with its original field embedding. Their divisibility at the simultaneous finite place remains the arithmetic question.
