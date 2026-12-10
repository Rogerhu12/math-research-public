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


## 补证：Two fixed split primes at every flag depth and the full global old projection

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-fixed-split-primes-at-arbitrary-flag-depths-for-the-original-definite-row.md)。以下保留全部证明正文。

# Two fixed split primes at arbitrary flag depths for the original definite weight-two row

Take $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and the rational toric weight-two quaternionic vector $f$ of [the global old component](../notes/2026-12-09-the-original-global-old-component-of-the-two-split-flag-vectors.md). The definite algebra has discriminant three and the Euclidean order is $\mathcal O_K+j\mathcal O_K$, with $j^2=-1$. The complete original toric character of $f$ is trivial. The two auxiliary primes $\ell_1,\ell_2$, the distinguished primes $\lambda,\beta$ above them, the left and right torus axes $x_i,y_i$, and the old normalization of $f$ are fixed once. This includes the choice in that source which makes the depth-one projected marked value nonzero. In particular $\lambda$ is on the full old normal ray. The two incidence conditions at positive depths $e,d$ are now
$$
 k_1 y_1=x_1\bmod\ell_1^e,\qquad k_2 y_2=x_2\bmod\ell_2^d.
$$
All four axes are represented by the same coordinate lines over the local integers as at depth one. At an actual quaternion generator $q=a+jb$, the two conditions on $k_i=q_i^{-1}$ read $\lambda^e\mid a$ and $\beta^d\mid b$, provided its norm is a unit at the auxiliary primes. The resulting global function $F_{e,d}$ is the left-$\mathcal O^\times$ average of the product of the two indicators with the original old compact function $\phi(k)=f(k_{\rm old})$. The average has the same right old symmetries as before: in particular $\delta=\sqrt{-3}$ acts on the left test lines after right translation by the ramified old torus uniformizer, and is diagonal at both split primes at arbitrary depth.

## An explicit global old projection at all depths

For either of the two primes write $\ell$ for its rational norm, $R$ for right translation by the torus element whose standard lattice is the neighbor $y$, and $r\in K^\times$ for the rational generator whose standard lattice is the neighbor $x$. Its powers produce the successive vertices along the same axis. Define the real, rational, periodic sequence
$$
 c_j=\frac{\int\phi(k)\phi(r_{\rm old}^{-j}k_{\rm old})\,dk}
            {\int\phi(k)^2\,dk},\qquad
 c_0=1,\quad c_{-j}=c_j .
$$
The period comes from the finite old compact quotient on which $\phi$ is defined. At $\ell_1$ all $c_j=1$. Set $a=a_\ell(E)$, $s=a/(\ell+1)$, $d_b=(\ell+1)\ell^{b-1}$ for $b\ge1$, and
$$
 D_1=1-s^2,\qquad D_2=(1-\ell^{-2})(1-s^2).
$$
The Hasse bound makes both positive. Put
$$
 w_0(X)=1,\qquad w_1(X)=X-s,\qquad
 w_j(X)=X^{j-2}(X^2-aX/\ell+1/\ell)\quad(j\ge2).
$$
Then the original global automorphic projection is
$$
 P_\Pi F_{e,d}=V_{1,e}(R_1)V_{2,d}(R_2)\,f,                         \tag{1}
$$
where the single-prime factor at depth $b\ge1$ is
$$
 V_{\ell,b}(X)=\frac1{d_b}\left(1+\frac{c_1-s}{D_1}w_1(X)
 +\frac1{D_2}\sum_{j=2}^{b}
       (c_j-a c_{j-1}/\ell+c_{j-2}/\ell)w_j(X)\right).              \tag{2}
$$
Here $\Pi$ has at its old places the physical $E$-toric line, at both marked places its unramified local representation, and at every other finite place the same spherical vector. In particular the original prime three is still part of (1).

For the proof, the $K_0(\ell^b)$-fixed space of the unramified generic principal representation has dimension $b+1$. For example, in its induced model the double quotient of the maximal compact by the two Borels (one modulo $\ell^b$) has $b+1$ orbits, indexed by the truncated intersection length with the standard line. The inducing characters are unramified. The vectors $f_j=R^j f$, $0\le j\le b$, are fixed by this congruence stabilizer in the selected axis convention. Their normalized Gram entries are $\Phi_{|i-j|}$ where $\Phi_0=1$, $\Phi_1=s$ and
$$
                 \ell\Phi_{k+1}=a\Phi_k-\Phi_{k-1}\quad(k\ge1).
$$
This is the spherical adjacency recursion on the tree. Thus $w_j(R)f$ is orthogonal to all $f_i$ with $i<j$: for $i\le j-2$ this follows from the recursion and for $i=j-1$ from $(1+1/\ell)s=a/\ell$. Its normalized squared norm at $j=1$ is $D_1$. At $j\ge2$ it is its pairing with $f_j$, namely $1-as/\ell+\Phi_2/\ell=D_2$. This proves both linear independence and the asserted diagonalization.

The measure of the depth-$b$ incidence is $1/d_b$, the reciprocal of the number of primitive lines modulo $\ell^b$. On its support $k$ maps *every* point of the segment from the central vertex to vertex $b$ of the $y$-axis to the corresponding point on the $x$-axis. For the test vector $R^j f$ this permits rational reduction by $r^{-j}$ at the old components, valid for all $j\le b$. For two primes together the rational generators commute and each is a unit on the other marked apartment. The old integrals factor as $1\cdot c_j$ since $r_1$ is on the full normal ray. These are exactly the pairings with the two triangular bases in (2). Compact integration can be done before the left-unit average. The local multiplicity-one torus conditions at the old places complete the global projection proof. Thus the only possible denominators of **all** (2), independent of depth, are supported at a fixed finite set: the old correlation denominators, $\ell$, $\ell-1$, $\ell+1$, and the divisors of $(\ell+1)^2-a_\ell^2$ for the two fixed primes.

## An arbitrarily long mixed-norm block with no new primes

Use the fixed dyadic scaling $2^h$, $h>0$, and the old factor $B=2^{d_2}\delta^{d_3}5^{d_5}$ of [the two split-axis markings](../notes/2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md). It was chosen so that $q_i=\lambda+j\,2^{hi} B\beta$ for $i=0,1,2$ have one nonzero old value $w_*$, unchanged by independent unit rotations. Take $d\equiv1$ modulo the period of $\beta$ in a common finite old congruence quotient. Write
$$
 b_i=2^{hi} B\beta^d,\qquad n_i=N\lambda^e+Nb_i.
$$
The old value on $\lambda^e+jb_i$ is still $w_*$. For any finite $M$ one can choose $d,e$ successively large enough that
$$
             \ell_2^d>M,\qquad \ell_1^e>M\max_i Nb_i.                \tag{3}
$$
These requirements are compatible with any fixed positive arithmetic progressions through $1$ for both depths. The indices $n_i$ are units at both auxiliary primes and at $2,3,5$, by their fixed old residues.

For every $m\le M$ coprime to $30\ell_1\ell_2$, the nonaxial marked generators of norm $mn_i$ are precisely
$$
       a'=\lambda^e C,\quad b'=b_i C',\qquad NC=NC'=m.              \tag{4}
$$
Indeed $Na'=g\ell_1^e$ for some $1\le g\le m$ by (3). Reducing the norm equality modulo $\ell_2^d$ forces $g\equiv m\bmod\ell_2^d$. Thus $g=m$, $Nb'=mNb_i$. Removing $\beta^d$ leaves precisely the prescribed factors over the old primes: $2,5$ are inert and $3$ ramified in $K$, so the norm determines their ideal valuations, and $m$ is prime to them. This proves the two divisibilities and both norm equalities. Conversely (4) gives all solutions and both marks.

Fix a sufficiently large split study prime $p$ on the full old ray and an arbitrary $H\ge2$, with $M\ge p^H$. For (4) at $m=p^H$ the two coordinates $C,C'$ have the shapes $u\pi^j\bar\pi^{H-j},v\pi^k\bar\pi^{H-k}$. For a primitive unit-slope image at $p^H$ exactly one column generates its line with both entries units. The two possibilities are $j=k=0$ and $j=k=H$, with $36$ unit rotations each. Their distinguished slope lifts are unit rotations of $\lambda^e/b_i$ and $-\bar b_i/\bar\lambda^e$, respectively. Since the full old orbit is fixed by the study ray, the raw marked sum of squared logarithms on these actual lifts is
$$
        36 w_* \bigl(\log_p(\lambda^e/b_i)^2+
                              \log_p(\bar b_i/\bar\lambda^e)^2\bigr).
$$
Other lifts give the same result modulo $p^{H+1}$ after excluding fixed old denominators. The second difference in $i$ is therefore congruent to the nonzero $p$-adic number $144 w_* h^2\log_p(2)^2$ at this precision. This is an unbounded-depth reading with the **same two rational auxiliary primes** for every study prime. Its flag depths and mixed indices change.

## Simultaneous approximation of the depth-one projected measure

The slope translation induced by $R$ on the original pure wild measure is $X=[\langle u/\bar u\rangle]$ for the rational $K$-generator of the $y$-axis, in the column and pushforward conventions of (1). This applies to both endpoints of the ordinary edge; hence $R^j$ gives $X^j$, with the original unit root and parent term. At every sufficiently large split $p$ all the polynomial operators (2) are integral in the principal Iwasawa algebra. For any prescribed finite quotient modulo $p^a$ and $\Gamma_p^{p^s}$ of that algebra one can arrange simultaneously
$$
 V_{1,e}(X_1)=V_{1,1}(X_1),\qquad
 V_{2,d}(X_2)=V_{2,1}(X_2)                                         \tag{5}
$$
in the quotient, and (3) for any $M$.

Indeed for each prime let $L$ be a common multiple of the old periods and of the order of $\ell$ in $(\mathbf Z/p^a)^\times$. If $b-1$ is divisible by $L p^{s+a}$ then $\ell^{b-1}\equiv1\bmod p^a$. The terms at $j\ge2$ in (2) have the form $u_j X^{j-2}(X^2-a_\ell X/\ell+1/\ell)$ with $u_j$ periodic modulo $L$. A whole block of $L p^s$ terms repeats in the specified quotient, and the number of blocks is divisible by $p^a$. This proves (5), and arbitrarily large depths can be chosen in these same progressions. In particular the full original-component measures converge in the completed group ring to the depth-one projected measure along such choices, including simultaneous convergence at any fixed finite set of finite characters. Its multiplicative factor relative to the native measure has the depth-one augmentation computed in the cited global projection.

