# R1255. A finite coefficient test for genuine image change at the free-cap portal

**Status: proved.** For the actual finite Run159 representation, suppose the initial and quarter-clock maps are $C^2$ embeddings. A nonzero saved Cartesian $x$ coefficient in any sine or cosine column of frequency $m\not\equiv0\pmod4$ implies $\delta_E>0$. The conclusion allows every orthogonal transformation, including reflections, and arbitrary translations. It has no common-metric or material-displacement hypothesis. The hypothesis on the word can be decided by a finite exact scan without evaluating a surface jet. No F3 state, numerical fit, embedding, all-phase reach, or macroscopic displacement is claimed to have been obtained by this proof.

## 1. What is fixed, and what can vary

Use the free-cap field defined by the complete Run159 specification. The reference geometry is only used here in its **planar** part. Write $s=\pi-u$, $s_0=9/100$, $b=21/100$, $a=27/40$, and $e(q)=(\cos q,-\sin q)$ in the world $YZ$ plane. On $s<.100$ the unmarked base is $(a+c,se(q))$, where $c$ is the fitted scalar. A neighborhood of $s=s_0$ is disjoint from every mark, even after the quarter rotation. In that neighborhood the actual unmarked field at a fixed word is
$$
F(s,q)=(a+c,se(q))+\chi(s)W(s,q),\qquad
\chi(s)=S_7((s-s_0)/b)
$$
with $S_7(z)=35z^4-84z^5+70z^6-20z^7$ on $[0,1]$ and the prescribed constant continuations. The unrestricted three-dimensional vector is
$$
W(s,q)=\sum_{m=0}^{M}h(s)^m
 \left[A_m(-\cos s)\cos(mq)+B_m(-\cos s)\sin(mq)\right],
\qquad
h(s)=\frac{\sin s}{\sqrt{\sin^2s+.12^2}} .
$$
Here $A_m(v)=\sum_{j=0}^{d} A_{jm}T_j(v)$ and likewise for $B_m$; $B_0=0$. At F3, $M=176$ and $d=88$. All coefficient entries of the saved binary64 word are exact dyadic rationals in the real finite representation. Real positions are evaluated from the analytic formula. Ordinary rounded trigonometric or world samples do not define the coefficient test.

At a quarter clock the unmarked exterior has precisely the same point set as at phase zero, since every full material circle is translated through its own period. The four marks instead are rotated in physical space by $Q$, the rotation through $-\pi/2$ around the $x$ axis. The marked disk and the exterior coincide with their respective rigid and angular formulas on a real open flat collar $.050<s<.090$. In particular the set near the circle $s=s_0$ is stationary in world space as phase varies.

## 2. A radial graph coefficient in world coordinates

Use $v=se(q)$ as the planar parameter near the circle. The map into the world $YZ$ plane is $y=v+\chi W_\parallel$. It equals the identity and has identity derivative on the entire circle. It is a diffeomorphism in a common positive-width annulus about that circle. For example, restrict to the disk $|v|\le s_0+\eta$, extend the planar perturbation there by zero on $|v|\le s_0$, and choose $\eta$ small enough that its derivative norm is less than $1/4$. Integration on the convex disk makes the projected parametrization bi-Lipschitz onto its image. On smaller concentric annuli it provides single-valued physical graph coordinates on the exterior side. The marked height inside the circle does not affect this projection or its unmarked neighborhood.

Write the world planar point as $y=(s_0+t)e(\theta)$, $t>0$. Inverting the above map gives $s=s_0+t+O(t^4)$ and $q=\theta+O(t^4)$ in a local lift, uniformly over the circle. Indeed $\chi=O((s-s_0)^4)$, the inverse has bounded derivative, and $s_0>0$. The world $x$ height $H$ on this actual sheet therefore satisfies
$$
  H((s_0+t)e(\theta))=a+c+\frac{35}{b^4}\,t^4 U(\theta)+O(t^5),
  \qquad U(\theta)=W_x(s_0,\theta).                         \tag{1}
