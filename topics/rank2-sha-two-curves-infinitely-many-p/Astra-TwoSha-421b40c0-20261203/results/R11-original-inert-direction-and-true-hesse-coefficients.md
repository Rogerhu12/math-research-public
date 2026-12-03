# R11. The actual inert Mellin direction and the first three derivatives of the primitive elliptic unit

**已证明。** 两原曲线的惰素Mellin分支有同一真实权切向；原二、三阶系数由同一个全局minor向量和原局部Mellin行的以下导数精确给出。未证明这些系数在无穷多个p非零。

For $E_d:y^2=x^3-d^2x$ with $d=137,219$, take a sufficiently large good inert prime $p$, let $\Phi=\mathbf Q_{p^2}$, $N=p^2-1$, and fix $i\in\Phi$ with $i^2=-1$. The equations below use the complete primitive-conductor elliptic unit of each individual curve, including its original smoothing. The two curves have the same local weight tangent. We compute exactly which derivatives of the global localization and of the local Mellin row give the quadratic and cubic coefficients of that unit.

## 1. The columns and the analytic row

Write $\psi_d$ for the Gaussian CM Tate character and $\theta=\psi_d$. On the weight-one tame branch use the unit-action convention in which pullback of a Coleman series by $[\gamma]$ multiplies its weight-$k$ moment by $\psi_d(\gamma)^k$. Let $\Lambda=\mathcal O_\Phi[[\Gamma]]$, with $\Gamma$ the principal-unit part of the CM division group. Use the two-term free model for global Iwasawa cohomology of $\mathbf Z_p(1)$ on this branch, with differential $D:\Lambda^G\to\Lambda^{G-1}$, and the degree-one local model $\Lambda^2$ at the unique prime over $p$. Fix its basis $e_0,e_1$ and a chain localization $W:\Lambda^G\to\Lambda^2$. Write $v$ for the signed maximal-minor vector of $D$, multiplied by the common Iwasawa unit identifying it with the complete elliptic unit. Thus $Dv=0$ and $L=Wv$ is that unit in these two local coordinates. It is essential to retain this unit multiplier before taking derivatives.

For $d=137$, the global and local complexes and the determinant comparison are in [the global determinant, §§1–3](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). The weight-one branch, its maximal-minor vector, the chain-level localization and the weight-one reciprocity comparison are made explicitly in [the arithmetic-point calculation, “The actual arithmetic point” and “The orders forced by usual cohomology”](../../../rank2-sha-infinitely-many-p/results/R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md). For $d=219$ use [the separate primitive-conductor calculation, §§2–5](../../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md). It treats both branches, the dyadic inertia and the inertia at $3$ and both primes above $73$, establishes the global cofactor identity up to one unit, and identifies the weight-one local kernel on the original elliptic Kummer lattice. Its formal tower at $p$ is the same strict Lubin–Tate tower for $-p$. The [primitive Mellin identity, (1)–(2)](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md) applies to every actual local column of that tower, by scalar extension to the local module. We use the invariant frame of the corresponding curve.

For an actual local column $e$ with Schneider–Teitelbaum distribution $\mu_e$ in this frame define
$$
M_e(U)=\mu_e\big(1_{\mathcal O_\Phi^\times}\exp(NU\log\langle x\rangle)\big),\qquad
R(U)=(pM_{e_0}(U),\,pM_{e_1}(U))=\sum_{j\ge0}R_j U^j.
$$
In particular $R_0(e)=(p+1)a_1(e)$ by (1) of the primitive Mellin identity, where the notation on the left means evaluation of the resulting row on the specialized coordinates of $e$. The row has rank one and its kernel is the usual local finite line in characteristic zero. Put $\chi_U(\gamma)=\psi_d(\gamma)^{1+NU}$ on $\Gamma$, with the original weight-one action on the finite tame factor. Then the following identity is an identity of analytic germs at $U=0$ on the actual elliptic unit $g_d$:
$$
           pM_{g_d}(U)=R(U)\,L(\chi_U).                         \tag{1}
$$
Indeed, at each $U=p^b$, $b\ge1$, the factors multiplying the weight-$1+Np^b$ moments in the primitive Mellin identity are scalar and independent of the local column, and the moments are $\chi_{p^b}$-linear by the actual pullback convention. This proves (1) at those $U$ for the full $\Lambda$-combination $L$. Equivalently one first uses finite group-ring combinations and passes to the completed action via the continuous fixed-weight moment. Both sides are analytic near zero by that same Mellin theorem and evaluation of the two-variable power series. The points $p^b$ accumulate at zero. Hence (1) holds as claimed.

## 2. The real and norm-one local directions

Use $\psi_d$ on the local inertia group to choose generators having values $\gamma_+=\exp(p)$ and $\gamma_-=\exp(ip)$. The first generates the rational principal-unit axis and the second the norm-one axis. Together they topologically generate $1+p\mathcal O_\Phi$ since $1,i$ are a $\mathbf Z_p$-basis of $\mathcal O_\Phi$. The twists have unramified twisting characters at $p$ and hence agree on this inertia after the same CM type is chosen. Introduce normalized parameters
$$
 1+X=\chi(\gamma_+)/\theta(\gamma_+),\quad
 1+Y=\chi(\gamma_-)/\theta(\gamma_-),\quad
 t_+=\log(1+X),\quad t_-=\log(1+Y).