There is also an integral comparison at the selected generators before taking any sphere average. Let $T_{\rm old}$ on the fixed integral compact table act by $\phi(k)\mapsto\phi(r_{\rm old}^{-1}k)$. It has finite order, so the block proof works in the group ring of this finite cyclic group as well, taking $L$ also divisible by this order. On any generator satisfying both prescribed flags, rational reduction gives exactly the old compact evaluation of $V_{1,e}(T_{1,\rm old})V_{2,d}(T_{2,\rm old})\phi$. The two surviving corners in (4), including their rotations, have the same compact reading as the three selected base generators by the old ray, the dyadic sign invariance and the original complete torus invariance. Thus their common projected value is congruent modulo $p^a$ to the nonzero depth-one value (5) of the cited global projection. In particular it is a unit for all sufficiently large $p$ after the fixed choices. The finite angular read obtained **with the same two incidences inserted** therefore continues to see the logarithmic square when the input has been projected onto the original $\Pi$. On the unmarked study tree its projected measure instead has the precise value in (1), (2) and (5). The global projection and the additional two line tests occur at different positions in these equalities. To transfer the finite angular read to the native quadratic coefficient still requires an identity removing the two incidences after projection. No variation in the two auxiliary rational primes is required for this remaining problem.

## 补证：The genuinely unmarked norm-thirteen shell and its original and quadratic toric components

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md)。以下保留全部证明正文。

# The unmarked norm-thirteen shell of the original definite row and its quadratic toric component

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O_K=\mathbf Z[\omega]$, $\delta=1+2\omega$. Use the rational weight-two vector $f$ in the definite representation $\Pi=\mathrm{JL}(\mathrm{AI}_K\bar\psi_E)$ with the trivial full toric line at $2,3,5$ and the spherical vector elsewhere, as in [the definite CM comparison](../notes/2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md). The quaternion algebra $B=K+jK$, $j^2=-1$, $jz=\bar z j$, has the norm-Euclidean order $\mathcal O=\mathcal O_K+j\mathcal O_K$. Keep all twelve generators of each right ideal. As in [the fixed horizontal shells](../notes/2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md), for $q=a+jb$ of norm prime to $30$ write $W(a,b)=f(q_{\rm old}^{-1})$. In particular $W(a,b)$ is unchanged by independent $\mu_6$ rotations, interchange or simultaneous conjugation of the coordinates. The original mass is $f(o)=0$.

There is an actual nonzero rational number
$$
 w=W(1,2\delta)=-W(2,3)
$$
in this original vector. At every split prime $p>13$ of $K$ the complete shell of norm thirteen therefore has the exact logarithmic reading
$$
 \sum_{\substack{Na+Nb=13\\ ab\ne0}}
       W(a,b)\log_p(a/b)^2
             =54w\log_p(3)\log_p(16/3)\ne0.                         \tag{1}
$$
Both embeddings and $\log_p(p)=0$ give this identity. Only the terms at which a slope does not exist are omitted, and their original weights are zero. There is no angular projector, auxiliary level, coordinate polynomial, or selected flag in (1).

## A finite compact model for the original table

Normalize the rational compact vector to primitive integral values. At two the original compact type on $\mathrm{GL}_2(\mathbf Z_2)$ is its sign character modulo two. For a unit $a+jb$ this sign is $+1$ if $Na$ is odd and $-1$ if $Na$ is even. Indeed the residue torus $\mathbf F_4^\times$ consists of the even permutations; in the other case reduction belongs to $j\mathbf F_4^\times$ and $j$ is Frobenius on the residue torus. The two cases exhaust the units since the norm is $Na+Nb$.

At three the original discrete-series conductor is five. The conductor-level formula for the division algebra gives trivial action of $1+\mathfrak P_D^4=1+9\mathcal O_{B,3}$; see Prasad, *Trilinear forms for representations of GL(2) and local epsilon-factors*, section 6 for the division-algebra level convention. At five the local representation is the depth-zero supercuspidal of conductor exponent two, with the original compact vector fixed by the principal congruence kernel modulo five. These compact descriptions are also those of the definite comparison. Write $\mathcal O_m=\mathcal O_K/m$. Modulo $m=9,5$ the right action of $\mathcal O_K^\times$ locally multiplies the two coordinates simultaneously. Thus after taking the indicated local unit invariants the compact arguments can be represented by the lines $[a:b]$ over $\mathcal O_m$ with norm-unit condition $Na+Nb\in(\mathbf Z/m)^\times$. This means all primitive lines at three (the norm of a unit residue is $1\bmod3$), and the twenty nonisotropic lines of $\mathbf P^1(\mathbf F_{25})$ at five. There are $81+27=108$ lines at three. This compact function space is allowed to contain other representations.

The global class set is represented by the maximal compact modulo the twelve left units of $\mathcal O$. Left $\omega$ on the two projective parameters has sign $+$ and left $j$ has sign $-$ after the dyadic sign has been stripped. Right translation at three by the original torus uniformizer $\delta$ is trivial. Restoring the compact representative by rational left $\delta^{-1}$ gives the simultaneous flip $[a:b]\mapsto[a:-b]$ at three and five with sign $+$; its dyadic unit has reduction one. Within these invariants the true nonzero global vector remains nonzero: the class number is one and the whole compact quotient is being used. After imposing the two unit actions and this flip there are 182 independent signed orbit variables.

For a good prime $\ell$, choose all generators $q$ of norm $\ell$ modulo right units, giving $\ell+1$ representatives. At a compact argument the Hecke matrix is the sum of left translations by $q^{-1}$ on the two projective parameters, with the dyadic sign retained. This follows by writing each good neighbor as $q$ times an integral lattice and reducing by $q^{-1}$ on the left. On the remaining old arguments rational central rescaling replaces $q^{-1}$ by $\bar a-jb$. Coordinate multiplication on a compact line by $a+jb$ is
$$
     [u:v]\ \longmapsto\
       [au-\bar b v:\;bu+\bar a v].
$$
The eigenvalue to impose is the ordinary integer $a_\ell(E)=-\sum_{x\bmod\ell}(\frac{x^3+225}{\ell})$. All the matrices, orbit identifications and these eigenvalue computations are given in [the exact certificate script](../scripts/verify_original_225_definite_small_shells.py).

