# R1797 — The central commutator in degree p plus two on the actual supersingular disks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-central-commutator-in-degree-p-plus-two-on-the-actual-supersingular-disks.md)。以下保留全部证明正文。

# The central commutator in degree p plus two on the actual supersingular disks

Use the rational sources $V$, old level $N$, $\pi$ and $p\equiv71\bmod120$ of [the finite-field wild test](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md). Work on the geometric deformation disk at $x_V$, with the prime-to-$p$ marking lifted uniquely. For a self-isogeny $\alpha$ of degree prime to $p$, with the terminal identification specified, denote its action on the disk by $g_\alpha$. We may always use the underlying elliptic deformation with rigidified special fiber and restore the prime-to-$p$ marking. When $\alpha$ preserves the marking this is the actual branch of the old correspondence. We also use quasi-isogenies that are units locally at $p$, by scalar clearing. Scalar units act trivially.

There is a local parameter $t$ in which, for each $\alpha$ acting on de Rham cohomology by a unipotent upper triangular matrix in a Hodge-adapted basis, one has
$$
    \frac1{g_\alpha(t)}
          =\frac1t+\lambda_\alpha-2\lambda_\alpha^p t^{p-1}
                                          +d_\alpha t^p+O(t^{p+1}). \tag{1}
$$
For composition of the transformations the parameters satisfy
$$
 (\lambda,d)(\mu,e)=
         (\lambda+\mu,d+e-2\lambda^p\mu).
$$
In particular conjugating $\beta$ by $\alpha$ adds
$$
             -2(\lambda_\alpha^p\lambda_\beta
                        -\lambda_\beta^p\lambda_\alpha)             \tag{2}
$$
to $d_\beta$ while preserving its $\lambda$. For the genuine differential $f=\phi^*\omega_E$ write $f=(f_0+\cdots)\,dt$. Then
$$
     g_{\alpha\beta\alpha^{-1}}^*f-g_\beta^* f
       \equiv 2(p+2)(\lambda_\alpha^p\lambda_\beta
                        -\lambda_\beta^p\lambda_\alpha)
                            f_0\,t^{p+1}dt\pmod {t^{p+2}dt}.         \tag{3}
$$
The nonzero commutator is available on **each** old source. It changes the high coefficient of the primitive while preserving all its lower differentiated coefficients. The identification using one complementary line for rational transports in [the ramified jet](../notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md) is compatible with this calculation: the noncommuting transports here use a second quaternionic direction.

## Derivation of the central term

