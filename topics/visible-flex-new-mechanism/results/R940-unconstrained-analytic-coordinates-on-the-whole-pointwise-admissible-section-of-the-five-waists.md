# Analytic coordinates using the entire pointwise curvature range of the five waists

**Proved.** The [polynomial clock](./R940-an-analytic-clock-through-the-five-turns-with-two-uniform-curvature-bounds-and-exact-jet-interpolation.md) admits a replacement with no fixed angular partition. On each section with first harmonic $A_1x$, seven unrestricted real coordinates now parametrize **all** eight-mode turns satisfying the four strict pointwise bounds of that construction. The inverse is real analytic and 1-Lipschitz in those coordinates at fixed $x$. A finite polynomial calculation gives its differential without angular quadrature, even at a change of the actual degree. This enlargement includes an explicit near-middle turn along the velocity direction of the physical disk calculation that was excluded by the previous sufficient test.

## An actual gap between the two feasible sets

Use the exact arrays $M,k$, constants $C=1.0477$, $R=.29869$ and function $K_*=.948J$ of the [actual disks](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md). Take
$$
 w=M+\frac{3}{10^{10}}(10000000,0,-3916163,0,39863659,0,-15850309,0).
$$
This uses a rational rounding of the odd part of the first coefficient of [the time calculation](../notes/R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#infinitesimal-and-higher-order-metric-equations-on-the-adjusted-middle-disk). The claim here only concerns its specified waist. With $\theta=2\phi$, $q=1+\sum_{j=1}^8 w_j\cos(j\theta)$ set
$$
 s_1=q-.08,\quad s_2=C-Rq-.02,\quad
 s_3=q+RCK_*-.004,\quad s_4=q-RCK_*-.004 .
$$
All four are positive, but Bernstein entry 4 (numbered from 0) of $s_1$ on the first of the 32 uniform intervals in $(1+\cos\theta)/2$ lies strictly between $-.004761$ and $-.004759$.

Here are rational instructions for verifying both signs. Substitute $P_0=1$, $P_1=2u-1$, $P_{j+1}=2P_1P_j-P_{j-1}$ for the cosine polynomials, so $J=\sum_{j=0}^5 k_j P_{2j}$. For coefficients $a_j$ in increasing powers of $u$ put $b_i=\sum_{j\le i}a_j\binom{i}{j}/\binom{10}{j}$, padding to degree ten throughout. The stated negative entry is $32^{-4}\sum_{j=0}^4\binom{4}{j}31^{4-j}b_j$. For positivity take the successive rows of adjacent averages starting at $b$. First entries give the left child, last entries in reverse order the right child. Stop on a positive list, otherwise bisect. The leaf counts, maximum depths and strict lower bounds on all leaf entries in order are
$$
 (11,6,.0008009),\quad (2,1,.32093),\quad
 (6,3,.08252),\quad (8,4,.002279).
$$
The entire segment from $M$ to this point is admissible by affinity.

## Full sections and a finite boundary value of the objective

Let $v=(w_2,\ldots,w_8)$, $w_1=A_1 x$ with $-1\le x\le1$, and write $s_a=b_a+d_a x+L_a v$. The rows $L_a$ are functions of $\theta$. Let $D_x$ be the section of strict positivity for every angle. It is open and convex and contains the positive interpolants of the five given data. It is bounded by $|w_j|\le 2$, using positivity and mean one of $q$. Write $\langle\cdot\rangle$ for normalized angular integration. For $\mu>0$ take
$$
 \Psi_x(v)=\tfrac12|v|^2-\mu\sum_{a=1}^4\langle\log s_a\rangle,\qquad
 G_x(v)=v-\mu\sum_a\langle L_a^T/s_a\rangle .
$$
The log integral may remain finite at boundary contact. The following gradient argument is therefore important.

Fix $u\in D_x$ and put $m=\min_{a,\theta}s_a(x,u)>0$. Along a sequence approaching the boundary one minimum $\delta$ tends to zero, passing to a subsequence if necessary. At its minimizing angle the first derivative vanishes and the second derivatives are uniformly bounded throughout the circle by a constant $2B$. Therefore the relevant reciprocal has mean at least
$$
 \frac1{2\pi}\int_{-1}^{1}\frac{dt}{\delta+Bt^2},
$$
which diverges. The terms all have the same favorable sign in
$$
 (G_x(v)-v)\cdot(v-u)
   =\mu\sum_a\left(\left\langle s_a(x,u)/s_a(x,v)\right\rangle-1\right).
$$
Thus the gradient leaves every bounded set. Its derivative is
$$
 H=I+\mu\sum_a\left\langle L_a^T L_a/s_a^2\right\rangle\succeq I.
$$
The image is open by the inverse function theorem and closed by the boundary argument and boundedness of the section. Strong monotonicity gives injectivity. Compact angular integration of the locally uniformly analytic integrands gives real analyticity, so $V(x,y)=G_x^{-1}(y)$ is jointly real analytic, locally also across the end sections.

For an admissible trial $u$ and the closed-section projection $p$ of $y$ we have
$$
 |V-u|\le |G_x(u)-y|,\qquad |V-p|\le 2\sqrt{\mu},\qquad
 \delta V=H^{-1}\left(\delta y-\mu\sum_a\langle L_a^T d_a/s_a^2\rangle\delta x\right).
$$
The first follows by strong monotonicity. For the second use $(y-p)\cdot(V-p)\le0$ and dot $V-y$ with $V-p$. Each integral contributes at most $\mu$, since $s_a(x,p)\ge0$. The last formula is implicit differentiation. The normalization here is one angular mean per constraint.

## Finite recovery of all the moments

Each slack is a cosine polynomial of degree at most ten. For one such slack let $P(z)=z^{10}s(z)$ where $\cos(j\theta)$ is replaced by $(z^j+z^{-j})/2$. On the circle the winding of $P$ is ten by strict positivity. Hence it has exactly ten internal zeros counted with multiplicity, including any zero at the origin. Write $P=P_iP_o$ with $P_i$ the monic product over the internal zeros and $P_o$ the remaining factor, including its scalar. They are coprime. For $h=1,2$ and $0\le l\le16$ form the polynomial remainder
$$
 B_{hl}=\left[z^{l+10h-1}(P_o^h)^{-1}\right]\bmod P_i^h .
$$
The inverse is in the polynomial quotient ring, computable by a linear system of dimension $10h$. Then
$$
 \left\langle \cos(l\theta)/s^h\right\rangle
     =[z^{10h-1}]B_{hl}.
$$
Indeed the imaginary integral for the corresponding exponential vanishes. After conversion to the unit-circle integral with factor $1/(2\pi i)$ the rational integrand differs from $B_{hl}/P_i^h$ by a rational function without poles in the disk. All poles of this proper fraction are internal, so its integral is the coefficient of $1/z$ at infinity by enlarging the circle. This proof needs neither simple roots nor a nonzero degree-ten cosine term. In particular for algebraic feasible input the gradient and its differential have algebraic entries when $\mu$ is algebraic. Products of cosines in the Hessian require at most harmonic 16. For numerical work one can enclose the factor and linear solve or integrate directly with error control. Factoring close to contact can be ill conditioned.

The quarter-shift changes variables in the four means and preserves the norm. Thus the inverse has precisely the equivariance required for the five assigned poses. Apply the same interpolation of gradient values and their derivatives, followed by the inverse, as in the linked clock proof. One may add the displayed near-middle pose and its conjugate at their distinct first harmonics or prescribe the indicated velocity at zero. All strict pointwise inequalities persist for the full continuous clock. The prescribed-metric continuation and the [jointly selected metric](./R940-the-five-physical-disks-determine-one-analytic-metric-by-minimizing-every-successive-position-coefficient.md) apply on a common positive width. This adjustment controls the waist and construction of the inner strip. A whole moving cap needs additional metric and geometric estimates.