The [Actions certificate and its job log](https://github.com/Rogerhu12/math-research-public/actions/runs/48420090384/job/148718657375) ran the script from commit $\,\mathtt{c753c151282e9e3f6552f7d157f5252d3f08cbb3}$ with trigger $\mathtt{465a5f1aa2b290c4cc02ea3c7ad5eb3ace9d93df}$. Its check field has order 1009. The successive integral Hecke matrices give the following dimensions of the simultaneous solution space over that field.

| $\ell$ | $a_\ell(E)$ | Remaining dimension |
| --- | ---: | ---: |
| 7 | $-4$ | 6 |
| 11 | $0$ | 6 |
| 13 | $-7$ | 2 |
| 17 | $0$ | 2 |
| 19 | $-7$ | 1 |

On the resulting normalized line the computed values of $W(1,2\delta),W(2,3)$ are $1008,1$. A primitive integral representative of the actual rational automorphic line reduces nontrivially in the entire compact table and satisfies every imposed Hecke equation. It must therefore lie on this very line modulo 1009. In particular each value is nonzero in characteristic zero. The calculation uses no choice of the study prime and does not identify the exact rational normalization of the two values from the modular residues.

## The exact two values and the original logarithms

Only the unordered coordinate-norm partitions $(1,12)$ and $(4,9)$ occur off the axes. This follows from the norms in $\mathbf Z[\omega]$ up to thirteen. For $(1,12)$ representatives up to units are $(1,2\delta)$, and for $(4,9)$ they are $(2,3)$. In each case the full two orders and independent unit rotations give exactly 72 generators. For the axes the old value is $f(o)$ since the generator lies in $K^\times$ or $jK^\times$, the old toric character is trivial, and $j$ is in the normalizer of its one-dimensional line. The spherical equation at the original root is
$$
       0=12\,a_{13}f(o)=72W(1,2\delta)+72W(2,3).
$$
This proves the exact asserted opposite signs, independently of the reduction field. Since $2\log_p\delta=\log_p3$ and units of $\mu_6$ have logarithm zero, the difference of the two squared logarithms is
$$
 (\log_p2+\tfrac12\log_p3)^2-(\log_p2-\log_p3)^2
       =\tfrac34\log_p3\cdot\log_p(16/3).
$$
Both rational arguments are $p$-units and neither is a root of unity. Multiplication by $72w$ proves (1). For the holomorphic weight $4p-2$ source $F_{p,0}$ of the fixed-shell comparison this also gives, at all sufficiently large split primes,
$$
       [Q^{13}]F_{p,0}\ \equiv\
              54w\,q_p(3)\,q_p(16/3)\pmod p ,                        \tag{2}
$$
where $q_p(t)=(t^{p-1}-1)/p\bmod p$ for a unit. Indeed $q_p$ is additive under multiplication and $p^{-2}a^{p-1}b^{p-1}(a^{p-1}-b^{p-1})^2$ reduces to $q_p(a/b)^2$ on this shell. Formula (1) is an exact nonvanishing statement, whereas (2) can vanish at a particular prime.

## The two angular rows at thirteen

In the fixed split model $q$ acts by the matrix with columns $(a,b)$ and $(-\bar b,\bar a)$. A generator of norm thirteen determines the image line of its right ideal. At $\lambda\mid13$ one has $\delta\equiv\pm6\bmod\lambda$. The representative $1+2j\delta$ has slope $\pm1$, a quadratic residue in $\mathbf F_{13}^\times$, and $2+3j$ has slope $2/3=5$, a nonresidue. Rational $\mu_6$ rotations act projectively on these slopes by $\mu_3$, and rational $\delta$ adds $-1$ with exactly the old sign already included. Thus the six residue slopes all have value $w$ and the six nonresidue slopes have value $-w$. The real adelic norm character $\Omega=\epsilon_{13}\circ N_{K/\mathbf Q}$ supplies exactly this quadratic character of the unit ratio at thirteen. Indeed on the split units its value is the product of the two quadratic characters, equivalently the character of their ratio. It has trivial central character, trivial compact units away from thirteen and trivial real-infinity component. Its value on the old ramified uniformizer is $\epsilon_{13}(3)=1$.

For an explicit test vector, take at thirteen the translate of the spherical vector by a matrix carrying the root lattice to the neighbor of slope one. Its toric integral against $\Omega$ is computed by letting the local integral torus units range over the twelve unit slopes. In the full adelic integral the torus class number of $K$ is one, so finite integral units and the compact archimedean factor generate the quotient modulo rational points and the center. The other integral components act on the prescribed old lines trivially. The global units cause no incompatibility since $\Omega$ is a genuine global character. With probability Haar on the twelve unit slopes this period is $w$; changing the common adelic Haar normalization multiplies by a nonzero scalar. Waldspurger's toric formula therefore gives
$$
                  L(E\otimes\epsilon_{13},1)\ne0 .
$$
Indeed the two CM factors of $L(\Pi_K\otimes\Omega,1/2)$ are the two conjugate Hecke characters of this same elliptic twist, whose Hecke $L$-functions agree by conjugation of ideals. Thus the rational curve $y^2=x^3+494325$ has analytic and algebraic rank zero and finite usual Tate–Shafarevich group, by the rank-zero theorem for modular elliptic curves over $\mathbf Q$.

There is a related measure identity, keeping the distinction between the two angular rows. At a sufficiently large ordinary study prime $p\ne13$ write $\nu_+,\nu_-$ for the pure wild measures of one translated thirteen-neighbor of each of the two unit-slope classes. On a fixed class all six measures agree: the rational rotations used above rotate the study-prime argument by an element of $\mu_6$, which has trivial principal part, and carry both the terminal and parent vertices to the corresponding vertices. The two axial translates act by $[\tau^{\pm1}]$ for $\tau=\langle u/\bar u\rangle$ with $u$ a generator above thirteen. The full Hecke equation gives
$$
    6(\nu_++\nu_-)=\bigl(a_{13}-[\tau]-[\tau^{-1}]\bigr)\Theta_f.    \tag{3}
$$
The $\epsilon_{13}$-weighted difference has nonzero spherical toric mass. The difference of the two underlying spherical values at the unmodified study-prime root is $2w$. Axial translations at the study prime act on this quadratic line with scalar $\epsilon_{13}(p)$: reduction of a principal $\pi$ at thirteen has quadratic ratio character $(\frac{\pi/\bar\pi}{13})=(\frac{p}{13})$. Subtracting the two axial contributions in the original ordinary stabilization therefore gives
$$
      (\nu_+-\nu_-)(1)=2w\,(1-\epsilon_{13}(p)/\alpha)^2 ,           \tag{4}
$$
where $(1)$ denotes total mass and $\alpha$ is the original unit root. Here the unit average defining the quadratic projection can be applied before computing the axial values; the two torus rotations have precisely its quadratic eigencharacters. The factor is nonzero, since a Frobenius eigenvalue of a good elliptic curve cannot be $1$ or $-1$ at a rational prime greater than one.

The original study-prime quadratic coefficient belongs to the sum row (3). The fixed unmarked shell (1) and the nonzero mass (4) retain the difference of the two norm-thirteen classes. Passing from these readings to a nonzero quadratic coefficient of the unmarked $p^2$-sphere still needs a relation between the two rows.

## 补证：The norm-seven involution and a spherical-seven return to the original quadratic reading

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-norm-seven-involution-carrying-the-thirteen-neighbor-measures-to-the-native-quadratic-row.md)。以下保留全部证明正文。

# A norm-seven involution carrying the marked thirteen-neighbor measures to the native quadratic row

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, the discriminant-three algebra $K+jK$, $j^2=-1$, $ja=\bar a j$, and the same rational definite weight-two vector $f$ of $E:y^2=x^3+225$ as in [the unmarked norm-thirteen shell](../notes/2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). At $13$ denote the spherical root by $o$ and its fourteen neighbors by $x\in\mathbf P^1(\mathbf F_{13})$, using first coordinate divided by second. Write $v_x=R(g_x)f$ where the local element $g_x$ carries $o$ to $x$. This does not depend on its right maximal-compact factor. The original $p$-spherical root values of $v_x$ on the two axes are zero. For the six nonzero squares they equal one fixed $w\ne0$, and for the six nonsquares they equal $-w$. Nonvanishing is certified by the exact finite Hecke calculation in the cited source.

Let $\chi$ be the quadratic character of $\mathbf F_{13}^\times$, extended by zero at $0,\infty$, and set
$$
 U_\pm=\tfrac16\sum_{\chi(x)=\pm1}v_x,\qquad
 v_\chi=\sum_x\chi(x)v_x=6(U_+-U_-).
$$
The vector $v_\chi$ gives the nonzero toric period for the genuine quadratic character $\epsilon_{13}\circ N_{K/\mathbf Q}$, whose two elliptic factors are both $y^2=x^3+494325$ of rank zero. Thus $U_+$ already has a nonzero fixed root mass, and no negative weights occur in its definition. The native study-prime measure is $\Theta_f$ on the pure wild branch at a sufficiently large good split ordinary prime $p$. Write
$$
  C=[\tau]+[\tau^{-1}],\qquad a=a_{13}(E)=-7,\qquad
  \tau=\langle\lambda/\bar\lambda\rangle
$$
for a generator $\lambda$ above thirteen. The brackets denote the two true translations of principal slopes; the sum does not depend on the axis orientation.

There are exact equalities in the bounded principal Iwasawa algebra:
$$
 \Theta_{(R(q_{13})-1/6)v_\chi}
        =\frac{7C-a}{6}\Theta_f,\qquad
 \Theta_{R(q_{13})U_+}=\frac{2C+a}{18}\Theta_f,
 \qquad q=\delta+2j,\quad q^2=-7 .                                  \tag{1}
$$
Here $R(q_{13})$ acts at thirteen alone. The two multipliers have augmentations $7/2$ and $-1/6$. In particular each is a unit at the indicated study primes. The first formula removes the entire unknown reference measure with its actual coefficient. In the second formula the average of six genuine neighbors requires just one rotation. Both identify the original quadratic coefficient, including its normalization at the augmentation ideal, in a fixed, rotated reading.

## The complete finite permutation and the comparison of measures

The pure wild measure has the same value on all six $v_x$ with a fixed nonzero $\chi(x)$. Indeed the projective rotations of the two coordinates by the rational old torus units give $\mu_3$ at thirteen, and rational $\delta$ supplies the other sign, including the trivial distinguished uniformizer character at three. The combined six rotations also act at the study place by roots of unity; they leave a pure wild test invariant. This argument works on both the terminal vertex and its parent and therefore concerns the entire measure. At the two axes rational reduction by $\lambda$ or $\bar\lambda$ instead gives $[\tau]$ or $[\tau^{-1}]$ on $\Theta_f$. In particular
$$
 \Theta_{v_\infty+v_0}=C\Theta_f,\qquad
 6\Theta_{U_++U_-}=(a-C)\Theta_f.                                   \tag{2}
$$
The second identity is the genuine spherical Hecke relation of $f$ at thirteen.

For $\delta\equiv6\bmod\lambda$ the matrix of $q$ on residue lines sends $y$ to $(3y-1)/(y-3)$. It is an involution, and sends $\infty,0$ to $3,9$, respectively, both squares. For the conjugate marking it is conjugated by $y\mapsto-y$, which preserves both square classes. To determine the internal counts, evaluate the full sum
$$
      \sum_{y\in\mathbf F_{13}}\chi\bigl(y(y-3)(3y-1)\bigr)=2.
$$
The zero entries occur at $0,3,9$, the positive entries at $1,2,5,7,8,12$ and the negative entries at $4,6,10,11$. This is the product of the incoming and outgoing characters on the nonaxial part. From each square-source block two exits are axial, and from the nonsquare block there are no axial exits. The two inverse axial points are themselves squares. If $b$ counts exits from squares to squares, then there are $4-b$ mixed exits in each direction, and $2+b$ from nonsquares to nonsquares. The displayed sum equals $4b-6$, whence $b=2$. Thus for each of the following vectors the complete coefficients after $R(q_{13})$ can be replaced, **when taking the pure wild measure**, by the listed combinations:
$$
\begin{array}{c|l}
 v_\infty,\ v_0 & U_+\ \text{for each}\\
 U_+ & (v_\infty+v_0)/6+U_+/3+U_-/3\\
 U_- & U_+/3+2U_-/3 .
\end{array}                                                         \tag{3}
$$
The entries represent averages over the indicated residue classes. They do not assert equality of individual vectors in the full fourteen-neighbor representation. Subtracting the last two rows and multiplying by six gives $(v_\infty+v_0)-2U_-$ at the level of the measure. Since $v_\chi/6=U_+-U_-$, formulas (2) and (3) now give both identities (1). In particular the two different nonzero augmentations in (1) are determined on the actual fourteen edges.

## The same identities with a genuine study-prime fractional linear test

There is a rational realization that puts all non-thirteen changes in the formulas. For any vector $v$ spherical at $p$, extend the ordinary boundary measure before its restriction to the unit slopes: on the shadow of a vertex $z$ at depth $h\ge1$ the value is
$$
        \alpha^{-h}\bigl(v(z)-\alpha^{-1}v(\operatorname{parent}z)\bigr).
$$
Use the same fixed away-from-$p$ arguments in both entries, with the ordinary unit root $\alpha$ of $E$. This defines a bounded measure $\mathcal B_v$ on $\mathbf P^1(\mathbf Q_p)$ by spherical adjacency. For a continuous test $\Phi$ on the principal units write
$$
     \Phi_0(t)=\mathbf1_{\mathbf Z_p^\times}(t)\Phi(\langle t\rangle)