Choose a local Hodge frame $\omega$, and set $H=A/\omega^{p-1}$, $\Omega=\mathrm{KS}(\omega^2)$ where $A$ is Hasse. The differential $\Omega/H^2$ has a double pole with zero residue. One direct verification uses a Legendre chart after adding level two. With $B$ the weight-two section for $2dx/(x(1-x))$, choose $\omega^2=B$ locally. Then $H=J_n(x)$ for $n=(p-1)/2$ by [the Legendre computation](../notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md). At a simple root of $J_n$ the residue vanishes because $(x(1-x)J_n')'=-n(n+1)J_n$. Changing frame multiplies the differential by a $p$-th power, preserving the vanishing. These computations apply on the rigidified disk also over elliptic moduli.

Choose $t$ so that
$$
               \mathcal D=\Omega/H^2=d(1/t)+O(t^{p-1})dt .
$$
Indeed integrate the double pole and the terms of orders zero through $p-2$, take any constant, and invert the resulting simple-pole series. Write $g=g_\alpha$, let $\gamma$ be the multiplier for pullback of the varying invariant differential, and let $n_\alpha$ be the degree. The hypotheses give $\gamma(0)=1$, $n_\alpha=1\bmod p$ by the determinant pairing, and
$$
 H(g(t))=\gamma^{1-p}H(t),\qquad
 g^*\Omega=\gamma^2\Omega/n_\alpha,\qquad
 g^*\mathcal D=\gamma^{2p}\mathcal D .
$$
The first equation is functoriality of Hasse and the second follows by scaling of the polarization in Kodaira–Spencer. Since $H$ has a simple zero, $g=t-\lambda t^2+O(t^3)$ and $\gamma=1-\lambda t+O(t^2)$ for some $\lambda$. The pullback difference of the error differential of order $p-1$ has order at least $p$. Hence
$$
          d(1/g-1/t)=(\gamma^{2p}-1)\mathcal D+O(t^p)dt
                           =2\lambda^p t^{p-2}dt+O(t^p)dt .
$$
The constant of $1/g-1/t$ is $\lambda$. Integration gives (1), leaving the $t^p$ coefficient free. Substituting $g_\beta(t)^{p-1}=t^{p-1}+\lambda_\beta t^p+O(t^{p+1})$ proves the composition formula, with the product meaning $g_\alpha\circ g_\beta$. Taking the commutator gives (2). Inverting the Laurent series then differentiating gives (3).

To see the meaning of $\lambda$, use the Gauss–Manin connection modulo the square of a local parameter. Choose a horizontal frame to first order with initial first axis the Hodge line. The moving Hodge generator has vector proportional to $(1,c t+O(t^2))$ with $c\ne0$ by Kodaira–Spencer. The first-order horizontal pullback of an isogeny is its constant special-fiber matrix; if this is $\left(\begin{smallmatrix}1&b\\0&1\end{smallmatrix}\right)$, then its multiplier on the generator is $1+bc t+O(t^2)$. The varying proportionality factor cancels at degree one because $g'(0)=1$. Therefore $\lambda=-bc$. In particular independent additive directions of the upper entry over $\mathbf F_p$ give independent $\lambda$'s.

## Two directions at every rational source

On $V_*:y^2=x^3-x$ let $i$ be the order-four automorphism with $i^2=-1$. This supersingular curve has full rational two-torsion and $i\pi=-\pi i$ since $p=3\bmod4$. For instance the trace is zero by pairing $x$ with $-x$. Transport $i$ by a rational prime-to-$p$ isogeny to $V$, obtaining a quasi-endomorphism $i_V$ with the same two relations. Such an isogeny exists by the old ideal torsor. Its de Rham action is defined and invertible, with eigenvalues opposite square roots of $-1$ on the two graded lines. In particular neither eigenvalue lies in $\mathbf F_p$. The operators induced by $\pi$ and $i_V\pi$ on de Rham cohomology have nonzero upper entries with ratio a square root of $-1$, by the rank-one assertion for $\pi$ and contravariance. Take $\alpha=1+c_1\pi$ and $\beta=1+c_2 i_V\pi$ with $c_j$ integers prime to $p$, divisible by $N$ and with all needed denominators cleared in the nonidentity terms. They are actual prime-to-$p$ self-isogenies preserving the old marking. Formula (2) is nonzero. More generally one may replace $i_V$ by $u i_V$ for $u\in F^\times$ of norm one which is a unit at $p$: its reduction on either graded line is $1$ or $-1$, leaving the independence intact.

The high term in (3) with $f_0\ne0$ is nonzero also in the quotient $J/z^3J$ of the ramified jet. To check this directly use (1) for a generator of the rational wild direction with $\lambda\ne0$. After scaling the reciprocal variable $W=1/t$ its action has the form
$$
                 W\longmapsto W+1+A W^{1-p}+B W^{-p}
                                          +O(W^{-p-1}).
$$
Replacing $W$ by $W+c W^{2-p}+d W^{1-p}$ cancels the last two displayed negative powers successively, since $2-p$ and $1-p$ are units. In the inverse parameter $T$ the generator is now $T/(1+T)$ modulo $T^{p+3}$. For any primitive with zero constant, the coefficient of $T^{p+2}$ after the $s$-th iterate is a polynomial function of $s\in\mathbf F_p$ of degree at most two. The coefficient from $T^j$ is $\binom{p+1}{j-1}(-s)^{p+2-j}$ up to the input scalar; only $j=1,2,p+1,p+2$ survive and $s^p=s$. It follows that a third difference gives zero at this coefficient, which is well defined on exact differentials. A differential of initial degree $p+1$ with nonzero coefficient still has nonzero value there under the parameter change. This proves the assertion. The construction controls individual transports; the full sum over a prescribed conductor still has to be evaluated.
