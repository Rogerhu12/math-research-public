# R238. An exact radial mean closes the original angular connection throughout the R236 annulus

**Proved.** Take the actual 392-cell, 256-angle, physical-radius septic height $z$ of R236 on $a=9/500\le r\le b=1283/5000$, with its same fixed signed metric and physical coordinates. There exists a unique $C^3$ radial correction $u$, normalized by $u(b)=0$ and $|u'|\le3\cdot10^{-5}$, for which the original horizontal connection of $Z=z+u$ turns by exactly $2\pi$ on *every* circle. Its two angular translation periods vanish exactly. In fact
$$
 |u'|<2.471\cdot10^{-5},\qquad |u|<5.90\cdot10^{-6}.
$$
The original Darboux curvature density of $Z$ has angular mean identically zero on the full annulus. This solves an entire radial function of the original projected problem. The nonconstant residual and the common Cartesian end jets remain to be determined. The R236 Gram bound belongs to its stated finite height.

## The actual nonvanishing derivative

In the notation of R236 write $s=z_r$, $t=z_\theta/r$, $D=1-t^2-s^2/E$. A prime on $t$ in the next three paragraphs denotes angular differentiation; angle brackets are normalized angular means. The R236 full-cell proofs give
$$
 t^2+s^2/E<S=.006492,\quad |F|<.00003442,\quad
 |\langle\Omega\rangle-1|<6.597\cdot10^{-9}.
$$
On 11930 physical intervals of length at most $2\cdot10^{-5}$, split at every support boundary, directed arithmetic on the original metric gives $1.000053<E<1.005$ and $q/r^2>.027$. Consequently $AB-C^2=F+qD/r^2>0$ everywhere. Thus the continuous diagonal entry $B$ never vanishes and has one sign on the connected annulus. The function $h=s+Et'=rEB$ has this same sign. Fix $r$ and put $G=\langle|h|\rangle=|\langle s\rangle|$.

For a mean-free, $\pi$-periodic function the mean-free primitive has normalized $L^2$ norm at most half the input norm, by Fourier series. The primitive of $h-\langle h\rangle$ has oscillation at most $\pi G$ since the positive part of the signed, mean-free function integrates to at most $\pi G$ over its period. This holds for either sign of $h$. Its centered primitive therefore has sup norm at most $\pi G$. As $t$ has zero mean and $Et'=h-s$, it follows that
$$
 \|t\|_2\le(\|s\|_2/2+\pi G)/E.
$$

The original connection satisfies the exact identity
$$
 \sqrt E\,\Omega=\frac{\sqrt D}{1-t^2}+\frac{s h}{E(1-t^2)\sqrt D}.
$$
Concavity of the square root bounds the first term by
$$
 1+\frac{t^2}{2(1-S)^{3/2}}-\frac{s^2}{2E}.
$$
The absolute mean of the second term is at most $\sqrt{S/E}(1-S)^{-3/2}G$. Using $(x+y)^2\le2x^2+2y^2$ in the bound for $\|t\|_2$, the coefficient of $\langle s^2\rangle$ is at most $1/[4E^2(1-S)^{3/2}]-1/(2E)<0$. With $\pi<355/113$ this yields
$$
 \sqrt E\langle\Omega\rangle-1 \le 10G^2+.083G.
$$
At $G=.0003$ the right side equals $.0000258$, whereas $\sqrt{1.000053}(1-6.597\cdot10^{-9})-1>.0000264$. Therefore $G>.0003$ at every radius. This bound uses the full physical height and does not presume its radial derivative is pointwise bounded away from zero.

## Exact solution of the angular mean