$$
on the whole projective line, with zero off the unit annulus. Then $\Theta_v(\Phi)=\mathcal B_v(\Phi_0)$.

The quaternion $q$ has norm seven. At $7$ its matrix has unit-slope image, and its inverse gives the same projective involution exchanging the root with that neighbor. At $2,3,5$ it is an integral unit; its action on the specified old vector is retained. For $v=U_+$ or $v_\chi$ put
$$
       v^{(q)}=R(q_2^{-1}q_3^{-1}q_5^{-1}q_7^{-1})v,\qquad
       m_q(t)=\frac{\delta t-2}{2t-\delta}.
$$
Here the subscripted elements are idelic elements supported at different primes. At thirteen $q$ is a unit, while at every other unlisted finite place $v$ is spherical. On evaluating $R(q_{13})v$ at a $p$-vertex, rational left multiplication by $q^{-1}$ removes its component at thirteen, inserts the four specified finite components and replaces that vertex by its image under $q_p^{-1}$. Weight two contributes no archimedean coefficient. The study matrix is a unit and preserves the central vertex and the parent map. Hence for **all** these tests
$$
        \Theta_{R(q_{13})v}(\Phi)=
                   \mathcal B_{v^{(q)}}(\Phi_0\circ m_q).            \tag{4}
$$
The affine denominator of $m_q$ and the full unit indicator in (4) are both required. For example, for the second moment take $\Phi(\langle t\rangle)=\log_p(t)^2$. Since the native mass and first moment vanish exactly, (1) gives in the original log coordinate
$$
 \mathcal B_{U_+^{(q)}}\bigl(\mathbf1_{m_q(t)\in\mathbf Z_p^\times}
                                  \log_p(m_q(t))^2\bigr)
                   =-\tfrac16\,\Theta_f(\log_p^2).                  \tag{5}
$$
The expression on the left is defined by zero outside the indicated clopen set. Likewise the difference of the mixed reading of $v_\chi^{(q)}$ and one sixth of the unmoved reading of $v_\chi$ equals $(7/2)\Theta_f(\log_p^2)$. This applies to the full quadratic coefficient over $\mathbf Q_p$, prior to reduction modulo $p$. The statements with the binomial-coordinate second coefficient follow from vanishing of the two lower coefficients of the respective right hand sides. Thus the criterion for the usual $p$-primary Tate–Shafarevich group from the definite comparison has an equivalent fixed mixed reading. The independent nonzero scalar $w$ is its unrotated spherical mass. Its existence does not determine the value of (5).

## Replacing the seven-neighbor insertion by its full spherical equation

One can restore a spherical input at seven and use a single specified thirteen-neighbor. Denote by $[\tau_{13}]$ the translation for $v_\infty$, and by $C_7=[\tau_7]+[\tau_7^{-1}]$ the sum of translations for the two axes above seven. In the same marking $\delta\equiv6$ modulo the chosen prime above thirteen, let $v_3,v_9$ be the actual translates belonging to the slopes $3,9$. Then
$$
\begin{aligned}
 \mathcal B_{R(q_3^{-1}q_5^{-1})v_3}(\Phi_0\circ m_q)
   &=\frac{a_7-C_7}{6}[\tau_{13}]\Theta_f(\Phi),\\
 \mathcal B_{R(q_3^{-1}q_5^{-1})v_9}(\Phi_0\circ m_q)
   &=\frac{a_7-C_7}{6}[\tau_{13}^{-1}]\Theta_f(\Phi).               \tag{6}
\end{aligned}
$$
On the right each group-ring operator acts on the measure before evaluation at $\Phi$. Under the conjugate marking take the two images of $\infty,0$ under the corresponding involution instead. Both single-edge inputs before the displayed old rotations have the nonzero spherical root value $w$. The old two-adic factor in (4) can be omitted here because $q_2=\delta+2j$ is a unit congruent to $1$ modulo two and hence acts by $+1$ in the sign type.

To prove the first equation apply $T_7$ to $v_\infty$. It is spherical at seven, with $a_7=-4$. The two axial terms give $C_7\Theta_{v_\infty}$. Indeed rational reduction by a principal generator above seven preserves the thirteen-axis lattice up to an integral torus unit, including on right translating the original spherical vector. Its other good components are spherical and its original old components act on their toric lines by one. The six remaining seven-neighbors form a single orbit of the global rotations on nonzero slopes in $\mathbf F_7$. As for (2), the $\mu_3$ from rational units and the extra sign from $\delta$ preserve the thirteen-axis, the old toric character and the pure wild test. Consequently the six associated measures have the same value on every $\Phi$. One of them is the neighbor of $q_7$, since its image has slope $\delta/2=\pm1\bmod7$. This gives
$$
   \Theta_{R(q_7)v_\infty}
       =\tfrac16(a_7-C_7)\Theta_{v_\infty}.
$$
This time rational left multiplication by $q^{-1}$ at a study-prime vertex removes the component at **seven**. At thirteen it inserts $R(q_{13}^{-1})v_\infty=v_3$, since the projective involution carries $\infty$ to $3$. The old three- and five-adic factors, the fractional linear change at $p$, and its unit indicator remain. This proves (6) for the first neighbor. The same calculation starting with $v_0$ uses $q_{13}^{-1}(0)=9$. This proves both rows while keeping all eight seven-neighbors. No auxiliary incidence is applied to the quaternion generators in (6).

The two multipliers in (6) have augmentation $(-4-2)/6=-1$. In particular either single mixed logarithmic square equals $-\Theta_f(\log_p^2)$ exactly, since the native two lower moments vanish. The unmoved $K$-period at the selected thirteen-edge and the transported period are different: the image of a thirteen-axis for $K$ is an axis for the conjugate torus, while it belongs to the square off-axis orbit for the original torus. Thus the independent mass $w$ calibrates the unmoved boundary test; a further nonvanishing input for the specific mixed kernel in (6) is still required.

## 补证：The true norm-one kernel on the original sphere and its fixed nonzero norm-nineteen shell

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md)。以下保留全部证明正文。

# The norm-one logarithm in the original ordinary sphere and its fixed nonzero norm-nineteen coefficient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $W(a,b)=f((a+jb)_{\rm old}^{-1})$ be the actual weight-two definite table of [the unmarked norm-thirteen shell](../notes/2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). Use all twelve generators of each right ideal in $\mathcal O_K+j\mathcal O_K$. Set $W=0$ on norms not coprime to $30$. Its values on the two axes vanish, and it is invariant under independent unit rotations, interchange and simultaneous conjugation. For $ab\ne0$ put
$$
      h(a,b)=\frac{a\bar b}{\bar a b},\qquad r(a,b)=\frac{Na}{Nb}.
$$
The first argument has norm one and the second is positive rational. The two satisfy $(a/b)^2=rh$.

At a sufficiently large split prime $p$, on the full old ray of [the weight-two projection](../notes/2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md), define
$$
 H_N=\sum_{\substack{Na+Nb=N\\p\nmid NaNb}}W(a,b)q_p(h(a,b))^2,\qquad
 T_p^{\rm rad}=\sum_{\substack{Na+Nb=p\\ab\ne0}}\frac{W(a,b)}{(Nb)^2},
 \qquad q_p(t)=\frac{t^{p-1}-1}{p}\bmod p .
$$
All reductions use the fixed embedding at $\pi\mid p$. With the original $S_{p,2}=\sum_{u\bmod p^2,\ p\nmid u}q_p(u)^2 f(v_{2,u})$ one has
$$
             12 S_{p,2}=\frac14 H_{p^2}+\frac12 H_p+
                                      \frac12 T_p^{\rm rad}\pmod p.   \tag{1}
$$
In particular the generic part, where both quaternion columns have unit entries, is purely norm-one. There is an independent, fixed nonzero reading of exactly this norm-one logarithmic kernel on the original unmarked shell of norm nineteen. The last term of (1) has a fixed rational coefficient source and an integral divided Hecke reading.

## The two exceptional columns

Represent a good quaternion $a+jb$ at the split prime by the matrix with columns $(a,b)$ and $(-\bar b,\bar a)$. Every primitive unit-slope image lattice of index $p^2$ occurs with its twelve generators. If $p\nmid NaNb$, the first column generates its image line and $r=-1+p^2/Nb$ is $-1\bmod p^2$. The additivity of $q_p$ on units and the identity $(a/b)^2=rh$ give the first term in (1). This also accounts for the second column of such a matrix: both columns give the same slope modulo $p^2$ and one uses only one of them.

For the other primitive unit-slope images one column has both entries units and the other has both entries nonunits. Indeed the determinant vanishes modulo $p^2$, so both columns belong to the cyclic image line and at least one is a generator. A nonunit first column means $a,b$ are divisible in $\mathcal O_K$ by the marked prime $\pi$; a nonunit second column means they are divisible by $\bar\pi$. Divide on the right by that scalar in $K$. This gives a quaternion $a'+jb'$ of norm $p$, with both coordinates nonzero. Conversely every such quaternion gives both cases by right multiplication by $\pi,\bar\pi$. Since $0<Na',Nb'<p$, all four conjugate coordinates of the lower shell are units at the study place. The full old ray makes the old weight exactly $W(a',b')$ in both lifts. The distinguished slopes from the two lifts are $a'/b'$ and $-\bar b'/\bar a'$. Their two squared Fermat quotients sum to
$$
        \tfrac12\bigl(q_p(h(a',b'))^2+q_p(r(a',b'))^2\bigr).
$$
On this lower shell $r=-1+p/Nb'$ implies $q_p(r)=1/Nb'\bmod p$. This proves (1), including the coefficient of the radial correction. The ordinary parent correction has already been included in the identification of the original quadratic coefficient with $S_{p,2}$ in the cited sphere calculation.

## The complete norm-nineteen check

Fix $\lambda_7\in\mathcal O_K$ of norm seven. For every sufficiently large split $p$ the exact identity in $\mathbf Q_p$ is
$$
   \sum_{\substack{Na+Nb=19\\ab\ne0}}
      W(a,b)\bigl(\log_p h(a,b)\bigr)^2
       =-72W(\delta,4)\,\log_p(\lambda_7/\bar\lambda_7)^2\ne0.       \tag{2}