$$
Here group elements and their images under the fixed $\psi_d$ are identified in the argument of $\chi,\theta$. On the physical curve of weights used in (1) one has
$$
   X=\exp(aU)-1,\quad Y=\exp(iaU)-1,\qquad
   (t_+,t_-)=(aU,iaU),\qquad a=Np.                            \tag{2}
$$
In particular both axes move. Taking the other CM type conjugates the slope. A locally $\Phi$-analytic Schneider–Teitelbaum distribution acts on functions locally analytic in the single $\Phi$ coordinate $x$. The independent function $\overline{\log\langle x\rangle}$ is not locally $\Phi$-analytic on a principal-unit ball: in logarithmic coordinates the difference quotients of $z\mapsto\bar z$ along $h\in p^\mathbf N$ and $h\in i p^\mathbf N$ are $1$ and $-1$. Thus that distribution formula alone does not furnish an independent second parameter or an ordinary Katz height identity. Formula (1) does supply the indicated two-variable global *vector* and one-variable local *row*.

## 3. The first homogeneous global class and the true derivatives

Let $r$ be the corank of the usual rational $p$-primary Selmer group. At $\theta$ the global complex computes the relaxed-at-$p$ elliptic cohomology in the conjugate CM realization, since the specialized coefficient is $\chi_{\rm cyc}/\psi_d=\bar\psi_d$. At the bad primes the invariant-free ramified conditions in the sources above eliminate their local cohomology; at good primes away from $p$ the conditions are the usual unramified ones. A rational nontorsion point has a nonzero image in the dual local finite line at $p$. Indeed its local elliptic logarithm is nonzero, and its two scalar CM projections are conjugate. Local Tate duality pairs this one-dimensional dual finite line perfectly with the singular quotient on the original side. The global reciprocity sum for any relaxed class and this rational point is zero; all local terms away from $p$ vanish by the mutually dual finite conditions. Its term at $p$ is therefore zero and the relaxed class is itself finite. Restriction to $\mathbf Q(i)$ followed by the two conjugate CM projections gives the dimension $r$ as in the cited arithmetic-point calculation. In particular
$$
 \dim_\Phi\ker D(\theta)=r,\qquad R_0 W(\theta)\ker D(\theta)=0. \tag{3}
$$

In the local characteristic-zero power series ring at $\theta$ put $\mathfrak m=(t_+,t_-)$. Since the specialized rank of $D$ is $G-r$, the determinant expansion puts $v$ and $L$ in $\mathfrak m^{r-1}$. Write $v^{[r-1]}$ for its homogeneous part in degree $r-1$, allowing zero. The degree-$(r-1)$ piece of $Dv=0$ reads $D(\theta)v^{[r-1]}=0$. Each coefficient, for every monomial of that degree, individually lies in $\ker D(\theta)$. Also $L^{[r-1]}=W(\theta)v^{[r-1]}$. Equation (3) now gives the polynomial identity
$$
                           R_0 L^{[r-1]}=0.                     \tag{4}
$$
If $v$ vanishes to a higher finite order, the identical argument applies at its first nonzero degree. In particular $r\ge2$ from the original rational points, $L(0)=0$, and $R_0dL(z)=0$ for *every* tangent vector $z$. For $r=2$ this follows from the full homogeneous identity (4). For $r>2$ the first derivative is already zero.

Denote $\partial=\partial_{t_+}+i\partial_{t_-}$, and put $C_j=[U^j]pM_{g_d}(U)$. Taylor expansion of the actual (1) along (2) gives
$$
\begin{aligned}
 C_2&=\tfrac{a^2}2 R_0\,\partial^2 L(0)
                  +a R_1\,\partial L(0),\\
 C_3&=\tfrac{a^3}6 R_0\,\partial^3L(0)
                  +\tfrac{a^2}2 R_1\,\partial^2L(0)+a R_2\,\partial L(0).
\end{aligned}                                                    \tag{5}
$$
Thus the first coefficient is zero, $C_2=0$ when $r\ge3$ and $C_3=0$ when $r\ge4$, separately on the original columns. In the latter two assertions use (4) at the boundary degree and the higher-order vanishing of $L$ if $r$ is larger. In a constant characteristic-zero basis with $R_0=(1,0)$, the first coordinate of $\partial L(0)$ is zero and the second term of $C_2$ is $a(R_1)_1\partial L_1(0)$. Formula (5) includes the differentiated local row as well as the differentiated global vector.

## 4. An integral test for the inference from an axial Hessian

Even for a scalar bounded two-variable Iwasawa element, invariant under inversion of either generating unit, the two diagonal curves in (2) can have exact order four while the quadratic coefficient on each axis is a unit. In the above centered variables put
$$
F=(1+X)+(1+X)^{-1}+(1+Y)+(1+Y)^{-1}-4.
$$
Its additive-coordinate Hessian at zero is $\mathrm{diag}(2,2)$. Its restriction to $(t_+,t_-)=(w,\pm iw)$ is $w^4/6+O(w^8)$ by expansion of the two exponentials and their reciprocals. Its second derivative on the pure norm-one axis is $2$. This is a scalar algebra example; no assertion is made identifying $F$ with an arithmetic unit. It rules out deduction of the bound $e\le3$ from an axial Hessian, boundedness, the two conjugate weight slopes and these symmetries alone. For the original curves the unresolved terms are the contributions in (5).