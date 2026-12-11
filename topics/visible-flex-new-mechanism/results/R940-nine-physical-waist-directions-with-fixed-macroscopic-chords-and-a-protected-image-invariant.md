# Nine physical waist directions preserve the two large chords and distinguish every image

**Proved.** The [moving analytic oval](./R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md) admits the following extension for the [normalized conformal disk](./R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md). It changes the physical first and second forms in a whole collar. The initial and terminal diametral witnesses, the constant perimeter, the saddle curvature along the waist and a separating invariant at every time survive. Vertical planes of reflection need not survive.

## The family

Use the outward normal angle $\alpha$, $N=(\cos\alpha,\sin\alpha)$ and $T=(-\sin\alpha,\cos\alpha)$. Set
$$
 \begin{aligned}
 I&=\prod_{i=1}^{10}\frac{2i}{2i+1},\qquad M=\frac{.895}{I-1/21},\\
 \rho_t&=.323+M\sin^{20}\alpha+
  \frac{.0168t}{336}(25\cos4\alpha-168\cos8\alpha+143\cos12\alpha).
 \end{aligned}
$$
Let $h_t+h_t''=\rho_t$ with $h_t$ of period $\pi$ (invert on each even Fourier mode). Add to $h_t$ an arbitrary continuous-in-time combination $p_t$ of the nine functions
$$
 \frac{1-\cos4\alpha}{1+(j+4)^2}
  \begin{cases}
      \cos(j\alpha),&j=2,6,10,\\
      \sin(j\alpha),&j=2,4,6,8,10,12.
  \end{cases}
$$
Write $\widehat\rho_t=\rho_t+p_t+p_t''$ and require it positive. All the added functions have zero mean and double zeros at $\alpha\in\frac\pi2\mathbb Z$. The new position
$$
         O_t=(h_t+p_t)N+(h_t'+p_t')T
$$
has derivative $\widehat\rho_t T$. It is a strictly convex oval centered at the origin, since in each support direction the unique maximum occurs at its own normal angle. Its perimeter is unchanged, it has the half-turn symmetry, and both pairs of axis-normal positions are fixed. The planar reach is at least $\min\widehat\rho_t$, by strict convexity of every smaller inward offset and uniqueness of the closest point on the outer side.

The original axis distances are $\int_0^{\pi/2}\rho_t\sin\alpha\,d\alpha$ and $\int_0^{\pi/2}\rho_t\cos\alpha\,d\alpha$ by integrating the derivative and using the original reflections. Neither integral contains any contribution from the time term: for the frequencies $4,8,12$ the two weights both give $1/(1-j^2)$ and the indicated linear combination is zero. The difference is exactly $M(I-1/21)=.895$. Use the normal angle zero at time zero for the distinguished boundary point and $\pi/2$ at time one, carrying its antipode by the half-turn. At intermediate times one may use the angle at the corresponding **old** shifted arclength. The new boundary need not have old arclength speed. The two endpoint chords alone force displacement at least .895 for either rigid alignment sign, hence above $.3D_0$ whenever $D_0\le2.982$.

## An unmarked distinction protected against all nine changes

At frequencies 18 and 20 the two cosine coefficients of $\widehat\rho_t$ are fixed and nonzero by the binomial expansion of $\sin^{20}\alpha$. The added terms have frequencies at most 16. A planar congruence must preserve the center and act on normal angles by $\alpha\mapsto\pm\alpha+\gamma$. The two protected coefficients imply $18\gamma,20\gamma\in2\pi\mathbb Z$, hence $\gamma\in\pi\mathbb Z$. At frequency 12 no permitted cosine term contributes, since neither $j$ nor $j\pm4$ can give that frequency for the three cosines. Sine terms do not affect its cosine coefficient. Thus this coefficient has nonzero slope $.0168\cdot143/336$ and is invariant under the remaining possibilities. Distinct times cannot give congruent ovals.

For a compact connected embedded closed extension with horizontal mirror and half-turn, meeting the horizontal plane precisely along this oval with strictly negative Gaussian curvature there, the [saddle-sign criterion](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) applies. The two symmetries give the required central inversion. Hence the unmarked images are noncongruent. Compactness of the orthogonal group and boundedness of translations along any convergent alignment to zero error give strictly positive unmarked distance.

## Installing these changes on the actual disk

In the original parameters take vertical derivative $X_y=L e_3$ and $X_{yy}=-L^2 K_0\rho_t N$ at the waist, with $K_0<0$. Here $L$ denotes the radial speed, and $\alpha$ is evaluated in the original chart. Let $H_0,H_2$ be the quintic Hermite polynomials whose derivatives of orders zero through two at zero are respectively $(1,0,0),(0,0,1)$ and whose three corresponding values at one vanish. Extend them by zero beyond one. For any $0<c<1$ add
$$
 H_0(y/c)(p_tN+p_t'T)
       -c^2L^2 K_0 H_2(y/c)(p_t+p_t'')N .
$$
The change is linear, vanishes with its two-jet at the inner edge, and preserves the pole and the vertical derivative. Along the waist the transverse second derivative now has $\widehat\rho_t$ in place of $\rho_t$. The mixed derivative there vanishes and the two principal curvatures in the convention of positive curvature on a round outward sphere are $1/\widehat\rho_t,K_0\widehat\rho_t$. Their product is $K_0$. The extension glues across the horizontal mirror in $C^2$. In the old nominal arclength variable the physical boundary speed is multiplied by $\widehat\rho_t/\rho_t$. This factor must be included when evaluating the logarithmic boundary mean in the Gaussian moment formula.

The conditions on the whole physical extension, especially its reach, are separate. Neither the planar reach nor the protected Fourier data bound the curvature inside the transition collar.