$$
Here and throughout the square on a logarithm means the square of its value. The two unordered nonaxial norm partitions are $(3,16)$, $(7,12)$. In the first, $\delta,4$ are the two representatives up to rotation and interchange, so there are 72 terms and $h$ is a root of unity. In the second, the norm-seven element is associated to $\lambda_7$ or its conjugate and the norm-twelve element is associated to $2\delta$. Thus the logarithm is $\pm\log_p(\lambda_7/\bar\lambda_7)$ for every term of this entire partition. The spherical Hecke relation says that the sum of the old weights in the second partition is $-72W(\delta,4)$ since $f(o)=0$. The [exact Actions calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48420090384/job/148718657375) on the original primitive eigenline gives the two integer orbit sums $72,937\bmod1009$. For the first representative the quaternion inverse is represented up to rational center by $-\delta-4j$. Thus the precise old compact indices are $[-\delta:-4]$ over $\mathcal O_K/9$ and the same pair over $\mathcal O_K/5$, on the simultaneous old uniformizer-invariant table; the dyadic sign factor is $+$ since $N\delta=3$ is odd. The proof in the cited norm-thirteen calculation identifies the modular eigenline with the reduction of this actual integral vector. In particular $W(\delta,4)\ne0$ in characteristic zero. The ratio of generators at the two distinct primes above seven has opposite nonzero valuations at those primes. At the indicated study primes it is a unit but not a root of unity, proving (2). On the shell thirteen $h$ is a root of unity for both partitions, so that shell's previously established logarithmic nonvanishing has a different source.

## A fixed weight-six comparison for the radial term

Write $\theta_A(Q)=\sum_{a\equiv A\bmod D}Q^{Na}$ at a common old modulus $D$ for the table $W$. These binary theta functions are holomorphic of weight one on a fixed congruence group, with the full residue indices retained. For even $k$ use the Rankin–Cohen bracket of the two weight-one factors, in the convention with norm polynomial
$$
 P_k(m,n)=\sum_{j=0}^k(-1)^j\binom{k}{j}^2m^j n^{k-j},
 \qquad
 \mathcal K_k=\sum_{A,B}W(A,B)[\theta_A,\theta_B]_k
             =\sum_{a,b}W(a,b)P_k(Na,Nb)Q^{Na+Nb}.
$$
The fixed common level works for every $k$, and $\mathcal K_k$ has weight $2+2k$; when $k>0$ it is cuspidal since every term after a cusp transformation has a positive derivative order on at least one holomorphic factor. The same cusp assertion follows from the quaternary harmonic theta polynomial $P_k(Na,Nb)$. Write $\partial=Q\,d/dQ$. Then
$$
       \mathcal K_{p-3}\equiv\partial^{\,p-5}\mathcal K_2\pmod p
                                                        \tag{3}
$$
coefficient by coefficient. Here $\mathcal K_2$ is one actual fixed rational cuspidal form of weight six, and
$$
                     [Q^{13}]\mathcal K_2=10368\,W(1,2\delta)\ne0 .
$$
Indeed $P_2(1,12)=97$, $P_2(4,9)=-47$, and the two old weights are opposite with multiplicity 72 each.

For (3) set $N=m+n$ and first regard $N$ as an invertible indeterminate. The elementary polynomial identity
$$
  N^{-k}P_k(m,n)=
  \sum_{j=0}^k(-1)^j\binom{k}{j}\binom{k+j}{j}(m/N)^j
$$
follows by binomial expansion or the standard shifted Legendre polynomial formula. With $k=p-3$, reduction in characteristic $p$ gives the degree-two polynomial $1-6m/N+6(m/N)^2$: the product of the two binomial coefficients is unchanged by $k\mapsto-1-k\bmod p$ at indices $j<p$, and at $k=2$ it vanishes for $j>2$. Clearing $N$ proves $P_{p-3}(m,n)\equiv N^{p-5}P_2(m,n)$ as a polynomial, valid also on the singular locus $N=0\bmod p$. This proves (3).

The first divided coefficient on that locus can also be calculated. At $m+n=pj$ Taylor expansion in $pj$ gives
$$
 P_k(m,n)\equiv
  \binom{2k}{k}n^k-
              pj\,\frac{k}{2}\binom{2k}{k}n^{k-1}\pmod{p^2}.
$$
The coefficient formula uses $\sum_i i\binom{k}{i}^2=(k/2)\binom{2k}{k}$. For $k=p-3$ the central binomial has valuation one and its quotient by $p$ reduces to $-1/30$. In fact $(2p-6)!/p\equiv-(p-6)!\equiv-1/120\bmod p$, while $(p-3)!^2\equiv1/4$. Consequently the ordinary coefficient operator $U_p(\sum c_nQ^n)=\sum c_{pn}Q^n$ satisfies
$$
 -30[Q^j]\,p^{-1}U_p\mathcal K_{p-3}
         \equiv\sum_{\substack{Na+Nb=pj\\p\nmid Nb}}
                                \frac{W(a,b)}{(Nb)^2}\pmod p.        \tag{4}
$$
All coefficients of $p^{-1}U_p\mathcal K_{p-3}$ are integral at the study prime by the same computation. At $j=1$ the right side is exactly $T_p^{\rm rad}$. It is also the $p$-th coefficient of the fixed rational series $\sum_{ab\ne0}W(a,b)(Nb)^{-2}Q^{Na+Nb}$, since no positive $Nb<p$ is divisible by $p$. For higher $j$ the restriction in (4) must be retained. In particular (3) alone does not evaluate the divided coefficient in (4).

Formula (2) provides an independent nonvanishing for the norm-one kernel that occurs in the first two summands of (1). The still necessary study-prime assertion concerns their specified sum with the radial term at the moving indices $p^2,p$. Neither a nonzero coefficient of $\mathcal K_2$ nor (2) on the fixed shell establishes nonvanishing of that sum for infinitely many study primes.

## 补证：The complete native ordinary measure from three true norm-one shells

完整补证原稿见 [来源笔记](../notes/2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md)。以下保留全部证明正文。

# Recovering the complete native ordinary measure from three norm-one shells

Let $f$ denote the rational definite weight-two vector of $E:y^2=x^3+225$, and $W(a,b)=f((a+jb)_{\rm old}^{-1})$ its original quaternionic table with all twelve generators per right ideal. Use the prime $\pi$ above a sufficiently large ordinary split prime $p$ on the full old normal ray of [the norm-one sphere calculation](../notes/2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md). Thus $p=\pi\bar\pi$ and multiplication by either generator is trivial on the whole finite old table, including after taking powers and conjugating. More explicitly $W(a\pi^t,b\pi^t)$ is the old value after left multiplication of the inverse argument by $\pi_{\rm old}^{-t}$; the full normal congruence used here fixes the finite table under **left** translation as well. The same holds for $\bar\pi$. Write $\alpha$ for the ordinary unit root, $\Theta_f$ for the bounded principal measure with its terminal and parent evaluations, and $\langle\cdot\rangle$ for projection of a $p$-adic unit onto its principal part. Use the first coordinate divided by the second for a slope.

For every $s\ge0$ set $\Gamma_s=(1+p\mathbf Z_p)/(1+p^{s+1}\mathbf Z_p)$. At the positive depth $j$, sum only over $Na+Nb=p^j$ with $p\nmid NaNb$, and put
$$
  h=\frac{a\bar b}{\bar a b},\qquad r=\frac{Na}{Nb},\qquad
  E_{j,s}=\sum W(a,b)[\langle h\rangle^{1/2}]\in\mathbf Q_p[\Gamma_s],
  \qquad H_j=\sum W(a,b)\bigl(\log_p h\bigr)^2 .
$$
The square root is the unique one in the principal units. These are genuine norm-one angular elements of $K^\times$ with the original finite old markings. If $\Theta_{f,s}$ is the full image of the native measure in the finite group ring, then for every $n\ge s+2$,
$$
 12\alpha^n(\alpha-1)\Theta_{f,s}
      = E_{n+1,s}+(1-p/\alpha)E_{n,s}-(p/\alpha)E_{n-1,s}.           \tag{1}
$$
This is exact in characteristic zero. The logarithmic quadratic coefficient has the sharper bound, valid at every $n\ge2$,
$$
 48\alpha^n(\alpha-1)\int\log_p(t)^2\,d\Theta_f(t)
     \equiv H_{n+1}+(1-p/\alpha)H_n-(p/\alpha)H_{n-1}
                                                   \pmod {p^{n+1}} . \tag{2}
$$
In particular its first digit after the mandatory division by $p^2$ uses just $(H_3+H_2)/p^2\bmod p$. The factor $48\alpha^n(\alpha-1)$ is a unit at all sufficiently large split primes. Indeed $E$ has a rational point of order three $(0,15)$, so $a_p\equiv p+1\equiv2\bmod3$ at good split primes. If $\alpha\equiv1\bmod p$ then $a_p\equiv1\bmod p$ and the Hasse bound gives $a_p=1$ for large $p$, inconsistent with this congruence. As usual, finitely many primes dividing the chosen rational table scale are excluded. In the binomial-coordinate normalization the native mass and linear coefficient vanish; the second coefficient equals this log-squared moment divided by $2\log_p(\gamma)^2$ for the chosen principal generator $\gamma$. In particular the original usual primary finiteness criterion has the same coefficient here.

## Removing all common right factors in the two columns

A primitive image lattice at depth $n$ on a unit slope has twelve quaternion generators of norm $p^n$. If the first column $(a,b)$ generates it, both entries are units. If the second column $(-\bar b,\bar a)$ generates it, the same is true for that column. A column not generating this cyclic line has both entries nonunits. They cannot both fail to generate. Choose the first column when both generate, and otherwise choose the generating one. This chooses an actual algebraic unit lift of every slope for every generator. Different generators of the same lattice may supply different lifts, all in the same residue slope modulo $p^n$.