$$
All derivatives used to define $W$ are bounded on a closed neighborhood for each finite word. Replacing $s-s_0$ by $t$ in its fourth power incurs only $O(t^7)$, and evaluating $W_x$ at the ring incurs $O(t)$. Thus (1) is the fourth **one-sided normal coefficient of the unparametrized graph**. Arbitrarily large fitted tangential coefficients cannot remove it by a coordinate change. The two-sided fourth derivative is not required.

Let $N$ be any smaller closed collar containing the circle in its interior. If the phase map is an embedding, the compact images of the circle and of the complement of the interior of $N$ are disjoint and have positive distance. Shrinking the world annulus around the circle thus really compares the two sheets in (1), even when other parts of either global cap fold back in projection. The same argument works for the rotated initial or the final surface since the circle as a set is fixed by $Q$. Local graph equality there would imply
$$U(\theta)=U(\theta+\pi/2)\quad\hbox{for every }\theta .  \tag{2}$$

## 3. Detection by coefficient bytes

At any integer $m$ not divisible by four, rotation of its sine/cosine coefficient pair through $m\pi/2$ has no nonzero fixed vector. Different frequencies cannot cancel in (2), by real Fourier orthogonality. Also $h(s_0)>0$. It suffices that either scalar polynomial $A_m^x$ or $B_m^x$ have a nonzero value at $-\cos s_0$.

