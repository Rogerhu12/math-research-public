# A single moving conjugate pole pair in the material rotation cannot bend a closed immersion

**Proved.** Let $X$ be a $C^2$ immersion in $\mathbb R^3$ of a compact connected surface without boundary. Let $a$ and $v$ be $C^1$ material fields, respectively real and real three-vector valued. On some open interval about zero take
$$
 q_t=(1+ta,tv),\qquad A_t=R(q_t)\,dX ,
$$
where $R(q)$ is quaternion rotation. If $dA_t=0$ for every such $t$, the rotations are spatially constant. Thus every family of primitives is a rigid motion. This holds without assumptions on curvature sign, genus, the zeros of $v$, the periods of the coframes, or whether the axes ever become tangent. Restriction to a smaller interval where $q_t\ne0$ is understood.

This excludes **degree one** in the [common-reference rational rotation pencil](./R935-recover-the-common-material-from-the-rotation-pencil-and-its-integrating-factor.md). Unlike a single common temporal Fourier angle, both coordinates of the conjugate pair can depend on the material point. See the [rational rotation identity](./R940B-quadratic-time-controls-for-a-rational-rotation-field-on-the-material-sphere.md) and the distinct [two common harmonics theorem](./R940B-rigidity-of-closed-isometric-surfaces-with-two-temporal-Fourier-harmonics.md). The conclusion is about the rotating **differential**. A simple material-dependent pole of the position can give a double pole in that differential. General quadratic and higher quaternion pencils are still available.

## The two closed projected forms

On $U=\{b=|v|>0\}$, put $m=v/b$, $P=I-m\otimes m$, $Jr=m\times r$, $\lambda=a-ib$. Quaternion rotation gives
$$
 A_t=dX+2\operatorname{Re}\frac{t H}{1+t\lambda},\qquad
 H=b(J+iP)dX.
$$
Indeed the extra real numerator over $(1+ta)^2+t^2b^2$ is $2tb((1+ta)J-tbP)dX$. Differentiate spatially. At each material point this is a rational identity in time after writing twice the real part as the sum of the two conjugate rational expressions. The double-pole coefficient at $t=-1/\lambda$ gives $d\lambda\wedge H=0$. The simple-pole coefficient then gives $dH=0$. Hence there are local potentials
$$
 dW=bP\,dX,\qquad dW^*=m\times dW,\qquad
 dX=f\,dW+m\,\omega,\quad f=1/b,\quad\omega=m\cdot dX .
$$
Differentiating the last identity and taking its normal component along $m$ gives $d\omega=0$, so write $\omega=dz$ locally. All of this holds also when $dW$ has rank one.

## Geometry on the rank-two set

On a connected component where $dW$ has rank two, use the metric of $W$ and orient locally by $m$. The pair of scalar projections of $W,W^*$ on any fixed direction whose first projection has nonzero differential gives conformal coordinates. Indeed the two differentials are quarter turns of one another with equal length. In these coordinates every Cartesian pair satisfies the Cauchy–Riemann equations up to the same choice of sign. Thus $W$ is harmonic and real analytic in these coordinates, and is minimal. The equation $d\lambda\wedge H=0$ makes $\lambda$ holomorphic or antiholomorphic in these same coordinates, so $a,b$ are harmonic. The argument uses only local primitives.

Identify tangent vectors with their images under $dW$ and put $A=dm$ in this identification. It is a symmetric trace-free Codazzi operator. Write $A^2=k^2 I$, so the Gaussian curvature of $W$ is $-k^2$. If $m$ is constant, closure of $dX$ immediately gives $df=0$, and then $d\lambda=0$. In the other case the zeros of $A$ are isolated. To see this, in an oriented conformal chart write $W_\xi$ for the complex derivative. The function $m\cdot W_{\xi\xi}$ is holomorphic. Its conjugate derivative vanishes because $W_{\xi\bar\xi}=0$ and $m_{\bar\xi}$ is a multiple of $W_\xi$ by trace-freeness, while $W_\xi\cdot W_{\xi\xi}=0$. Its zeros are precisely the zeros of the trace-free second fundamental form. Identical vanishing on any open set forces a constant normal on the component by analyticity.

Consider this latter, nonconstant case. The tangential part of $d(dX)=0$ yields
$$
 \nabla f=-A\nabla z . \tag{1}
$$
In fact at a point with $A=\mathrm{diag}(k,-k)$ it reads $f_1=-k z_1$, $f_2=k z_2$. Write $B=\nabla^2 z$ as an endomorphism. By the Codazzi equations and (1), $AB$ is symmetric, so $B$ commutes with $A$. Also
$$
 -\operatorname{tr}(AB)=\Delta f=\frac{2|\nabla f|^2}{f}
 =\frac{2k^2|\nabla z|^2}{f}
$$
by harmonicity of $1/f$. At $k>0$ it follows that
$$
 B=\sigma I-f\theta A,\qquad
 \theta=\frac{|\nabla z|^2}{f^2},\qquad \sigma=\tfrac12\Delta z .
 \tag{2}
$$
This extends by continuity across isolated zeros. No division by $|\nabla z|$ is used.

## A bounded first-order system at possible folds

Put $p=2\sigma/f^2$. Both $\theta,p$ are single-valued since the potentials need only be differentiated. Equations (1) and (2) give
$$
 d\theta=p\,\omega,\qquad
 dp=\frac{2k^2}{f^2}(1+\theta)\,\omega . \tag{3}