Remove the highest common right factor $\pi^t$ or $\bar\pi^t$ of $a+jb$ when one column does not generate. In fact right multiplication by a scalar of $K$ multiplies $a,b$ by that same scalar, and its conjugate acts on the two conjugate entries. After division the column formerly generating still consists of units, and the other now contains a unit entry. The lower norm is $p^{n-t}$. If $n-t\ge1$, the two columns are proportional modulo $p$ to the same unit-slope line, so the other entry is also a unit. If $t=n$, the remaining quaternion has norm one, hence lies on a coordinate axis, which cannot give the required unit slope. Conversely from every quaternion of norm $p^j$ with both columns units, $1\le j<n$, right multiplication by $\pi^{n-j}$ or $\bar\pi^{n-j}$ gives the two possibilities in the original shell. The old weights of both lifts were fixed above.

Let $B_{j,s}^+$ be the sum on this both-unit lower shell using the group element $[\langle a/b\rangle]$, and $B_{j,s}^-$ the analogous sum for $[\langle-\bar b/\bar a\rangle]$. The principal slopes can be written $\langle h\rangle^{1/2}\langle r\rangle^{1/2}$ and $\langle h\rangle^{1/2}\langle r\rangle^{-1/2}$. The total $D_{n,s}$ of the chosen generator lifts at depth $n$ is therefore
$$
 D_{n,s}=B_{n,s}^++\sum_{j<n,\;j\ge1}(B_{j,s}^++B_{j,s}^-),
 \qquad D_{n+1,s}-D_{n,s}=B_{n+1,s}^++B_{n,s}^- .
$$
On the both-unit shell at $j$ one has $r=-1+p^j/Nb$, so $\langle r\rangle=1$ in $\Gamma_s$ as soon as $j\ge s+1$. Both $B_{j,s}^\pm$ then equal $E_{j,s}$.

When $n\ge s+2$, the test for every class of $\Gamma_s$ is constant on the parent as well as the terminal ball. Summing the defining edge distribution gives the exact equality $12\alpha^n\Theta_{f,s}=D_{n,s}-(p/\alpha)D_{n-1,s}$. Indeed each parent in the unit annulus has $p$ children, and all twelve generator evaluations equal the function value at the corresponding vertex. Subtract this equality at $n$ from that at $n+1$ and use the difference of the $D$'s. The smallest remaining both-unit depth is $n-1\ge s+1$. This proves (1). The use of a square root in the angular coordinate has kept each finite character in its true ordering.

## Precision of the divided second moment at the boundary depth

For exact squared logarithms write $D_n$ for the sum over the same chosen lifts with weights $W$. Put $R_j=\sum W(\log_p r)^2$ on the both-unit shell at $j$. It belongs to $p^{2j}\mathbf Z_p$. On the generic part at fixed depth simultaneous conjugation fixes $W,r$ and inverts $h$, so the cross term $\sum W\log_p r\log_p h$ is zero. On the two lifted parts it already cancels between the two columns. Thus
$$
       D_n=\tfrac14(H_n+R_n)+\tfrac12\sum_{j<n,\;j\ge1}(H_j+R_j),
       \qquad 4(D_{n+1}-D_n)=H_{n+1}+H_n+R_{n+1}+R_n.              \tag{3}
$$

Two $p$-adic unit lifts agreeing modulo $p^n$ have squared logarithms congruent modulo $p^{n+1}$, since a unit logarithm belongs to $p\mathbf Z_p$. Bounded integral measure allows the replacement of the moment by the depth-$n$ terminal and parent sum at this precision. For the parent term one needs the same precision for the *sum* over its children. Represent the parent by a unit $t$ and take child lifts $t+k p^{n-1}$ for $0\le k<p$. The linear coefficient in the Taylor expansion of $\log_p(t+x)^2$ at $x=0$ is $2\log_p(t)/t\in p\mathbf Z_p$ and the quadratic coefficient is $(1-\log_p(t))/t^2\in\mathbf Z_p$. The extra factor $p\mid\sum k$ in the linear term and $p\mid\sum k^2$ in the quadratic term suffice: even at $n=2$ the second error has valuation $2n-2+1=n+1$. Terms of degree at least three contribute nothing modulo $p^{n+1}$ for $p>5$: modulo that precision one may expand $\log(1+x/t)$ just through degree two, since $v_p((x/t)^i/i)\ge3(n-1)$ for $i\ge3$ and $p>5$. The same conclusion holds for arbitrary chosen child lifts by the initial lift bound. It follows that
$$
   12\alpha^n\int\log_p(t)^2\,d\Theta_f(t)
         \equiv D_n-(p/\alpha)D_{n-1}\pmod {p^{n+1}}.
$$
Subtract this at $n$ from its version at $n+1$ and insert (3). All remaining radial terms vanish at the common precision, including $(p/\alpha)R_{n-1}$, whose valuation is at least $2n-1\ge n+1$. This gives (2).

The same native norm-one kernel has the independent fixed reading $-72W(\delta,4)\log_p(\lambda_7/\bar\lambda_7)^2$ on the unmarked shell of norm nineteen, with nonzero rational coefficient as proved in the cited calculation. Equations (1) and (2) remove the radial correction at all depths. Nonvanishing on the fixed shell still has to be connected to the moving difference in (2) in order to prove the assertion at infinitely many study primes.

## 补证：The genuine weight-two spherical trace and its exact wild-conductor denominator

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-spherical-trace-of-the-weight-two-norm-one-theta-product-and-its-conductor-dependent-denominator.md)。以下保留全部证明正文。

# The spherical trace of the genuine weight-two norm-one theta product and its conductor-dependent denominator

Use the original weight-two $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ definite table $W$ of [the three norm-one shells](../notes/2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md). Write $g=\sum a_N Q^N$ for the normalized newform of $E$. Take a sufficiently large split ordinary study prime $p$ on the fixed full old ray, shrinking that ray if necessary so that the rational $p$ is one on the fixed tame congruence group and all its old diamond characters. Put $\beta=p/\alpha$ for the nonunit root of $X^2-a_pX+p$. Let $\chi$ be nontrivial and purely wild of exact conductor $p^a$, so $a\ge2$. It is extended trivially across the tame units. Its square root $\xi$ is taken in its odd-order character group. In the true split marking form the series
$$
 F_\chi(Q)=\sum_{\substack{x,y\in\mathcal O_K\\p\nmid NxNy}}
  W(x,y)\,\xi(x/\bar x)\xi(y/\bar y)^{-1} Q^{Nx+Ny},
 \qquad
 P_a(\chi)=\sum_{u\in(\mathbf Z/p^a)^\times}\chi(u)f(v_{a,u}).
$$
This is a genuine weight-two cusp form. The old residue table expresses it as a sum of products of two binary weight-one theta series of finite ray characters: separate the old congruence classes, remove their fixed ideal content at old primes or partition into finitely many ideal-divisibility terms there, and take the finite Fourier decomposition on the resulting residue-unit groups. More explicitly, for a fixed class $x\bmod D$ use the ideal $(x,D)$, which is fixed by that class. Divide by its generator, thereby obtaining a primitive residue modulo $D/(x,D)$, with the corresponding fixed norm scaling and fixed character at $p$. The two prime ideals over $p$ are excluded from the norms of the residual ideals. Unit rotations in the fixed finite residue tables can be handled by summing the associates, giving precisely the finite ray characters of infinity type zero. At the split primes above $p$ the two local characters of each binary theta series are opposite primitive characters of odd order. They differ, so each inducing Hecke character differs from its conjugate, and its weight-one theta series is cuspidal. The level outside $p$ is fixed. At $p$ the level divides $p^{2a}$, its central unit character is trivial, and the Fricke operation at this full depth acts as $+1$ on the whole product.

Write $P_K$ for probability projection onto $\mathrm{GL}_2(\mathbf Z_p)$ on the modular-form side. With the tame normalization of $g$ one has
$$
 P_K F_\chi=\lambda_\chi\,g,\qquad
 \lambda_\chi=\frac{12P_a(\chi)}{(p+1)p^{2a}}\,
        \frac{\beta\alpha^a(\alpha-1)^2-\alpha\beta^a(\beta-1)^2}
             {\alpha-\beta}.                                        \tag{1}
$$
In particular, if $P_a(\chi)\ne0$, then
$$
            v_p(\lambda_\chi)=v_p(P_a(\chi))-(2a-1).                 \tag{2}
$$
The unnormalized coset trace restores exactly the factor $(p+1)p^{2a-1}$. Thus the coefficient of $g$ in that integral trace is a $p$-unit times the primitive toric sum $P_a(\chi)=\alpha^a\Theta_f(\chi)$. This does not identify the untraced coefficient at any prime-to-$p$ index with the traced one.

## Full mixed coefficients and the two good Frobenius roots

For $p\nmid M$ prime to $30$, consider the coefficient $c_{M,j}=[Q^{Mp^j}]F_\chi$. The comparison of the true two quaternion columns used in the three-shell calculation gives, for $j\ge a+1$,
$$
 c_{M,j+1}+(1-\beta)c_{M,j}-\beta c_{M,j-1}
      =12a_M\alpha^{j-a}(\alpha-1)P_a(\chi).                        \tag{3}
$$
Here the auxiliary norm $M$ is arbitrary; it need not be smaller than $p$. To verify this extension, fix only the primitive $p$-vertex of depth $j$ and sum the right ideals over the other local lattices of total index $M$. At each prime dividing $M$ use all lattices of the prescribed index, including the noncyclic ones. The spherical Hecke operators give $a_M f$ at that very vertex, and each ideal supplies its twelve generators. If a nonunit column in a mixed norm is removed to leave positive $p$-depth, the remaining generator once again has both columns units. If division removes the entire $p$-part, the remaining generator of norm $M$ can have an axis or a nonaxis column. Its contribution from the two lifts by $\pi^j,\bar\pi^j$ depends on that generator and on the selected unit columns, independently of $j\ge1$; the old table is fixed on the full ray. This whole depth-zero term cancels in the difference of consecutive shells, even when $M$ is large. On every remaining both-unit shell of depth at least $a$, the rational norm ratio $Nx/Ny=-1+Mp^j/Ny$ has trivial principal character modulo $p^a$. Terminal and parent can be counted at the character's exact finite level. The parent in $\Theta_f(\chi)$ at conductor $p^a$ has zero sum on each fiber, giving $\alpha^a\Theta_f(\chi)=P_a(\chi)$. These facts prove (3). If $(M,30)>1$ both sides vanish: $W$ is zero there and the curve has additive reduction at each of $2,3,5$.

