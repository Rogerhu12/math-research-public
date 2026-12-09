# R1562 — The global old component and fixed flagged readings of the original theta kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-original-global-old-component-of-the-two-split-flag-vectors.md)。以下保留全部证明正文。

# The original global old component of the two split flag vectors

Use the rational weight-two target $f$ on the definite quaternion algebra of discriminant three and the two fixed split auxiliary primes of [the full weight-two projection](../notes/2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md). Write $\lambda,\beta$ for the distinguished principal prime generators over $\ell_1,\ell_2$, respectively. The first generator is on the full old ray. For the two pairs of lines take $x_1=y_2=x_2=\infty$, $y_1=0$ in the source's column convention. The mask on a quaternion $q$ of unit determinant at these two primes is $\mathbf1_{q x_1=y_1}\mathbf1_{q x_2=y_2}$. The old-place set throughout is $2,3,5$. In this note we calculate the projection of the marked weight-two vector onto the original global automorphic representation $\Pi=\mathrm{JL}(\mathrm{AI}_K\bar\psi_{225})$. We also give a support identity for arbitrarily many finite Hecke coefficients while keeping the same two auxiliary primes.

## The marked vector on the global definite class set

Let $\widehat C=\widehat{\mathcal O}^{\,\times}$ for $\mathcal O=\mathcal O_K+j\mathcal O_K$ and let $\Gamma=\mathcal O^\times$. By the norm-Euclidean property proved in [the three fixed shells](../notes/2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md), every finite quaternion idele can be reduced by rational left multiplication to $\widehat C$. Residual ambiguity is left multiplication by $\Gamma$. This also gives the class set with trivial center: the finite idelic center of $\mathbf Q$ modulo rational scalars and integral units is trivial. Haar integration in weight two can therefore be computed on the compact group with probability, up to one common global scalar. Put $\phi(k)=f(k_{\rm old})$ on $\widehat C$ and abbreviate $k_i=k_{\ell_i}$. Define $F$ on this compact model by the left $\Gamma$-average of
$$
       \phi(k)\mathbf1_{k_1 y_1=x_1}\mathbf1_{k_2 y_2=x_2}.             \tag{1}
$$
It descends to an actual weight-two automorphic function. The reversal of the line subscripts in (1) comes from the evaluation at $k=q^{-1}$ on the old components. In the projected-vector evaluations below the original two incidences are inserted at the selected generators explicitly. This distinction is necessary because right multiplication of a generator by $j$ can exchange the two split logarithmic markings at a good fixed norm. Scalar products with global automorphic test vectors can always be taken before the left average in (1).

The right invariants at $\ell_i$ contain the Iwahori fixing the line $y_i$ modulo $\ell_i$. At the old places $F$ has the same right torus invariance as $f$. For old compact integral units this follows immediately on $\widehat C$. At three also take the distinguished ramified torus uniformizer $\delta=\sqrt{-3}$. Restore the compact representative after right translation at three by rational left multiplication by $\delta^{-1}$. At three the maximal-order unit group is normal in the division algebra. At all other places outside three the compensating element is a unit. Its components at $\ell_1,\ell_2$ are diagonal and fix the two left test axes. They continue to fix their translates by $\Gamma$, since $\Gamma=\langle j,\mu_6\rangle$ permutes the two axes. The original $\phi$ takes the same value by its actual old torus character. This proves the claimed full torus invariance. All remaining nonold finite components of $F$ are spherical.

For $i=1,2$ choose a local torus element $t_i$ whose image lattice is the neighbor with residue line $y_i$. Let $r_i\in K^\times$ be a rational generator for the corresponding neighbor of line $x_i$, namely the generator above $\ell_i$ or its conjugate that produces that image line. Its other good components are units. Write $R_i=R(t_i)$ on the right and use the real compact inner product. On functions of just the old compact components put
$$
      c=\frac{\int \phi(k)\phi(r_{2,\rm old}^{-1} k_{\rm old})\,dk}
                  {\int\phi(k)^2\,dk},\qquad
       d_i=\ell_i+1,\qquad s_i=\frac{a_{\ell_i}(E_{225})}{d_i}.      \tag{2}
$$
This is a fixed rational $c\in[-1,1]$ from finite rational tables, and depends only on the old class of the selected $r_2$. The function on the translated old compact in this integral need not by itself descend modulo $\Gamma$.