$$
For the second equation first work where $k>0$. Here (1) gives smoothness of $dz$ in the conformal chart. Skew differentiating (2) and applying the curvature identity for $\nabla z$ gives
$$
 \nabla\sigma+A\nabla(f\theta)=k^2\nabla z.
$$
Indeed in the eigenframe of $A$ the two scalar equations are
$\sigma_1+k(f\theta)_1=k^2z_1$ and $\sigma_2-k(f\theta)_2=k^2z_2$.
Insert $\sigma=f^2p/2$ and $A\nabla(f\theta)=-k^2\theta\nabla z-fp\nabla f$ to obtain (3). At isolated zeros of $A$, $p$ is continuous since $z$ is $C^2$, and the right side for $dp$ is continuous. Integration on coordinate segments through such a point by taking limits on both sides gives the same identity there.

In the original metric of $X$ one has $|\omega|\le1$ and
$$
 k/f\le |dm|_{\rm op,X}.
$$
To see the latter choose an $X$-unit vector annihilated by $\omega$. Its $W$-length is $1/f$, and $A$ multiplies lengths by $k$. In particular the coefficients of (3) are bounded on compact subsets of $U$ even close to a rank drop of $dW$. Also if $\nu$ is either unit normal of $X$,
$$
 (m\cdot\nu)^2=(1+\theta)^{-1}. \tag{4}
$$
Indeed $fm-\nabla z$ is normal to $dX=f\,dW+m\,dz$ and has squared length $f^2+|\nabla z|^2$.

Suppose a nonconstant-normal rank-two component did not occupy its entire component of $U$. Take a finite piecewise smooth path in that component of $U$ from a point in the rank-two component to a point outside it. Up to first exit, (3) bounds $1+\theta+|p|$ by its initial value times an exponential of a constant times the path length. At exit (4) precludes rank loss. Rank two is open, which is a contradiction.

Thus this component would be a whole component of $U$. The positive harmonic function $b$ there attains its maximum in the interior by compactness, since on any boundary $b=0$. It must be constant. Its component is therefore also closed and equals the entire material surface. Equations (1) and $k>0$ on a dense open set force $dz=0$. Then $dX=f\,dW$ with constant $f$, so $X$ is a minimal immersion of a compact boundaryless surface into Euclidean space. This is impossible because its coordinate functions would be harmonic and constant.

We have proved that on the entire rank-two set of $U$, $da=dv=0$.


## The tangent-axis region

On the interior $V$ in $U$ of the rank-one set, $m$ is tangent to $X$. Let $dX(\xi)=m$, so $\xi$ is a $C^1$ vector field and $dW(\xi)=0$. At each point choose $\eta$ with $dW(\eta)\ne0$. Now $d\lambda\wedge H=0$ implies $\xi(a)=\xi(b)=0$. Also
$$
 dm(\xi)\times dW(\eta)=0,\qquad dm(\xi)\cdot dW(\eta)=0.
$$
The first identity is closure of $m\times dW$. The second follows from $0=d\omega=dm\cdot\wedge dX=f\,dm\cdot\wedge dW$ since $m$ has unit length. Thus $dm(\xi)=0$.

Extend $\xi$ on $U$ using the tangential projection of $m$ to the plane of $dX$. Start its flow $\Phi_s$ at any $x\in V$. As long as the orbit stays in $V$, the fields $a,b,m$ are constant along it and $X(\Phi_s x)=X(x)+s m(x)$. Since $X$ is bounded the first exit time $S$ must be finite. The orbit up to exit stays on the compact level $b=b(x)>0$, so its endpoint exists in $U$, and the flow is $C^1$ with invertible differential through that time. At the exit point there are rank-two points arbitrarily close by the definition of $V$. Thus $da=dv=0$ there by continuity. For each $s<S$ the segment from $0$ to $s$ lies compactly in $V$, so $a\circ\Phi_s=a$ and $v\circ\Phi_s=v$ on a neighborhood of $x$. Differentiate at $x$ and pass to the limit $s\uparrow S$. This proves $da=dv=0$ at $x$ as well.

By density, $da=dv=0$ everywhere on $U$. If nonempty, any component has $b$ a positive constant and is closed in the material surface, whence $U$ is the whole surface and $a,v$ are constant. If $U$ is empty, $v$ is identically zero and all rotations are the identity irrespective of $a$. This proves the assertion.

## Scope for refinement

For an arbitrary affine quaternion choice nonvanishing at an initial time, shift time and right multiply by the quaternion inverse at that time, taking the initial immersion as $X$. This gives the normalized form above. A further spatially uniform time-dependent rotation may also be removed. On a connected surface the only remaining freedom in integrating the resulting coframes is translation.

In particular, fix $X$ and a compact time interval containing zero in its interior. Suppose normalized coefficients form a precompact sequence in spatial $C^1$ with quaternion norms uniformly bounded below on the product. If continuous families of immersion differentials approach these rotated coframes uniformly, pass to a subsequential limit of the coefficients. The limiting coframes have zero integral on every closed material loop at every time, hence are closed. By the theorem the differentials converge along that subsequence to rigidly rotated $dX$. After matching a base point by translation, integration along paths of bounded intrinsic length gives uniform convergence of positions modulo rigid motions. The marked displacement must tend uniformly to zero, by applying this to every subsequence. This argument uses approximation of the full coframe. A relative metric error alone supplies no such approximation to an affine pencil, and no finite tolerance exclusion is asserted.
