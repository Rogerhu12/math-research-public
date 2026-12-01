# Rational rotation fields with a quadratic closedness numerator on the fixed material sphere

Use the oriented round sphere from the exact-part construction and the same three-dimensional reference position $X$. The objective is to recover a physical position from an almost closed field $A=R\,dX$. For scope, $X$ is an immersion with two Hölder-continuous derivatives, and the material rotation fields below have two continuous spatial derivatives with the uniform time regularity used in that construction. The spin-transform formulation is classical; see Kamberov, Pedit and Pinkall, *Bonnet pairs and isothermic surfaces*, [original preprint](https://arxiv.org/abs/dg-ga/9610006). Here the time polynomial belongs to a homogeneous rotation coordinate. Dividing by its squared length produces a rational rotation and does not make the recovered position a polynomial in time.

## 1. Three quadratic numerators and a scalar denominator

Write a nonzero real quaternion as $q=(w,v)$, with $v\in\mathbb R^3$. It acts on physical vectors by $R(q)y=q(0,y)\bar q/|q|^2$, taking the imaginary part. Let $e_1,e_2$ be a local oriented round orthonormal frame, $T_i=dX(e_i)$, and set
$$
 b_i=2(w\partial_i v-v\partial_i w-v\times\partial_i v),\qquad
 n=b_1\times T_2-b_2\times T_1,\qquad d=w^2+v\cdot v.
$$
Then
$$
 *d(R(q)dX)=R(q)n/d.
$$
Indeed the imaginary part of $\bar q\partial_iq$ is $b_i/2$. Differentiating quaternion conjugation by $q/|q|$ gives $R^{-1}\partial_iR(y)=(b_i/d)\times y$. The derivatives of $dX$ cancel in its exterior differential, including the frame-bracket term. Both $n$ and $d$ multiply by the same square if $q$ is multiplied by a nonzero scalar function. The projected position and its relative metric estimates use the norm $|n|/d$. This identity remains regular at rotations of angle $\pi$.

A genuine continuous rotation field on $S^2\times[0,1]$ has a single-valued unit quaternion lift, after choosing one of the two signs at one base point, by the double covering of $SO(3)$ and simple connectivity. This existence concerns the topological field. A fitted list of samples needs its own nonvanishing check and finite rotation replay. A global constant quaternion at initial time fixes its rigid frame.

## 2. Bernstein cells in time

On each physical interval take $q(x,t)=\sum_{i=0}^m q_i(x)B_i^m(t)$, with $t$ normalized to $[0,1]$. An interval keeps its original material field $X$ and its original interval duration in the final family. Let $N(p,q)$ be the symmetric polarization of the quadratic expression $n(q)$, including the derivatives of both arguments, and set $D(p,q)=p\cdot q$. The Bernstein coefficients of $n(q)$ and $d(q)$ at degree $2m$ are respectively
$$
 N_k=\sum_{i+j=k}\frac{\binom mi\binom mj}{\binom{2m}k}N(q_i,q_j),
 \qquad D_k=\sum_{i+j=k}\frac{\binom mi\binom mj}{\binom{2m}k}q_i\cdot q_j .
$$
If $D_k>0$ and $|N_k|\le E D_k$ on the spatial region in question for every $k$, then $d>0$ and $|*dA|\le E$ throughout that entire product region and temporal interval: the Euclidean norm cone is convex. A sometimes stronger denominator lower bound follows directly from the distance of zero to the convex hull of the $q_i$. For example a verified functional $a(x)$ of norm one with all $a\cdot q_i\ge c>0$ gives $d\ge c^2$; the constant functional may depend on the spatial point or region. Subdivision by de Casteljau preserves the exact polynomial before applying either test. A negative individual $D_k$ is inconclusive. For a piecewise temporal representation, continuous endpoint spatial two-jets and uniform control on the pieces give continuity of the family into $C^2$. There is also an explicit stronger construction with two continuous time derivatives taking values in $C^2$. If the actual time interval has duration $h_i$, match the full spatial two-jets of $h_i^{-r}\partial_s^r q_i$ across each interface for $r=0,1,2$, where $s$ is local normalized time, and use the analogous conditions for the true physical-position fields. Uniform spatial two-jet control of these derivatives on each closed piece gives the stated joint temporal regularity. For arbitrary already matched endpoint fields another option is to substitute $s=10u^3-15u^4+6u^5$ on every piece, with $u$ its normalized physical time. Its first two time derivatives vanish at both ends; the physical fields and the rotation then match through time order two in their spatial $C^2$ jets. This increasing clock fixes the interval and the traversed family of shapes and does change the position at a general interior material time. Choose and record the clock once if it is used in a fixed-input refinement. The spatial-and-all-time bounds proved over $0\le s\le1$ continue to hold because the clock is onto.

For a finite coefficient increment $u$, $n(q+u)=n(q)+2N(q,u)+n(u)$ and $d(q+u)=d(q)+2q\cdot u+|u|^2$. A linearized fit can use these differentials. The full quadratic coefficients after the finite step are the ones that bound the actual field. At finitely many spatial quadrature points these time controls give finitely many spatial bounds. A whole-sphere conclusion further requires verified spatial coverage and, for a Galerkin recovered instead of exact primitive, the actual divergence residual from the exact-part theorem.

## 3. A finite rotation target from a material moment

For signed material weights with total mass zero let $h(x)=\sum_j w_j G(x,p_j)$ be the round Green combination in the preceding exact-part theorem. A fixed physical direction $u$ extracts the moment of the exact-part primitive $Y$ as
$$
 u\cdot\sum_jw_jY(p_j)=-\int u\cdot R(q)\,dX(\nabla h)\,dA.
$$
Thus the same finite rotation can balance a real displacement direction with a complete two-column physical fit. At a regular point define $T_i=dX(e_i)$ and two desired physical tangent rows $U_i$. For $\lambda\ge0$, the pointwise objective
$$
 \sum_i U_i\cdot R T_i-\lambda u\cdot R\,dX(\nabla h)
$$
has an actual proper-rotation maximizer. Put $L=\sum_i U_iT_i^{\mathsf T}-\lambda u(dX(\nabla h))^{\mathsf T}$. If $L=U\Sigma V^{\mathsf T}$ with decreasing singular values, one maximizer is $U\operatorname{diag}(1,1,\det(UV^{\mathsf T}))V^{\mathsf T}$. This follows by maximizing $\operatorname{tr}(R^{\mathsf T}L)$ over the two fixed determinant classes of the orthogonal factor after SVD. The Green load is integrable even at its poles; the earlier subtracted local formula gives a regular quadrature for evaluating the resulting moment. A bounded smooth approximation of the load, or a procrustes tie with no smooth maximizing selection, produces a proposal. Neither pointwise maximization nor quaternion fitting asserts that the fitted differential is closed. Its complete curl, reconstructed physical sphere, labeled motion modulo both rigid components, all Grams and both ordered rolling partners are separate checks.

## 4. A sign-independent full-sphere fit about a moving frame

Let $A_i=R_0X_i$, $C=\partial_1A_2-\partial_2A_1$, where $R_0$ is the current globally defined proper spatial frame. The desired frame $R_*$ at an observation can be the oriented polar frame of a **different actual position** at that very material label. In particular one may take the measured nonrigid endpoint trajectory and fit its tangent frame while retaining the same reference metric. At each observation put $S=R_*R_0^T$. For every proper three-dimensional rotation,
$$
P(S)=\tfrac14\begin{pmatrix}
1+\operatorname{tr}S & (\operatorname{ax}S)^T\\
\operatorname{ax}S & S+S^T+(1-\operatorname{tr}S)I
\end{pmatrix},\qquad
\operatorname{ax}S=(S_{32}-S_{23},S_{13}-S_{31},S_{21}-S_{12}).
$$
This is the rank-one orthogonal projector $qq^T$ for either unit quaternion above $S$. Substitution in Rodrigues' formula gives all four blocks, including $\operatorname{tr}S=-1$. Hence it can be assembled directly from true physical tangent frames without any arbitrary sign choices or pointwise divisions by $1+\operatorname{tr}S$.

Choose three global scalar coordinates of a vector field $u(p,\theta)$, affine in a common finite coefficient vector, and define $R=R(1,u)R_0$. The denominator of this relative correction is exactly $1+|u|^2$. Absolute rotations of angle $\pi$ are permitted. Starting with one fixed $R_0$, a single finite correction cannot realize an angle of $\pi$ **relative** to $R_0$. Repeated finite corrections may pass through an absolute half-turn. In a periodic construction the global clock and material fields return together. This local choice introduces no assumption that two arbitrary rotation fields on the whole parameter space are homotopic.

For $d=1+|u|^2$, the sign-independent observation cost is
$$
\|(I-P(S))(1,u)\|^2
=(1-P_{00})-2P_{0v}\cdot u+u^T(I-P_{vv})u
=\frac{d}{8}\|R(1,u)-S\|_F^2.
$$
The final identity follows from $\|Q_1-Q_2\|_F^2=8[1-(q_1\cdot q_2)^2]$ for two proper rotations with unit lifts. The left side is a positive semidefinite quadratic in the affine coefficients for all the observations simultaneously.

The coframe $A$ need not be closed. Differentiating the relative correction and retaining its old material exterior derivative gives the exact numerator
$$
G=d C+2(u_1-u\times u_1)\times A_2-
                   2(u_2-u\times u_2)\times A_1,\qquad
\partial_1(R(1,u)A_2)-\partial_2(R(1,u)A_1)=R(1,u)G/d.
$$
Indeed $(1,-u)\partial_i(1,u)$ has imaginary part $u_i-u\times u_i$, and the original $R_0$ is already included in both $C$ and $A_i$. In local oriented coordinates this is a vector-valued two-form. Its norm on a unit $g$ area parallelogram is $|\det L|\,|G|/d$ for the same oriented whitening $L$ of the two tangents. At $u=0$ the first variation of $G$ in the direction $v$ is $2(v_1\times A_2-v_2\times A_1)$. This gives a positive semidefinite least-squares model when combined with the projector cost above. For any finite correction one must re-evaluate $G/d$, both physical tangents of the projected position, and the actual complete position. The old $C$ term cannot be dropped. An integrable term fitted after a rotation may still have nonzero metric strain.

The position calculation uses the global spatial basis, endpoint choices, and actual Cartesian projection of [the finite rotation-word construction](R940B-three-material-rotation-axes-for-prescribed-first-and-second-spatial-bendings.md). On its changed target the relative rotation is rational in the time harmonics. An equal angular sum of $2N+1$ ordinates may integrate a degree-$2N$ trigonometric squared residual, as in the polynomial construction. It does not in general integrate this rational residual. The spatial implementation fits at one rule, evaluates the unchanged coefficient matrix at a shifted finer angular rule, and records both readings. The resulting position itself still has its specified finite Fourier form and real spatial two-jets; the existing between-time tests on that position therefore use its actual degree.

### Two independent material levels already occur with the first relative harmonic

To see explicitly what a single relative correction can express, choose $R_0=I$ and two smooth scalar material functions $f,g$ with $df\wedge dg\ne0$ on a patch. Take $u=f(1-\cos\theta)e_x+g\sin\theta\,e_y$. Writing $s=\tan(\theta/2)$, use the homogeneous quaternion $(1+s^2,\,2fs^2,\,2gs,\,0)$. Its squared norm is
$$
 (1+4f^2)s^4+(2+4g^2)s^2+1.
$$
For $f$ near $1$ and $g$ near $2$ the two roots in $s^2$ are distinct, negative, and different from $-1$. Their sum and product recover $1+4f^2$ and $2+4g^2$, so their gradients are independent wherever $df,dg$ are independent in this patch. The roots give two distinct conjugate pairs of temporal poles with transverse material level sets.

At any of the four roots, $w=1+s^2\ne0$. The numerator matrix $M$ for quaternion rotation is nonzero there: its trace is $4w^2-(w^2+v\cdot v)=4w^2$. The polynomial identities $M^TM=MM^T=(w^2+v\cdot v)^2I$ imply that its row and column spaces are isotropic for the complex bilinear dot product. Each has dimension at most one in $\mathbb C^3$, since an isotropic subspace is contained in its orthogonal complement. Thus $M$ has rank one, with a nonzero isotropic complex row. Such a row cannot annihilate two independent **real** tangents: it would then be a complex multiple of a nonzero real normal and could not be isotropic. At least one actual coframe row has a genuine pole of each pair. No assumption about an arbitrary fitted position or a complete isometric family follows from this example.

The projective chart above is a choice for changing the coframe, not an assertion that one can globally factor every physical frame into a fixed number of relative Cayley changes about an arbitrary prior frame. For a given smooth periodic $R(p,\theta)$ with $R(p,0)=I$ on $S^2$, the path-lift statement in Section 1 yields a smooth unit lift on $S^2\times[0,2\pi]$. The terminal lift is $+1$ or $-1$, with a sign independent of $p$ by connectedness. For completeness there is an explicit sign-free transport: along time put $P=P(R)$ and solve $\dot q=[\dot P,P]q$, $q(0)=(1,0,0,0)$. The generator is skew and $[\,[\dot P,P],P]=\dot P$, by differentiating $P^2=P$. Uniqueness of the transported projector gives $Pq=q$ and $|q|=1$ at every angle. No transport of the three physical positions is implicit in this four-dimensional identity. The monodromy sign selects periodic or antiperiodic time data if an actual homogeneous lift is fitted separately. A list of independent signs on sampled labels, or an unbounded numerator with unchecked real denominator, does not give this global lift.

