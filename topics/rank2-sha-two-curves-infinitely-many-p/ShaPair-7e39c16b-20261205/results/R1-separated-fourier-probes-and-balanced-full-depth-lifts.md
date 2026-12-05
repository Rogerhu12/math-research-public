# R1. Two separated Fourier probes and simultaneous balanced lifts at every fixed original depth

**Proved intermediate result; not the required infinitude.** For any fixed integer $H\ge3$, take the actual calibrated R30 connected traces on the two original rows, with their same individual coefficient congruences modulo $\pi^H$. There are simultaneous choices of the Gaussian lifts, common to both rows, such that their **complete quadratic coefficient** after fixed denominator clearing satisfies
$$
   |T_{H,d}|\ll_H p^{(H+1)/2}(1+\log p)^3,\qquad d=137,219.                 \tag{A}
$$
The original R28 fourth-divisibility test likewise has an alternative simultaneous lift of size $O(p^{5/2}(1+\log p)^3)$. These replace the absolute-sum bounds $O_H(p^H)$ ($H\ge4$) and $O(p^4)$, respectively, for this choice of lifts, not for the previous *nearest-representative* traces. Every individual outer coefficient still represents its prescribed residue. The construction is a finite real-linear balancing calculation on the actual inner traces, with at most four real rounding errors at each stage.

A new input is a uniform two-row separation on the actual full inner arrays: after one common reindexing, two fixed additive Fourier frequencies give a matrix tending to a nonsingular diagonal matrix, even for the first derivative at its conditional Euler boundary. This is a complex-place assertion. It is not a replacement for the specified $\pi$-adic nonvanishing.

## 1. Actual inner arrays and their phases

Use [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), commit 1c4c43efba5ba369a493347f953430250ea39acb, [93e06dda R28](../../Astra-ShaPair-93e06dda-20261205/results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), 7fc40e2c32c3b7c262827522e3985ff0ec7d6403, [R29](../../Astra-ShaPair-93e06dda-20261205/results/R29-full-multiplicative-operators-of-the-two-fixed-connected-kernels.md), 378ac950615ca368eff6e60ce12a3f7515a191d3, and [R30](../../Astra-ShaPair-93e06dda-20261205/results/R30-every-fixed-depth-of-the-original-ordinary-quadratic-coefficient.md). These are the original $E_d$ usual-primary tests, not another tame branch.

Put $O=\mathbf Z[i]$, $I=\mathbf Q(i)$, $E:y^2=x^3-x$, $\lambda=(1+i)^3$, and let $\beta$ be the primitive real period of $dx/(2y)$. For a sufficiently large split prime $p=\pi\alpha$, $\alpha=\bar\pi$, keep the genuine connected kernel $E[\pi]$, the primitive point $T$, and all the signed Robert terms $f_d=D\log R_d$ of R6. The same complex embedding is used for both rows. Write $G=(O/\pi)^\times$, $m=p-1$, and in this embedding $T=\beta u/\pi\bmod\beta O$ with $u\in G$. For the finitely many fixed indices $1\le j\le J=H-2$, use R30's fixed functions
$$
 u_j(Z)=\prod_{k=0}^{j-1} 2^{-k}w([2^k]Z),\qquad w=-x/y .
$$
Their only possible poles are simple, at points of exact order $2^j$: earlier dyadic poles cancel against a zero of the next factor. The leading term $w^j$ at $O$ proves nonconstancy. Thus at least one pole exists, since a nonconstant function on a projective elliptic curve cannot be everywhere regular. Also $u_j([i]Z)=i^j u_j(Z)$.

Define the full arrays, with the R30 normalization,
$$
 A_{j,d}(a)=p^{-1}\sum_{t\in G}u_j([at]T)D^jf_d([t]T),\qquad a\in G.