The Hermite–Lindemann theorem states that $e^\alpha$ is transcendental for nonzero algebraic complex $\alpha$. If $\cos(9/100)$ were algebraic, $e^{9i/100}$ would solve $z^2-2\cos(9/100)z+1=0$ over the algebraic numbers. This contradicts the theorem. The statement also holds on interpreting the decimal radius as the positive dyadic obtained by rounding it. The theorem used here is the exponential theorem, not merely the transcendence of $\pi$. The original source is Ferdinand Lindemann, *Ueber die Zahl $\pi$*, **Mathematische Annalen** 20 (1882), 213–225. The publisher gives the June 1882 issue and pagination; the reduction to the needed rational argument has a direct proof below. [Publisher record](https://doi.org/10.1007/BF01446522)

Since the Chebyshev polynomials $T_0,\ldots,T_d$ are linearly independent over $\mathbb Q$, a single nonzero dyadic coefficient makes its whole column polynomial nonzero. It cannot vanish at $-\cos s_0$. The finite scan checks every $A^x_{jm},B^x_{jm}$ for $1\le m\le176$, $4\nmid m$, $0\le j\le88$. Both signed zeros count as zero; no magnitude threshold is used. NaNs, infinities, a different layout, a missing parent, and an unbound F3 vector do not define a valid witness. If all tested coefficients are zero, this test makes no assertion of congruence.

For completeness there is even an elementary proof of the only exponential fact needed for the exact rational radius. Set $\lambda=9i/100$. If an integer polynomial $A(z)=\sum_{j=0}^n a_jz^j$ vanished at $e^\lambda$, remove powers of $z$ so that $a_0\ne0$. The constant-polynomial case is immediate. For arbitrarily large positive integers $p$ relatively prime to $100\cdot9\cdot n!\cdot |a_0|$, let
$$
 f_p(x)=\frac{(100x)^{p-1}}{(p-1)!}\prod_{j=1}^{n}(100x-9ji)^p,\qquad
 G_p=\sum_{\ell=0}^{\deg f_p} f_p^{(\ell)} .
$$
At $x=j\lambda$ all derivatives of order at least $p$ are Gaussian integers divisible by $p$: after centering the numerator it has Gaussian-integer coefficients, and $\ell!/(p-1)!$ is an integer multiple of $p$. Lower orders at $j\ge1$ vanish. At zero only order $p-1$ can additionally contribute, with value $100^{p-1}\prod_{j=1}^n(-9ji)^p$, a unit modulo $p$ in $\mathbb Z[i]$. Consequently $I=\sum a_jG_p(j\lambda)$ is a nonzero Gaussian integer. However $(e^{-x}G_p(x))'=-e^{-x}f_p(x)$ implies
$$
 G_p(0)A(e^\lambda)-I
      =\sum_j a_j\int_0^{j\lambda} e^{j\lambda-x} f_p(x)\,dx .
$$
On these finitely many imaginary segments the integrand has modulus at most $C^p/(p-1)!$ for a fixed $C$, so the right side tends to zero as $p$ grows. If $A(e^\lambda)=0$ this contradicts $|I|\ge1$. Substituting other integer numerators and denominators gives the same rational-radius conclusion. No quantitative transcendence assumption on a fitted word enters the test.

## 4. Identification in the full Euclidean group

On each actual marked disk the $x$ height is $H_i(1+v^{1+\alpha_i/2})(1-v)_+^4$, with $v$ the squared planar distance divided by $.009^2$, $H_i=\pm4\,10^{-6}$, and $\alpha_i=.2,.4,.6,.8$. Near the center the smooth quadratic term gives a scalar Hessian and the next term has a nonzero multiple of the Hessian of $|p|^{2+\alpha_i}$. In particular the difference of the scalar mean curvature from its central value has leading nonzero multiple of $|p|^{\alpha_i}$: the trace of that Hessian is $(2+\alpha_i)^2|p|^{\alpha_i}$, and the factors from normalizing the graph metric contribute $O(|p|^2)$. The central mean curvature is nonzero, so taking its absolute value preserves the exponent. At all other material points the actual image has locally Lipschitz second form, including the mark support rims and every cap and return seam. Under the embedding hypothesis these are therefore unique, intrinsic-to-the-image, pointwise Hölder exponents of the unlabelled absolute mean curvature. The argument accommodates either normal orientation.

Any ambient Euclidean congruence between the two phase images must take each mark to the mark of its own exponent. Their first three world centers are noncollinear at the shared $x$ height and the fourth has the other height. The centers are affinely independent and their final positions are exactly $Q$ times the initial positions. There is exactly one affine isometry with these four correspondences, namely $Q$. This includes improper isometries in the initial comparison. If $Q$ were a congruence, the stationary exterior near its portal circle would satisfy (2). Section 3 excludes this for the stated class of words.

Finally, for compact nonempty images, zero infimum of Hausdorff distances over $E(3)$ implies exact congruence. A minimizing sequence with bounded Hausdorff error has bounded translations (fix one initial and one bounded final image); the orthogonal factors have a convergent subsequence by compactness. The limiting Euclidean transformation has Hausdorff error zero. Hence the noncongruent pair here has strictly positive $\delta_E$. No estimate for a common Gram tensor or lower bound on a fitted material displacement was used.

## 5. Scope and original inputs

R1217 §4 detects transverse intersections of two actual stationary ellipse-cylinder bands after identifying the only possible rigid motion. R1252 §5 instead compares two actual tilted planes in a graft with a stationary marked exterior. Run159 frees the macro cap and the old waist. Its existing contract identifies the four marks, then invokes a hypothetical exact intrinsic isometry on the connected exterior. The present proof uses the unparametrized coefficient at the actual $.090$ radius to replace that last step. It certifies positive image distance for certain finite fitted words before their Gram residual is known, subject to the two embeddings; it does not certify those embeddings. A sequence of certified positive shape distances can tend to zero, so the result for a finite word does not assert a uniform limit separation.

The scientific geometry is Run159 blob $\texttt{ace1c299edf23f91bf1778dc433a67c1355357e0}$ (22521 bytes); the contract is $\texttt{6bf4f5bba3cfd9bac178e02e5e19dbb07755bd2b}$ (16169 bytes). The full original nine-file delivery is $\texttt{0a3dadc4952c9d05140161541da05165694350b4}$. R1217, R1252 and the original Run159 contract were read in full. The frozen input, fit, common-grid convergence, requested $.2D_0$ material displacement and $.1D_0$ reach are independent obligations.