The $c_{M,j}$ are totally real under the fixed embedding of the character values, by conjugating both coordinates or interchanging them in the old sum. The exact sum $P_a(\chi)$ is real as well, by the original $j$-symmetry of the terminal vertices taking $u$ to $-1/u$ with sign $+$, as in [the rotary comparison](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md). Thus complex conjugation of (3) also gives its version with $\alpha,\beta$ exchanged. No interpolation across a nonordinary root is being assumed. Solving these two elementary recurrences gives, for $m\ge a$,
$$
 c_{M,m}=a_M(A\alpha^m+B\beta^m)+C_M(-1)^m,\qquad
 A=\frac{12P_a(\chi)\alpha^{1-a}(\alpha-1)}
           {(\alpha+1)(\alpha-\beta)},\quad
 B=\frac{12P_a(\chi)\beta^{1-a}(\beta-1)}
           {(\beta+1)(\beta-\alpha)} .                               \tag{4}
$$
For example substitution of the $\alpha^m$ term in (3) gives $(\alpha+1)(\alpha-\beta)\alpha^{j-1}$. The conjugate equation fixes the second coefficient. The remaining sequence satisfies both homogeneous recurrences and hence changes sign at every step. The roots are distinct for split $p$, of complex modulus $\sqrt p$, and neither equals $-1$.

## The actual local Fricke normalization

In the four-dimensional split norm space with quadratic form $Nx+Ny$, use self-dual local additive Haar for the unramified additive character. The associated Fourier pairing exchanges $x,\bar x$ and exchanges $y,\bar y$. On the four coordinate units the Schwartz factor has characters $\xi,\xi^{-1},\xi^{-1},\xi$ in that order. The one-dimensional transform for a primitive character $\eta$ on units is supported at the elements $p^{-a}u$, $u$ a unit, with value $p^{-a}\tau(\eta)\eta(u)^{-1}$ in one common Fourier convention. All signs of $-1$ are trivial here. The two Gauss sums of inverse characters multiply to $p^a$. Consequently the four-dimensional Fourier transform restricted to $p^{-a}$ times the original unit support is exactly $p^{-2a}$ times the original Schwartz factor at the unit argument. The two exchanges in the pairing restore the original order of the four characters. The Fourier index of the split quadratic space is one.

Compose Fourier transformation with the determinant-one Weil dilation $\operatorname{diag}(p^{-a},p^a)$, whose Schwartz multiplier has absolute-value factor $p^{2a}$ in dimension four. The resulting operation is the local Fricke matrix of level $p^{2a}$ up to the center and the sign already accounted for. Thus $F_\chi|W_{p^{2a}}=F_\chi$ in the original fixed old frame. At other places this is the local operator supported at $p$; transferring a rational central $p$-power in a classical slash description acts trivially on the specified tame ray. The upper unipotents of the maximal integral order act trivially on the integral Schwartz support, the integral diagonal unit action is trivial by the four opposite characters, and the lower unipotents with parameter in $p^{2a}\mathbf Z_p$ act trivially by the stated Fourier support. These also verify the $K_0(p^{2a})$ level in this normalization, with trivial $p$-central character.

Put $L=2a$. For the weight-two normalized slash operation, applying Fricke first and then $U_p^L$ sums the slash operators for the matrices
$$
 \begin{pmatrix}0&-1\\p^L&0\end{pmatrix}
 \begin{pmatrix}1&u\\0&p^L\end{pmatrix}
       =p^L\begin{pmatrix}0&-1\\1&u\end{pmatrix},
        \qquad u\bmod p^L .
$$
The central scalar acts trivially, each matrix on the right is integral of determinant one, and there are exactly $p^L$ terms. Probability averaging on the right over the maximal compact therefore gives
$$
             P_K\bigl((F_\chi|W_{p^L})|U_p^L\bigr)=p^L P_KF_\chi.   \tag{5}
$$
This is the explicit order of operations in (5); using the other order would not give the compact matrices displayed above.

## Computing the full projection

Let $Vg=g(Q^p)$, $g_\alpha=g-\beta Vg$ and $g_\beta=g-\alpha Vg$. Their coefficients at $Mp^j$ for $p\nmid M$ are $a_M\alpha^j$ and $a_M\beta^j$, respectively. Since $L\ge a$, (4) on all indices proves
$$
 U_p^L F_\chi=A\alpha^L g_\alpha+B\beta^L g_\beta+G,\qquad U_pG=-G.
$$
The form $G$ is cuspidal. It has zero maximal-compact projection. Indeed in a representation admitting a spherical vector the spectrum of $U_p$ on a $K_0(p^L)$-fixed old space consists of its two Frobenius roots and possibly zero, by the usual two-dimensional stabilization and the shifts $V^j$. At weight two both good cuspidal roots have complex modulus $\sqrt p$, and cannot be $-1$. Decomposing the ambient finite-dimensional cusp space into its irreducible automorphic constituents proves $P_KG=0$, without requiring a global newspace at the varying prime to be empty.

For the original spherical vector the unit-normalized translate is $pVg$. Its probability compact projection is $s_p g$ with $s_p=(\alpha+\beta)/(p+1)$, by the spherical adjacency relation. Thus $P_K g_\alpha=(1-s_p/\alpha)g$ and $P_K g_\beta=(1-s_p/\beta)g$. Inserting these scalars in (5) gives
$$
 p^L\lambda_\chi=A\alpha^L(1-s_p/\alpha)+B\beta^L(1-s_p/\beta).
$$
Use $1-s_p/\alpha=\beta(\alpha-1)(\alpha+1)/((p+1)\alpha)$ and the conjugate equality to obtain (1). In the marked ordinary valuation the two numerator terms in (1) have valuations one and $a$ when $P_a$ is factored out: $\alpha-1$ is a unit by the rational three-torsion argument from the three-shell comparison, and $\beta-1,\alpha-\beta$ are units. Since $a\ge2$ this proves (2).

For instance the original untraced nineteenth coefficient is exactly
$$
 [Q^{19}]F_\chi=72W(\delta,4)
       \left(1-\tfrac12\bigl(\chi(\gamma_7)+\chi(\gamma_7)^{-1}\bigr)\right),
   \qquad \gamma_7=\langle\lambda_7/\bar\lambda_7\rangle^{1/2}.
$$
The equality uses the two complete norm partitions, simultaneous conjugation, and interchange. At the same index the probability-projected coefficient is $a_{19}\lambda_\chi=-7\lambda_\chi$. The genuine unnormalized trace multiplies it by $(p+1)p^{2a-1}$. Thus there is no uniform integral probability projection across the wild tower. The fixed untraced coefficient supplies an exact second-order norm-one reading. To infer the order of $\Theta_f$ from it one still needs control of the nonspherical contribution before averaging, or an independent evaluation of the traced coefficient; the growing power of $p$ in (2) cannot be discarded.

## 补证：The exact two-column trace and bounded ordinary projection of the original measure

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-two-quaternion-columns-and-the-integral-spherical-trace-of-the-native-ordinary-measure.md)。以下保留全部证明正文。

# The two quaternion columns give an exact integral trace and an ordinary projection at every wild conductor

Let $g=\sum a_N Q^N$ be the normalized weight-two newform of $E:y^2=x^3+225$, and $f$ its original marked definite quaternionic vector. Use $K=\mathbf Q(\sqrt{-3})$, the split study place of a sufficiently large ordinary $p=\pi\bar\pi$, and the full old normal ray of [the three norm-one shells](../notes/2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md). The primitive table $W(x,y)$ is extended by zero at norms divisible by $2,3,5$. It includes all twelve generators per right ideal. Simultaneous conjugation and interchange preserve it. Multiplication on the right by either $\pi$ or $\bar\pi$ and their inverses preserves every old evaluation on this ray. We use rational $p$ trivial on the fixed old diamonds. Put $\alpha+\beta=a_p$, $\alpha\beta=p$, with $\alpha$ the ordinary unit. Fix an integral scale of $W$ away from finitely many primes.

Write $\Gamma=1+p\mathbf Z_p$, $\langle t\rangle$ for the principal part of a $p$-adic unit, and $\Lambda=\mathbf Z_p[[\Gamma]]$. The following series uses the two entries of just the first quaternion column:
$$
 \mathcal F(Q)=\sum_{\substack{x,y\in\mathcal O_K\\
                       x,y\in\mathbf Z_p^\times\ {\rm at}\ \pi}}
       W(x,y)[\langle x/y\rangle]Q^{Nx+Ny}.
$$
The conjugate coordinates at $\pi$ range over the full integer ring. In particular they may be nonunits. Write $U(\sum d_nQ^n)=\sum d_{pn}Q^n$, $Vg=g(Q^p)$, $g_\alpha=g-\beta Vg$. Write $\Theta_f$ for the original bounded ordinary measure with its terminal and parent and its trivial tame character. In the topology of coefficientwise weak convergence of bounded measures one has
$$
 \lim_{k\to\infty}(1+U)U^{k!}\mathcal F
       = \frac{12\alpha^2}{\alpha-\beta}\,\Theta_f\,g_\alpha.        \tag{1}
$$
The scalar is independent of the wild conductor and is a $p$-unit. There is also an exact finite-level integral modular trace. Let $\chi$ have exact conductor $p^a$, $a\ge2$, and be purely wild. Set $F_\chi=\chi(\mathcal F)$ and
$$
 P_a(\chi)=\sum_{t\in(\mathbf Z/p^a)^\times}\chi(t)f(v_{a,t})
           =\alpha^a\Theta_f(\chi).
$$
With the original tame section on both sides, the unnormalized sum over the compact cosets of level $K_0(p^a)$ satisfies
$$
 \operatorname{Tr}_{K_0(p^a)}^{\mathrm{GL}_2(\mathbf Z_p)}
                   F_\chi=12P_a(\chi)\,g.                            \tag{2}