$$
Their zero-point term vanishes. They satisfy $A_{j,d}(ia)=i^j A_{j,d}(a)$ exactly. The fixed denominator clearing and Galois descent of R30 apply to **each** column: for one fixed positive integer $c_H$, $c_H\alpha A_{j,d}(a)/\sqrt d\in O$. Indeed the entire sum is over the stable $\pi$-kernel, $[a]$ is a rational integer endomorphism, and the original $D^jf_d$ has the same old quadratic coefficient character. The only moving denominator away from the selected connected place is at most one $\alpha$ from the average; all fixed tame poles and the zero-point evaluations are handled as in R30. This argument is independent of $a$, since $[a]$ on nonzero points of the kernel permutes points of exact order $p$.

Set
$$
 b_d=d\bar\lambda u\bmod\pi,\qquad
 c_{j,d,\pi}=-4(-1)^j j!(d\bar\lambda/\beta)^{j+1}
                  \pi^{j+1}p^{-1}(p/d).
$$
The CRT computation of [R29 (2),(3)](../../Astra-ShaPair-93e06dda-20261205/results/R29-full-multiplicative-operators-of-the-two-fixed-connected-kernels.md) gives
$$
 \frac{A_{j,d}(a)}{c_{j,d,\pi}}
 = \sum_{n\ {\rm primary},\ (n,2d\pi)=1}
       (Nn/d)n^{-(j+1)}u_j([a b_d^{-1}n]T).                              \tag{1}
$$
For $j\ge2$ the series is absolutely convergent; R29 writes $j=2$, and the exact CRT and two-orbit combination of R6 (6),(7) are identical for arbitrary fixed $j\ge2$. In detail, the two terms are equal after $P_b\mapsto T_0-P_b,\ t\mapsto-t$, since the test $u_j([at]T)$ has parity $(-1)^j$; the numerator $\pi(1+\bar\lambda b)+d\bar\lambda ut$ selects the residue $n=b_dt$ and the old Jacobi factor $(Nn/d)(p/d)$. Differentiating the simple pole term $j$ times gives the displayed $j!$ and exponent $j+1$. For $j=1$, (1) is its radial conditional sum, by R29's multiplier formula and radial lattice convergence at 1. We give below the required uniform tail estimate for its *particular additive Fourier coefficients*, not an absolute convergence assertion for (1). In every case $|c_{j,d,\pi}|\asymp_{j,d}p^{(j-1)/2}$.

