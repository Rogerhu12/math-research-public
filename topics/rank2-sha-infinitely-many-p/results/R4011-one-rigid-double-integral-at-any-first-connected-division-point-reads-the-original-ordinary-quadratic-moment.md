# R4011 — One rigid double integral at any first connected division point reads the original ordinary quadratic moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-rigid-double-integral-at-any-first-connected-division-point-reads-the-original-ordinary-quadratic-moment.md)。以下保留全部证明正文。

# One rigid double integral at any first connected division point reads the original ordinary quadratic moment

Fix a sufficiently large split ordinary prime of the original curve $E:y^2=x^3+225$, a study place $\pi$, and the physical formal-group parametrization $P(T)$ with $T$ the multiplicative coordinate. Let $\mu^\times$ be the restriction to $\mathbf Z_p^\times$ of the Amice measure of the original untranslated rational function $G$. Thus its transform is the genuine unit-deleted source at $P(T)$. This restriction is fixed also by the [opposite-point formula for all its additive residues](../notes/2026-12-13-every-additive-residue-of-the-native-amice-measure-is-an-opposite-point-value-and-one-integral-two-variable-family-contains-the-original-mellin-axis.md). Write $e=p-1$, $\omega_p$ for the Teichmüller character, and $\langle u\rangle=u/\omega_p(u)$. In the physical normalization put
$$
 M_j=\int_{\mathbf Z_p^\times}\log^j\langle u\rangle\,d\mu^\times(u).
$$
The native trivial-tame branch has $M_0=M_1=0$. The coefficient of $X^2$ in the transform with kernel $(1+X)^{\log\langle u\rangle/\log(1+p)}$ is $M_2/(2\log^2(1+p))$. Its nonvanishing is the original ordinary sufficient condition for finiteness of the whole usual $p$-primary part.

Put $Z=\log(1+T)$ and take the complete tame projection
$$
 H_0(T)=\frac1e\sum_{\delta\in\mu_e}
          \int_{\mathbf Z_p^\times}(1+T)^{\delta u}\,d\mu^\times(u).
$$
On every open disc $|T|<\rho$ with $p^{-1/e}<\rho<p^{-1/(pe)}$, the two differentials in
$$
 H_1(0)=H_2(0)=0,\qquad dH_1=H_0\,\frac{dZ}{Z},
                  \qquad dH_2=H_1\,\frac{dZ}{Z}                         \tag{1}
$$
have removable singularities throughout. Each $H_i$ is a single rigid analytic function on this whole disc. Every $\zeta^p=1$, $\zeta\ne1$, gives the same exact value
$$
                 H_2(\zeta-1)=-\frac{p}{2(p-1)}M_2.                    \tag{2}
$$
In particular this endpoint includes the entire trivial-tame projection and the unit restriction before either integration. No choice of a Coleman branch or a path between distinct small discs enters (1).

## Interpolating and integrating on the first disc

The only zeros of $Z$ on the disc are the $p$ simple points $T_\zeta=\zeta-1$, since the kernel of the multiplicative logarithm consists of the $p$-power roots of unity. At these points use the cardinal interpolation operator $\mathcal P$ taking prescribed values to a polynomial in $1+T$ of degree less than $p$. Its coefficients are the finite inverse Fourier transform. Define the linear operator $\mathcal E$ by
$$
    (\mathcal E f)(0)=0,\qquad d(\mathcal E f)=(f-\mathcal P f)\,dZ/Z.
$$
Division removes all simple zeros. Integration of the resulting holomorphic differential gives a convergent primitive on the same open disc by termwise integration on successively smaller closed discs. With two nested radius losses these operations are bounded linear operators for the corresponding supremum norms. This follows also by dividing the vanishing numerator by the fixed polynomial $\prod_\zeta(T-T_\zeta)$ before taking a primitive. Thus they commute with bounded-measure integration of the spectral kernels below.

For $u$ in the class $a+p\mathbf Z_p$, $1\le a\le p-1$, let $f_u(T)=(1+T)^u$. Its cardinal interpolation is $(1+T)^a$. As a function of $u$ on this class the kernel is analytic with values on every smaller closed disc, by writing it as $(1+T)^a\exp((u-a)Z)$. Indeed $|(1+T)^p-1|<p^{-1/e}$ there, which ensures convergence of this exponential. Differentiation and the conditions at $T=0$ give
$$
    \partial_u\mathcal E f_u=(f_u-1)/u,\qquad
    (\mathcal E f_u)(T_\zeta)=(\zeta^a-1)\log(u/a).
$$
The second identity follows by integration in the single $u$-disc from $u=a$, at which $\mathcal E f_a=0$. Hence $\mathcal P\mathcal E f_u=(f_a-1)\log(u/a)$, and
$$
  \partial_u\mathcal E^2 f_u=(\mathcal E f_u)/u,\qquad
  (\mathcal E^2 f_u)(T_\zeta)=\tfrac12(\zeta^a-1)\log^2(u/a).           \tag{3}
$$
The identities include $T=0$.

## Applying the two exact zero moments

Let $\widetilde\mu=e^{-1}\sum_{\delta}[\delta]_*\mu^\times$. On every nonzero class $a$ modulo $p$ and for each $j$, tame invariance gives
$$
             \int_{a+p\mathbf Z_p}\log^j\langle u\rangle\,d\widetilde\mu
                      =M_j/e.
$$
In particular all class masses vanish, so $\mathcal P H_0=0$. On the same class $\log(u/a)=\log\langle u\rangle-\log\langle a\rangle$. The class integral of this difference is zero by $M_0=M_1=0$. The class integral of its square is $M_2/e$. Formula (3) and its first-order counterpart now give $\mathcal P\mathcal E H_0=0$ and
$$
 (\mathcal E^2H_0)(T_\zeta)
      =\frac{M_2}{2e}\sum_{a=1}^{p-1}(\zeta^a-1).
$$
For $\zeta\ne1$ the sum is $-p$. Thus the interpolating corrections vanish at both steps and $\mathcal E H_0,H_2=\mathcal E^2H_0$ are the ordinary single-valued primitives in (1). The interpolant $\mathcal P H_2$ has coefficient $M_2/(2e)$ at every nonzero class and coefficient $-M_2/2$ at class zero. This proves (2), with its sign and all factors of $p$. The construction supplies no independent valuation bound for the endpoint.