Strong multiplicity one together with the single toric lines at $2,3,5$ identifies the part of the original $\Pi$ with the symmetries of $F$: it is contained in the four-dimensional span of $f,R_1 f,R_2 f,R_1R_2 f$. Conversely these vectors all belong to that subspace of $\Pi$. Indeed the Iwahori fixed space at each good split prime has dimension two and is spanned by a spherical vector and its neighbor translate. The other local lines have already been fixed. In this basis the Petersson Gram matrix divided by $\|f\|^2$ is the tensor product of $\left(\begin{smallmatrix}1&s_i\\s_i&1\end{smallmatrix}\right)$: the common one-neighbor matrix coefficient is $a_{\ell_i}/(\ell_i+1)$ by the spherical Hecke equation. Both matrices are invertible by the Hasse bound.

For $J\subset\{1,2\}$, the inner product of $F$ with $\prod_{i\in J}R_i f$ can be evaluated before its left average. On the support of (1), $k_i t_i$ has the same image lattice as $r_i$ for each $i\in J$. Rational left reduction by $\prod_{i\in J}r_i^{-1}$ therefore gives integral components at those two places, and at the remaining good places as well. When both places occur the extra component from the other rational generator is an integral torus unit. It preserves the relevant axis, so the reduction still works. All these integral good components disappear in evaluating the spherical $f$. The old integrand becomes $\phi(k)\phi((\prod_{i\in J}r_i)_{\rm old}^{-1}k_{\rm old})$. The mask has Haar mass $1/(d_1d_2)$. Since $r_1$ and its conjugate are on the full old normal ray, insertion of $r_1$ makes no change anywhere on the old compact table, even on the left of $k_{\rm old}$. Thus the four normalized inner products are
$$
       \frac1{d_1d_2}\,(1,1)\otimes(1,c).
$$
Inverting the Gram matrix computes the exact global $\Pi$-projection:
$$
 \boxed{\displaystyle
   P_\Pi F=
       \frac{1+R_1}{d_1(1+s_1)}
       \frac{(1-s_2c)+(c-s_2)R_2}{d_2(1-s_2^2)}\,f .}             \tag{3}
$$
In particular this projected automorphic vector is always nonzero, without an assumption about the primary group.

## The precise effect on the study-prime measure

For a split study prime $p$ outside the fixed auxiliary and old places, the terminal and parent evaluations of $R_i f$ are those of $f$ after the same multiplication of its slope by a $p$-unit. Indeed on the genuine $p$-only tree at the old identity, the idele $t_i$ can be transferred by its rational $K$-generator $u_i$. Its other good components are spherical; its old components belong to the target torus and act trivially on the right. At the study prime its inverse is diagonal, with ratio $\bar u_i/u_i$ or the reciprocal according to the slope convention. Thus for the corresponding actual translation $[\tau_i]$ of the principal slope variable we have $\Theta_{R_i f}=[\tau_i]\Theta_f$. More explicitly a ball evaluated at slope multiplied by $\bar u_i/u_i$ gives a pushforward by $u_i/\bar u_i$ on moments using $\int\chi(t)\,d\mu(t)$. In the split marking $t$ is first divided by second, hence $\tau_i=\langle u_i/\bar u_i\rangle$. Each $\tau_i$ has nonzero logarithm since the two distinct conjugate prime ideals occur with opposite valuations.

The exact polynomial in these two translations supplied by (3) has augmentation
$$
               \frac{2(1+c)}{d_1d_2(1+s_1)(1+s_2)}.                 \tag{4}
$$
If $c\ne-1$ this is a fixed nonzero rational number. If $c=-1$ the second numerator is $(1+s_2)(1-[\tau_2])$, which has exactly a simple zero on the principal-weight disk at zero. The first numerator has augmentation two. In both cases the horizontal order of the genuine projected vector is exactly the order of $\Theta_f$ plus the indicated zero or one. In particular taking a pure torus translation in this component cannot turn a vanishing quadratic coefficient of a higher-order original period into an independent nonzero quadratic coefficient. All original finite local conditions and the ordinary parent have survived this calculation.

The values of (3) at the two-marked generators of the preceding paper can nevertheless be kept nonzero. Write $q_i=\lambda+jb_i$ for those three generators, now indexing $i=0,1,2$ as before, and set
$$
 w_*=\phi((q_i)_{\rm old}^{-1}),\qquad
 w_2=\phi(r_{2,\rm old}^{-1}(q_i)_{\rm old}^{-1}).
$$
Both are independent of $i$. At two the old arguments differ only within the compact sign kernel; at three and five they are equal at the old precision. The same holds after the fixed left translation by $r_2^{-1}$. On $q_i^{-1}$ the prescribed two line conditions hold, so the same rational reduction as in the inner product calculation applies term by term. Up to the fixed nonzero common factor from (3), the value is
$$
                (w_*+c w_2)-s_2(c w_*+w_2).                          \tag{5}