Reindex both rows by the same $a=(137\cdot219\,\bar\lambda u)t\bmod\pi$. Let $d'$ be the other one of $137,219$, and $z=ut/\pi\bmod O$. Put $U_j(z)=u_j(\beta z)$ on the torus $\mathbb C/O$. Then (1) becomes the normalized array $S_{j,d,p}(z)$ on the nonzero grid $G_\pi=\pi^{-1}O/O$:
$$
 S_{j,d,p}(z)=\sum_{n\ {\rm primary},\ (n,2d\pi)=1}
          (Nn/d)n^{-(j+1)}U_j(d'nz).                                    \tag{2}
$$
At $z=0$ put zero, compatible with the inner array. This reindexing changes neither the column norms nor the common two-row nature.

## 2. Fixed-frequency convergence, including the first derivative

Use additive characters $e_h(z)=\exp(2\pi i\,\mathrm{Re}(\bar h z))$, $h\in O$. Haar mass is one on the torus; on the grid use $1/p$ times counting measure including zero. Write hats for Fourier coefficients against $\overline{e_h}$. For every fixed $h\ne0$ and $j\ge1$ we claim
$$
 \widehat S_{j,d,p}(h)\longrightarrow
 L_{j,d}(h):=
 \sum_{\substack{n\ {\rm primary},\ (n,2d)=1\\ d'\bar n\mid h}}
          (Nn/d)n^{-(j+1)}\,\widehat U_j(h/(d'\bar n)) .                 \tag{3}
$$
The right side is a *finite* divisor sum. There is no moving tame character here; this is a complex Fourier probe on the actual full arrays.

For fixed $n$, the discrete sample of $U_j(d'nz)\overline{e_h(z)}$ converges to its torus integral. To verify this despite the poles, note that the finitely many poles are fixed nonzero tame torsion points, with distance $\gg_{n,j,d}p^{-1/2}$ to the grid for large $p$: multiplication by $\pi$ sends them to nonzero points of fixed finite order. The number of grid points in a disk of radius $r$ is $O(1+pr^2)$. Grouping in annuli at scales from $p^{-1/2}$ to $\delta$ bounds the normalized sum of absolute values near each pole by $O_{n,j,d}(\delta+p^{-1/2})$; the analogous integral is $O(\delta)$. Away from those disks, ordinary Riemann sums on square cells of the rotated grid converge. Multiplication by $d'n$ on the torus preserves Haar and its pullback acts on frequencies by $h\mapsto d'\bar n h$; averaging over the kernel gives the stated Fourier coefficient in (3), zero if divisibility fails. For $j\ge2$ use the uniform normalized $L^1$ bound on $U_j$ on the grid and that all retained $d'n$ permute the grid, then absolute summability of $|n|^{-(j+1)}$ to pass the limit through (2).

For $j=1$ the following separate estimate supplies uniform tail control. Let $\widehat U_{1,p}(k)$ denote the grid Fourier coefficient. Frequencies are modulo $\bar\pi O$, and choose a nearest Gaussian representative $k_0$ with $|k_0|\le\sqrt{p/2}$. Then
$$
   |\widehat U_{1,p}(k)|\ll (1+|k_0|)^{-1}+p^{-1/2}.                       \tag{4}
$$
Indeed $\bar\partial U_1$ as a torus distribution is a finite sum of point masses at its simple poles. Its Fourier transform is bounded, and the symbol of $\bar\partial$ has modulus a fixed multiple of $|h|$ for $h\ne0$; thus $|\widehat U_1(h)|\ll (1+|h|)^{-1}$, also for $h=0$ by integrability. Convolve with a smooth radial mass-one bump of radius $p^{-1/2}$ (or any fixed multiple). The mean-value property gives equality off the small pole disks; on those disks both the smoothed function and its sampled original values are $O(\sqrt p)$, by the simple poles and the fixed tame distance. There are $O(1)$ sampled points per disk. The normalized error is $O(p^{-1/2})$. The smoothed function has absolutely summable coefficients bounded by $C_B(1+|h|)^{-1}(1+|h|/\sqrt p)^{-B}$. Sampling aliases precisely the frequencies $k_0+\bar\pi O$, since that is the annihilator lattice of $G_\pi$. The nonzero aliases have absolute sum $O(p^{-1/2})$: for $r\ne0$ in $\bar\pi O$, $|k_0+r|\ge(1-1/\sqrt2)|r|$, and sum the rapidly decaying bound over $r/\bar\pi\in O-\{0\}$. This proves (4).

For any fixed nonzero $h$ and large $p$, the Fourier coefficient of the $n$ term of (2) is $\widehat U_{1,p}(h/(d'\bar n)\bmod\bar\pi)$. On a shell $R<|n|\le2R$ with $1\le R\le\sqrt p$, the map from retained residues $n\bmod\pi$ to these frequencies is one-to-one, and each residue occurs $O(1)$ times. The shell has $O(R^2)$ points. The sum of $(1+|k_0|)^{-1}$ over any set of at most $C R^2$ distinct representatives is $O(R)$: order them by radius and use the ordinary Gaussian lattice disk count. The $p^{-1/2}$ term in (4) contributes at most $O(R^2/\sqrt p)\le O(R)$. Multiplying by $R^{-2}$ bounds the absolute shell contribution by $O(1/R)$. For $R\ge\sqrt p$, each residue occurs $O(R^2/p)$ times, and the sum of (4) over all residues is $O(\sqrt p)$, yielding a shell bound $O(p^{-1/2})$. Thus the tail from fixed $R_0$ up to $p$ is $O(1/R_0+\log(p)/\sqrt p)$.

For the still larger radial tail, include the Fourier coefficient, primary mask, old Jacobi sign and deleted primes in a periodic coefficient on $O/(M_d\pi)$ for fixed $M_d$ divisible by $8d$; set the coefficient zero on omitted residues. By (4) its modulus is bounded. For any residue class of this lattice, whose mesh is $\asymp_d\sqrt p$, the angular sum of $e^{-2i\arg n}$ over $0<|n|\le R$ is $O_d(1+R/\sqrt p)$ uniformly in the translate. This is the disk integral zero and square-cell comparison in R29: boundary and near-origin cells have that bound, and the derivative of the angular function is $O(1/|n|)$ on the remaining cells, which contribute the same bound after annular summation. Summing over $O_d(p)$ classes gives a partial sum bound $O_d(p+\sqrt p R)$. Partial summation with weight $|n|^{-2}$ bounds the radial tail from $R=p$ to infinity by $O_d(p^{-1/2})$; the terminal term tends to zero. It also identifies radial summation with the continued value in R29, by the same estimates for the convergent Dirichlet series. Combining the tails and the finite-term limit proves (3) for $j=1$. This uses no character-sum conjecture.

## 3. A genuine uniform width for both old rows

Fix $j$. For each $d$ there is some frequency $h_0\in O$ not divisible by $d$ with $\widehat U_j(h_0)\ne0$. Otherwise Fourier uniqueness would make $U_j$ invariant in $L^1$ under all translations by $E[d]$ (on the scaled torus). As $U_j$ is meromorphic, equality almost everywhere on the regular locus gives equality of meromorphic functions. A nonzero odd $d$-torsion translation cannot preserve its nonempty pole set, which consists of dyadic torsion. This is a contradiction. Choose such an $h_0$ of minimal norm. It is nonzero, and if $\bar n\mid h_0$ with $n$ a nonunit, the quotient is still not divisible by $d$ and has smaller norm. Its Fourier coefficient is zero by minimality. Since $1$ is the only primary unit, (3) now gives
$$
 L_{j,d}(d'h_0)=\widehat U_j(h_0)\ne0,\qquad
 L_{j,d'}(d'h_0)=0.
$$
The second equality follows because all its divisor frequencies must be multiples of $d$, whereas $(137,219)=1$. Do this separately for both $d$. The resulting two fixed frequencies give a two-by-two matrix of the **actual normalized row** Fourier coefficients tending to a diagonal matrix with nonzero diagonal. By (3), it has a uniform positive lower singular-value bound for large $p$. In particular
$$
 \frac1p\sum_{z\in G_\pi}
 \left|\sum_d t_d S_{j,d,p}(z)\right|
       \ \gg_j\ (|t_{137}|^2+|t_{219}|^2)^{1/2}                            \tag{5}
$$
for all complex $t_d$, since each Fourier coefficient of a function is bounded by its normalized $L^1$ norm. This bound also holds after multiplying the two rows by arbitrary scalars with moduli bounded above and below by fixed positive constants. No claim of pointwise independence modulo $\pi$ is made.

For $j\ge2$ the normalized grid $L^{3/2}$ norm of each $S_{j,d,p}$ is uniformly bounded: use the annuli of a fixed simple-pole function and the triangle inequality in the absolutely summable series (2), where every dilation permutes the grid. Its supremum is $O_j(\sqrt p)$ by the same simple-pole bound. For $j=1$, R29 (6) and the simple-pole grid estimate give normalized $L^2$ norm $O((1+\log p)^{3/2})$; its supremum is $O(\sqrt p(1+\log p))$ directly from the original $A_{1,d}$, since the normalized $L^1$ of $D f_d$ on the grid is $O(1+\log p)$ (double poles of fixed tame order). Here $|c_{1,d,\pi}|\asymp1$.

## 4. Exact balancing in the two-row Gaussian lattice

Let $w_j$ be any nonzero fixed rational weights for a finite list of consecutive $j=1,\ldots,J$ and let the prescribed outer residues be $r_j m^{-1}\omega(a)^{-j}\bmod\pi^H$, with $r_j$ common to both curves. Enlarge the fixed $c_H$ to clear all weights. Define columns
$$
 v_j(a)=\left(c_H\alpha w_j A_{j,d}(a)/\sqrt d\right)_{d=137,219}\in O^2.
$$
Their actual normalized scale is $p^{j/2}$, since $|c_{j,d,\pi}|\asymp p^{(j-1)/2}$. By (5) the normalized columns $v_j(a)/p^{j/2}$ have a uniform lower complex-linear $L^1$ width. More explicitly, for every complex unit vector $c\in\mathbb C^2$ the sum of $|\langle c,v_j(a)\rangle|$ is $\gg_H p^{1+j/2}$. For $j\ge2$ discard columns of norm $>R_jp^{j/2}$ with a sufficiently large fixed $R_j$: by the $L^{3/2}$ bound the lost sum is at most $C_H R_j^{-1/2}p^{1+j/2}$, so the remaining width is still $\gg_H p^{1+j/2}$. For $j=1$, use the $L^2$ bound and take $R_1=C_H(1+\log p)^3$, so the lost sum is at most $C'_H(1+\log p)^3p^{3/2}/R_1$, small relative to the width. Call these remaining columns small and the others large. The supremum of all columns is $O_H(p^{(j+1)/2})$ for $j\ge2$, and $O_H(p(1+\log p))$ for $j=1$.

The small/large sets are invariant under $\mu_4$ because $v_j(ia)=i^jv_j(a)$. Use one representative of each $\mu_4$ orbit for the rounding. Each full width is four times the width on these representatives, since multiplication by $i^j$ preserves the absolute inner product. A lift at a representative determines the others by $\lambda_{ia,j}=i^{-j}\lambda_{a,j}$, satisfying all prescribed residues since $\omega(i)$ is exactly the selected $i$.

Write a nearest representative of each prescribed residue as $\pi^H(s_a+it_a)$ with $s_a,t_a\in[-1/2,1/2]$. Permit instead the four corner lifts
$$
   \lambda_{a,j}=\pi^H(s_a+\epsilon_a+i(t_a+\eta_a)),
             \qquad\epsilon_a,\eta_a\in\{-1,1\}.
$$
These are Gaussian integers in the same individual residue class, bounded by $(3/\sqrt2)p^{H/2}$. The two real intervals between the permitted endpoints each contain $[-1/2,1/2]$. All balancing below is on the vector sum divided by $\pi^H$; thus the real variables lie in those intervals. The orbit factor four can be kept outside the entire sum.

We record two elementary real-linear facts, in $\mathbb C^2=\mathbb R^4$. First, if a fractional choice of interval coordinates solves a given four-real-equation linear system, it can be moved within the box until at most four coordinates are interior. If more than four are interior, their real column vectors are dependent; move along a nonzero dependence until the first coordinate hits an endpoint, preserving the equations. Repeat. Round the last at most four coordinates to the closer permitted endpoint, each error at most one. The error in the vector sum is bounded by four times the largest participating column norm. This is also an exact rational algorithm here: the real columns are the real coordinates of $v_j(a)$ and $iv_j(a)$, which are integer, and the interval endpoints are rational.

Second, the image of the centered box $[-1/2,1/2]^2$ for all small columns contains a Euclidean ball of radius $\gg_H p^{1+j/2}$. Indeed its support function on any real unit functional $\ell(v)=\mathrm{Re}\langle c,v\rangle$ is
$$
 \tfrac12\sum_{a\ {\rm small}}\big(|\ell(v_j(a))|+|\ell(iv_j(a))|\big)
 \ \ge\ \tfrac12\sum_{a\ {\rm small}}|\langle c,v_j(a)\rangle|
 \ \gg_H p^{1+j/2}.
$$
A symmetric compact convex set whose every support function exceeds a radius contains that ball, by real hyperplane separation. The centered box is a subset of the permitted fractional intervals. The assertions are for representatives; restoring the common factor four changes only constants.

Process $j=J,J-1,\ldots,1$. For each stage first round all large columns from the fractional zero choice, incurring an error $O_H(p^{(j+1)/2})$ for $j\ge2$ or $O_H(p(1+\log p))$ at $j=1$. At the largest $j$ the incoming residual is zero. At every later $j\ge2$ it is $O_H(p^{(j+1)/2})$ by the previous stage. The small-column ball can absorb the sum of incoming residual and the new large-column error, since its radius is $\gg_H p^{1+j/2}$, larger by a factor of order $\sqrt p$. Choose fractional small variables whose sum is exactly minus that residual and round them by the first fact. The resulting residual is $O_H(p^{j/2})$. At $j=1$ the incoming residual is $O_H(p)$ (or zero if $J=1$), and the ball of radius $\gg_H p^{3/2}$ absorbs it plus $O_H(p(1+\log p))$. The final residual is $O_H(\sqrt p(1+\log p)^3)$. Multiplication by $\pi^H$ and restoration of the orbit factor proves (A) for
$$
 T_{H,d}=\frac{c_H\alpha}{\sqrt d}
       \sum_{j=1}^J w_j\sum_{a\in G}\lambda_{a,j} A_{j,d}(a).
$$
The same coefficient choices work on both curves. The fractional feasibility steps can be chosen rational by linear programming over rational polytopes; no numerical test or generic positioning assumption is part of the proof.

## 5. Exact original applications and remaining bound

Use the weights $w_j=(-1)^{j-1}\binom{H-2}{j}/j^2$ and the actual R30 calibration $r_j\equiv\rho_j^{-1}\bmod\pi^{H-2}$. Every weight is nonzero. In the selected local ring,
$$
 T_{H,d}\equiv c_H\alpha a_{2,d}/\sqrt d\pmod{\pi^H}.
$$
This follows from R30 (2),(3) without alteration: its Haar map is integral, so changing any lift by a multiple of $\pi^H$ cannot alter the residue. The fixed $c_H$ and $\sqrt d$ and the opposite prime $\alpha$ are units at the selected place after omitting the fixed exceptions. If $T_{H,d}\notin\pi^HO$, then the **original usual** $p$-primary group is finite by R30; if that group is infinite then $T_{H,d}$ is divisible by $\pi^H$. This does not require that the full Sha already be finite.

For the R28 fourth-divisibility test take $H=4,J=2$, $w_1=3,w_2=1/4$, and $r_1=r_2=1$. R28 (4),(6) gives exactly its original sufficient condition for any coefficient lifts in the same classes. The bound is now $O(p^{5/2}(1+\log p)^3)$ for the same-choice cleared pair, rather than the absolute $O(p^4)$. It does not assert the nearest-representative coupled-array identity of R29 (8) for these *different* lifts.

In both applications the improvement is a structured choice of the original coefficient lifts, using actual full arrays and all individual congruences, not merely selecting the nearest representative of the final residue. The bound still exceeds the minimum modulus $|\pi^H|=p^{H/2}$ of a nonzero Gaussian integer divisible by $\pi^H$ by a factor $O(\sqrt p(1+\log p)^3)$. Nor is characteristic-zero nonvanishing of the rounded outputs proved. Thus neither (A) nor the fixed-frequency width proves that the matched residue is nonzero for infinitely many research primes. No assertion is made uniformly in growing $H$; the fixed pole sets, row-separation constants and denominator clearing depend on $H$. The actual cross-prime nonvanishing remains the missing mathematical input.