$$
In particular the probability-projected coefficient of $g$ is
$12P_a(\chi)/((p+1)p^{a-1})$. If this coefficient is nonzero the probability normalization loses exactly $a-1$ digits relative to $P_a$. Both the level and the trace differ from those of [the four-unit norm-one theta product](../notes/2026-12-09-the-spherical-trace-of-the-weight-two-norm-one-theta-product-and-its-conductor-dependent-denominator.md).

## The exact identity of finitely supported measures

For $p\nmid M$ and $n\ge0$ let $C_{M,n}=[Q^{Mp^n}]\mathcal F$. For $n\ge1$ define $D_{M,n}$ using all the primitive $p$-image lattices of norm $Mp^n$ on a unit slope. At primes dividing $M$ allow every index lattice, including central multiples. At each of the twelve generators of such a lattice choose the algebraic lift $x/y$ of the slope when $x,y$ are units, and otherwise use $-\bar y/\bar x$. Keep the full old weight $W$ in the sum of the resulting atoms. Then in $\Lambda$, before reducing either atom to a finite character, one has
$$
                       D_{M,n}=C_{M,n}+C_{M,n-1}.                    \tag{3}
$$
Indeed the determinant is $Nx+Ny$ and the two columns are $(x,y)$ and $(-\bar y,\bar x)$. A matrix of positive $p$-depth giving a cyclic image on a unit slope has a primitive column with both entries units. Both entries of its other column are units or both vanish modulo $p$. Conversely the first-column unit condition at this positive depth already guarantees the required primitive image. This accounts exactly for $C_{M,n}$ with the choice of first lift. In the remaining generators, both first entries are divisible by the global $\pi$ and both second entries are units. Divide on the right by $\pi$ **once**. The quaternion obtained has norm $Mp^{n-1}$ and second entries units, with arbitrary first entries. This is a bijection including when $n=1$ and the reduced norm is $M$. The quotient preserves the second slope and its old weight. Interchanging and conjugating the two coordinates turns that second slope into the first, up to a sign killed by the true principal-part map. Its whole sum is therefore $C_{M,n-1}$. No choice of representative of a cyclic line changes (3), as all generators are included with their specified lifts.

At a finite character of conductor $p^a$ and $n\ge a$, each selected lift is read modulo $p^n$ and hence only the unit image line enters. The independent spherical operators away from $p$ act by $a_M$. Each image lattice contributes its twelve generators. Consequently
$$
 D_{M,n}(\chi)=12a_M P_a(\chi)\,
           \frac{\alpha^{n+1-a}-\beta^{n+1-a}}{\alpha-\beta}
                                     \qquad (n\ge a).                \tag{4}
$$
For the first step from $a$ to $a+1$, the excluded return edge has zero character sum on each parent by primitivity. At subsequent depths the excluded return, summed with multiplicity, gives $p$ times the previous depth. Starting with $P_a$ this is precisely the recurrence for $a_{p^j}$. The same primitive cancellation gives the displayed equality between $P_a$ and the stabilized measure. At indices divisible by a tame bad prime all coefficients here are zero; $g$ has additive reduction at $2,3,5$.

By (3), $D_{M,n+1}(\chi)$ is the coefficient of $Q^{Mp^n}$ in $(U+1)F_\chi$. For every fixed $M$ and extra $p$-power $p^i$, apply (4) at $n+1=k!+i+1$. The $\beta$-power tends to zero and $\alpha^{k!}\to1$. The limit is $12a_M\alpha^i\alpha^2\Theta_f(\chi)/(\alpha-\beta)$, as required in (1) since $[Q^{Mp^i}]g_\alpha=a_M\alpha^i$. This holds at every nontrivial finite wild character. All original coefficients are bounded integral measures with one common denominator, preserved by $U+1$ and every power of $U$. Their sequences at a fixed $Q$-index have cluster points in the compact inverse limit of finite integral group rings. If a bounded integral measure vanishes at all nontrivial finite characters, each of its finite projections is constant on the entire finite group, by Fourier inversion. The constant at a coarser level is the number of descendants times the constant at a finer level, so boundedness forces it to be zero. Thus every cluster point equals the coefficient in (1). Compactness and metrizability of the bounded lattice give convergence and the identity including mass. This does not require an operator on a varying-level space obtained by interchanging two analytic limits.

## Fricke on precisely one primitive column

For nontrivial $\chi$, the coefficients define a cuspidal weight-two theta product. Separating the fixed old table into congruence pairs gives products of binary theta series with characters $\chi$ and $\chi^{-1}$ on the chosen split prime, both unramified on the other split prime. As in the four-unit calculation, one may divide off the fixed ideal content of each residue class and decompose its primitive residue into finite ray characters, summing over associates. No local character at the conjugate split prime is imposed. Each resulting inducing character is distinguished from its conjugate by the ramification at the two split primes, so its binary weight-one form is cuspidal. The tame levels of the products are fixed. Let $F^\leftarrow_\chi$ be the series obtained from the second column alone. Interchange and simultaneous conjugation of the actual old table give $F^\leftarrow_\chi=F_\chi$.

Here is the local verification of level and Fricke, also covering odd $a$. In the split quadratic space of $Nx+Ny$ with self-dual Haar measure the Fourier pairing exchanges $x,\bar x$ and $y,\bar y$. The transforms of the unit characters $\chi,\chi^{-1}$ are supported at units times $p^{-a}$ and have factors $p^{-a}\tau(\chi),p^{-a}\tau(\chi^{-1})$. Their product is $p^{-a}$ since the inverse Gauss sums multiply to $p^a$ and $\chi(-1)=1$. The transforms of the two full integer lattices are their own indicators. Thus the transformed factor has $x,y\in\mathbf Z_p$, $v_p(\bar x)=v_p(\bar y)=-a$ and character $\chi(\bar y/\bar x)$, with net factor $p^{-a}$. The split Weil index is one. This support has norm in $p^{-a}\mathbf Z_p$. The lower unipotents with entry divisible by $p^a$ act trivially, and the original support gives invariance under integral upper unipotents. Integral diagonal units act trivially on the ratio, including the unit-determinant similitude extension: on the quadratic space use right multiplication by the split torus element with two coordinates $(u,1)$ for determinant $u\in\mathbf Z_p^\times$. This rescales both entries of a column together and preserves both support and character. The vector has $K_0(p^a)$ level and trivial local central character.

Choose $L=2b$ the smallest even integer $\ge a$, so $e=L-a$ is zero or one. Apply the local Fricke $W_{p^L}$ by the determinant-one Weyl matrix and dilation $\operatorname{diag}(p^{-b},p^b)$, modulo the trivial central scalar. In dimension four the dilation contributes $p^{2b}$. The two first coordinates now belong to $p^b\mathbf Z_p$ and the conjugate coordinates have valuation $b-a$. The net factor is $p^e$. Remove the common right scalar $(\pi/\bar\pi)^{a-b}$ from the two global coordinates. It has norm one, preserves the archimedean Gaussian and all remaining finite factors, and leaves the ratio invariant. This gives first entries in $p^e\mathbf Z_p$, second entries units. If $e=1$ remove $\pi$ from both global coordinates. This preserves the second slope and the old marks and divides the norm by $p$. Therefore in the full fixed tame frame
$$
               F_\chi|W_{p^L}=p^e V^e F^\leftarrow_\chi
                              =p^e V^e F_\chi.                      \tag{5}
$$
The power of the norm-one scalar works for both parities: $b-(a-b)=e$ and $(b-a)+(a-b)=0$. This derivation only uses an even determinant exponent for the normalized local special-linear Weil operator.

Let $P_K$ denote the probability projection onto the full maximal compact at $p$. The weight-two normalized slash operation applies Fricke first and then $U^L$. The $p^L$ terms have products
$$
 \begin{pmatrix}0&-1\\p^L&0\end{pmatrix}
 \begin{pmatrix}1&u\\0&p^L\end{pmatrix}
    =p^L\begin{pmatrix}0&-1\\1&u\end{pmatrix},
       \qquad u\bmod p^L .
$$
Every right matrix is compact. Combining (5) with $UV=1$ gives
$$
                 p^a P_KF_\chi=P_K U^a F_\chi.                      \tag{6}
$$

## Computing the whole finite trace

Set $g_\beta=g-\alpha Vg$. For $n\ge a$, (3) and (4), applied at $n+1$, give
$$
 [Q^{Mp^n}]F_\chi
  =a_M(A\alpha^n+B\beta^n)+C_M(-1)^n,\quad
 A=\frac{12P_a(\chi)\alpha^{2-a}}{(\alpha+1)(\alpha-\beta)},\quad
 B=\frac{12P_a(\chi)\beta^{2-a}}{(\beta+1)(\beta-\alpha)} .
$$
Indeed addition of consecutive coefficients gives (4) and leaves only the indicated alternating homogeneous solution. Thus $U^aF_\chi=A\alpha^a g_\alpha+B\beta^a g_\beta+G$ where $UG=-G$. Any cuspidal spherical constituent at weight two has $U$ eigenvalues equal to its two good Frobenius roots of complex absolute value $\sqrt p$, or zero on further old shifts. Hence $P_KG=0$. Meanwhile $P_K(pVg)=s g$, $s=(\alpha+\beta)/(p+1)$, by the spherical adjacency relation. The right side of (6) is thus
$$
 \left(A\alpha^a(1-s/\alpha)+B\beta^a(1-s/\beta)\right)g
        =\frac{12pP_a(\chi)}{p+1}\,g.
$$
For the last equality use $1-s/\alpha=\beta(\alpha-1)(\alpha+1)/((p+1)\alpha)$ and its conjugate. Multiplication of $P_KF_\chi$ by the true compact index $(p+1)p^{a-1}$ proves (2).

For example at norm thirteen the vector before projection is the true first-column series and its exact squared logarithmic moment is $54W(1,2\delta)\log_p(3)\log_p(16/3)$, nonzero by [the original sphere certificate](../notes/2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). This example uses $p$ outside the finitely many primes of the fixed coordinates. Formula (1) gives a bounded projection and (2) fixes the entire conductor dependence. The second moment of the original measure also requires the projected component of this nonzero coefficient. The two identities do not show its nonvanishing for infinitely many study primes.