$$
The first factor $(1+R_1)$ supplies a factor of two. For $|c|<1$, the linear polynomial in (5) is nonzero since $w_*\ne0$ and its two coefficients could vanish only if $c^2=1$. For $c=\pm1$, equality in compact Cauchy–Schwarz gives $\phi(r_{2,\rm old}^{-1}k)=c\phi(k)$ on the whole finite table and thus $w_2=cw_*$. Formula (5) is then also nonzero for $|s_2|<1$. One may choose $\beta$ in its prescribed ray to avoid a possible root of (5): $s_2$ tends to zero in size as $N\beta\longrightarrow\infty$ and is never zero. Indeed at a good split rational prime the CM Frobenius generates one of the two split prime ideals, whereas an imaginary element of $K$ of trace zero has norm three times a rational square. The fixed old classes giving $c,w_*,w_2$ are unchanged in this choice. Choose $\lambda$ afterwards as in the preceding proof.

If the same two line incidences are inserted to evaluate the three selected shells on this global projected vector, each surviving representation has the value just computed. To check rotations, $(u,v)$ on $(a,b)$ are generated by left and right $\mu_6$ and conjugation by $\delta$, which commute with both toric translates in (3); the indicated two axes remain fixed. The finite nonzero multiple of $\log_p(2)^2$ from the second difference therefore survives at these marked generator readings with the genuine $P_\Pi F$ as input. The incidences are still present in this last evaluation. Dropping them gives (3)–(4) for the ordinary tree period, whose quadratic nonvanishing remains the arithmetic question.

## Exact control of a finite block of additional norms

The sizes of the two auxiliary primes can be chosen to separate an entire prescribed finite block. Let $M$ be fixed first. Prescribe $\ell_2>M$ and $\ell_1>M\max_i Nb_i$, in addition to the previous ray and nonvanishing conditions. For $m\le M$ prime to $30\ell_1\ell_2$, apply the same masks to the norm $mn_i$. Apart from quaternion axes, every surviving generator has the form
$$
   a'=\lambda C,\qquad b'=b_i C',\qquad NC=NC'=m .                    \tag{8}
$$
Indeed $Na'=g\ell_1$ with $1\le g\le m$, since $mn_i=m\ell_1+mNb_i<(m+1)\ell_1$. Reduction modulo $\ell_2$ gives $g\equiv m\bmod\ell_2$, using $\beta\mid b'$ and $\ell_2\mid Nb_i$. Thus $g=m$ and $Nb'=m Nb_i$. After division by $\beta$ the valuations at the unique old primes recover exactly the prescribed factors of $b_i/\beta$, because $(m,30)=1$. This proves (8) in both directions.

For example, fix a sufficiently large split $p$ on the full old ray and a finite depth $d\ge2$ first; then choose $M\ge p^d$. At $m=p^d$ write $C=u\pi^r\bar\pi^{d-r}$ and $C'=v\pi^{r'}\bar\pi^{d-r'}$. A unit-slope primitive image modulo $p^d$ occurs precisely for the two corners $r=r'=0$ and $r=r'=d$. If the first column generates the unit-slope line both its entries must be units, and likewise for the second column. The full old weight of both families is $w_*$ by the ray and the unit rotations. The first slopes are unit rotations of $\lambda/b_i$ and the second slopes are unit rotations of $-\bar b_i/\bar\lambda$. Both split markings must be kept. Using these specific algebraic lifts of the slopes to form logarithmic weights, the sum over marked generators is exactly
$$
    36w_*\left(\log_p(\lambda/b_i)^2+
                        \log_p(\bar b_i/\bar\lambda)^2\right).         \tag{9}
$$
Other lifts of a residue slope change this squared logarithm by an element of $p^{d+1}\mathbf Z_p$, because the logarithms of units lie in $p\mathbf Z_p$. Thus the second difference of the genuine finite-sphere readings is congruent to $144w_*h^2\log_p(2)^2$ at this precision. The two split logarithms in (9) need not have the same squares separately. The choices of the auxiliary primes in this argument follow the depth; this is a finite-block assertion, not a measure identity on arbitrarily deep spheres at two fixed level-one markings. Furthermore (9) uses the two raw incidences in a mixed shell, whereas (3) gives the global projected vector on the unmarked sphere. These are the explicit remaining distinctions in transferring the nonzero logarithmic square.