At fixed $r$ add a constant $\xi$ to $s$ and put $D_\xi=1-t^2-(s+\xi)^2/E$. The angular metric stays fixed. In its original arclength angle take
$$
 \Omega_\xi=\frac{1+(s+\xi)t'/(1-t^2)}{\sqrt{E D_\xi}},
 \qquad \Phi(r,\xi)=\langle\Omega_\xi\rangle-1 .
$$
Direct differentiation gives $\partial_\xi\Omega_\xi=(h+\xi)/(E D_\xi)^{3/2}$. Throughout $|\xi|\le3\cdot10^{-5}$, the established bound $|s|\le\sqrt{1.005 S}<.081$ gives $D_\xi>.99350$. Since $D_\xi\le1$ and $h$ has one sign,
$$
 \operatorname{sign}(h)\,\partial_\xi\Phi
 \ge \frac{G-|\xi|(.99350)^{-3/2}}{1.005^{3/2}}>.000267.
$$
Both endpoints of the $\xi$ interval bracket zero because the maximum original error is below $6.597\cdot10^{-9}$. The unique root obeys $|\xi(r)|\le6.597\cdot10^{-9}/.000267<2.471\cdot10^{-5}$. The radius-dependent data have two continuous radial derivatives ($z$ has three and its angular derivatives are finite Fourier series). The uniform nonzero derivative and the implicit function theorem give $\xi\in C^2[a,b]$, also across the common radial jets and the true metric support endpoints. Defining $u(r)=-\int_r^b\xi(v)\,dv$ proves the first assertions. The root can be evaluated by one-dimensional bisection on the stated fixed interval; it is defined by the entire continuous angle integral.

For $Z=z+u$ define $\gamma=\pi/2+\int_0^\theta\Omega_\xi\,dv$, with no angular subtraction. The correction is radial, so all old $\pi$-periodic/parity identities of the height and metric persist. In particular $\gamma(\theta+\pi)=\gamma(\theta)+\pi$. The true horizontal development $Y_\theta=L(\cos\gamma,\sin\gamma)$ has exactly zero integral over the full circle. Anchoring $Y(r,0)$ by its original radial formal derivative for $Z$, as in R236, gives a single-valued $C^2$ spatial map. For $U=2f+f_x=s/r$ and $A,B,C,F$ the R236 quantities before correction, put $J=(A+2qU)/E-qB$. The corrected covariant entries are $A+\xi'-q\xi/r,\ B_\xi=B+\xi/(rE),\ C$. Expanding the original Darboux determinant, the two quadratic terms in $\xi$ cancel and
$$
 F_Z=F+\xi J/r+\xi'B_\xi,\qquad
 \xi'=-\frac{\langle D_\xi^{-3/2}(F+\xi J/r)\rangle}
                  {\langle D_\xi^{-3/2}B_\xi\rangle}.
$$
The second formula follows from the R236 curvature identity and $\Phi=0$. The denominator is nonzero by the just-proved derivative bound. Hence $\langle D_\xi^{-3/2}F_Z\rangle=0$ exactly. The original angular rotation and translations close while the nonconstant curvature is still present.

The original outer scalar height and its angular derivatives at $b$ are retained. At $a$ the change in scalar height is the one free relative translation $u(a)$. At either end $Z_r=z_r+\xi$, $Z_{rr}=z_{rr}+\xi'$ and $Z_{r\theta}=z_{r\theta}$. The horizontal tangent also changes: the angle difference from the R236 closed-angle representation is the primitive of $(\Omega_\xi-\Omega_0)-\langle\Omega_\xi-\Omega_0\rangle$. It need not vanish. Thus the adjoining boundaries must repay the full changed spatial jets. The present theorem concerns the original angular connection, without assuming radial flatness of the full horizontal metric.

## The new true angular circles remain simple

There is an actual quantitative comparison of the two horizontal curves of R236 and R238. Anchor both at $(a,0)$ on the initial ray. Since $G\le.081$ and $D_\zeta>.99350$ throughout the intervening mean interval, the derivative formula gives
$
 \langle|\Omega_\xi-\Omega_0|\rangle
 \le(.99350)^{-3/2}(|\xi|G+\xi^2/2)<2.03\cdot10^{-6}.
$
The angle difference is the integral from zero of the even, $\pi$-periodic, mean-free function $\Omega_\xi-\Omega_0-\langle\Omega_\xi-\Omega_0\rangle$. Its primitive is odd and $\pi$-periodic, so its supremum occurs at some angle in $[-\pi/2,\pi/2]$. The integral of the absolute value of the even derivative on $[0,\pi/2]$ is half of its integral on a $\pi$-period. It follows that the angle difference is at most $\pi\langle|\Omega_\xi-\Omega_0|\rangle<6.38\cdot10^{-6}$. Since $L\le r$, this also bounds the new normalized horizontal angular tangent departure from its R236 counterpart.

On the anchor ray the change of radial horizontal speed is $|\sqrt{E-(s+\xi)^2}-\sqrt{E-s^2}|<2.02\cdot10^{-6}$ by the mean value theorem. The accumulated anchor displacement divided by $r$ has this same bound. The remaining angular integral takes the shorter direction around the closed curve, and costs at most $\pi$ times the normalized tangent departure. Consequently the new normalized horizontal position differs from R236 by less than $2.21\cdot10^{-5}$. Using the R236 ideal position and tangent bounds yields
$
 |Y/r-e_r|<.010287,\qquad |Y_\theta/r-e_\theta|<.002988,\qquad
 \det(Y/r,Y_\theta/r)>.98669 .
$
Every corrected horizontal angular slice is thus a regular, simple star-shaped curve of winding one. These same-slice bounds do not give the radial Jacobian or the complete corrected Gram enclosure.

## A compatible full Euclidean two-jet at the actual outer end

The corrected outer trace is noncharacteristic at every angle, quantitatively, even though the mean derivative estimate by itself does not give this pointwise assertion. On the original R236 trial $AB-C^2>.0267$. Thus $A,B$ have the same fixed sign everywhere. Write $M=|\langle s\rangle|/\sqrt E$. Then $M'=|\langle A\rangle|/\sqrt E$ because $A=s_r-qs/r$ and $(\sqrt E)'=q\sqrt E/r$. As $\langle B\rangle=\langle s\rangle/(rE)$, Cauchy–Schwarz gives
$
 M M'=r|\langle A\rangle|\,|\langle B\rangle|
 \ge r\langle\sqrt{|AB|}\rangle^2>.0267 r.
$
Hence $G(b)>\sqrt{.0267(b^2-a^2)}>.041$. Using this better value in the mean inverse proves $|\xi(b)|<1.64\cdot10^{-7}$.

The true last interval of the 392-cell trial has length greater than $.00065$. In the source the portion from $.25$ to $.2566$ has at most ten equal material subintervals: $\log(.2566/.25)<.0264$ and $\log(.2566/.018)>2$ suffice in its $384$-count mixed logarithmic/physical allocation. Its stored interior knot roundoff is below $10^{-14}$, and its outer end is the stated rational $b$. At fixed angle $s$ is a polynomial of degree at most eight on this cell, with sup below $.081$. Its endpoint derivative has absolute value at most $2(8)^2(.081)/.00065$. To see the degree factor, interpolate on $x_j=\cos(j\pi/8)$ on $[-1,1]$. The derivatives at $1$ of the Lagrange basis functions have signs $(-1)^j$ by their product formula. Their absolute sum therefore equals $T_8'(1)=64$, since $T_8(x_j)=(-1)^j$. The factor $2$ rescales the interval. Also $|q/r|=|ww'/E|<26$. For example, the base slope is below $.12$ with derivative below $.41$, all affine coefficients have modulus below $.006$, every bump has absolute value at most one and derivative at most $12/.04$, and its relative base-product derivative is also below that bound. It follows that $|A(b,\theta)|<16000$. Thus
$
 |s+Et'|=bE|B|>b(.0267)/16000>4.28\cdot10^{-7},
 \qquad |B_\xi(b,\theta)|=|s+Et'+\xi|/(bE)>10^{-6}.
$

There is now a correction supported in an arbitrarily small outer radial collar, followed by the same exact angular mean solve, which preserves the outer scalar height and slope of $Z$ and gives $F=F_r=0$ at $b$ for every angle. Choose a smooth cutoff equal to one near $b$. First add the cutoff times $(r-b)^2 h_2(\theta)/2$ with $h_2=-F_Z(b,\cdot)/B_\xi(b,\cdot)$. The lower two scalar jets and all their tangential derivatives persist at $b$, so the new residual is exactly zero there. Compute its full one-sided radial derivative after this first change. Add the cutoff times $(r-b)^3 h_3(\theta)/6$, using $h_3$ equal to the negative of that derivative divided by $B_\xi(b,\cdot)$. Only the third radial derivative changes at the end. Hence the new $F_r$ is zero there as well. Both correction functions are smooth, even and $\pi$-periodic. They are obtained from the actual physical residual, including its signed nonlinear terms.

Shrinking the support makes the size of the added height and of its first radial derivative, together with any fixed number of their angular derivatives, arbitrarily small. The R238 strict nonzero mean derivative on the compact radius interval then persists for a small additional radial-mean correction. The implicit function theorem yields its unique small slope; equivalently use the preceding quantitative bracket with a sufficiently small perturbation and its interior root margin. At $b$ the additional slope is exactly zero because the original angular turning is already correct there. The radial derivatives of the uncorrected turning defect through order two vanish at $b$ by the curvature identity and $F=F_r=0$. Differentiating the implicit scalar equation therefore gives zero first and second radial derivatives of the additional slope at $b$. Normalizing its height to zero there preserves *all* just-prescribed outer jets through order three. Away from the outer support its slope vanishes; a residual constant inner height shift can be included in the free inner translation. Angular star-shapedness persists for sufficiently small support by the strict same-slice bounds above, because the angular connection depends only on the lower radial jets and the displayed angular derivatives.

For this modified, mean-corrected height, the planar radial discrepancy satisfies $e_\theta=L I JT$ with $I=\int_0^\theta d$, $e(r,0)=0$. At $b$, $F=F_r=0$ gives $I=I_r=0$. Hence $e=e_r=0$ on the complete outer circle. Its radial first and second horizontal derivatives now equal the original compatible coframe expressions. This gives both angular and radial entries of the genuine Euclidean two-jet associated to this end's own lower scalar data. In particular, if an exact adjoining sheet on the same horizontal orientation branch has these boundary height and radial slope functions, its full Cartesian two-jet matches after a single horizontal rigid alignment: the nonzero $B_\xi$ and $F=0$ determine the same $z_{rr}$, and the angular frame, radial frame and their derivatives agree. The construction does not establish that the numerical outer Cauchy selector has already matched the actual adjoining sheet's nonconstant slope or the whole modified annulus's required metric bound.

## Reproduction

Run `node keep_dirichlet_mean_guard.mjs parameters/null-original-returns/keep/annulus-final.json OUTPUT.json` in `scripts/resume_980f70e5/` using the public original keep annular receipt SHA-256 `acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5`. It binds physical metric `c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159` and geometry `80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30`. The script uses scale $2^{120}$, all 13 signed support polynomials and the true derivative of the relative window. The directed numerators for the lower and upper $E$ and lower $q/r^2$ are respectively 1329298796253778888056190544979105956, 1334670055657993603006302746769795946 and 36854302443902281974054253180410316. The regenerated output SHA-256 is `cd4020d02d66f233d645180368be1e4d00f8d437a49468ab3e3449d941d4a1f3`. The physical 392-cell residual and spin guards are the R236 receipt b0063a4cf95c52a9ccdfed6861516b6670c1e564696b07f24d5b910cb8dc2e14.
