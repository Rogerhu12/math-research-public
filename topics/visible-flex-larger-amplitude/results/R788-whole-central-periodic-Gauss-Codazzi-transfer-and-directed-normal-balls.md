# R788. A periodic nonplanar Cauchy ring carried isometrically through all three central lobes

On the complete R781 central cylinder there is a nonconstant continuous family of genuine closed-angular, non-axisymmetric isometric embeddings of its single initial metric. Both end rings and their physical two-jets are actual outputs of the same solution. All ordered central-to-central normal balls of radius $.045$ are empty at every parameter. The proof crosses every sign change and every softened clock join on $0\le x\le1$. The guaranteed parameter is small. The two prescribed R785/R786 heads have not been matched to the output end data, and this theorem makes no claim of a large closed-sphere flex.

## Fixed metric and real incoming Cauchy data

Use conventional angle $\theta=e/.45$, $R=.45$. Let $q=.60w(x)$ and $a=R-Z_0$ be from R781, so the single central metric is $dx^2+a^2d\theta^2$ and $a'=-\sin q$. For geometric estimates extend it for $-.2\le x\le0$ and $1\le x\le1.2$ by the flat cylinder $a=R,q=0$. Only the actual central interval is prescribed as part of the material sphere. On the whole extension $a>.395$, $a\le R$, $\cos q>.825$, $|q'|\le .60/(.073\cdot.94)<8.75$, $|a'/a|<1.44$ and $K=-a''/a=q'\cos q/a$ satisfies $|K|<22.2$.

Start at $x=1$, where the material end circle is a geodesic. Let $T_c=(-\sin\theta,0,\cos\theta)$, $e_Y=(0,1,0)$, $h=\epsilon\cos(2\theta)$ and take any real
$$
 |\epsilon|\le4\cdot10^{-4}\exp(-20).
$$
Set $G=\cos h\,T_c+\sin h\,e_Y$, and form the space curve $\gamma$ with $\gamma_\theta=RG$, transverse mean zero and axial mean $.5$. It closes exactly: $\cos h$ has only angular frequencies divisible by four, while $\sin h$ has zero mean. Its speed is $R$ and its horizontal tangent is a positive multiple of the original circle tangent. If $\epsilon\ne0$ it is nonplanar. Indeed at $\theta$ and $\theta+\pi$ the vertical components of $G$ are identical and the transverse components are opposite. A constant normal perpendicular to every $G$ must have zero vertical component and then be orthogonal to every transverse circle tangent.

Use $G$ as angular tangent, $n=G_\theta/|G_\theta|$ as principal normal, and $E=-G\times n$ as meridian tangent. At zero parameter these are exactly the original central frame: $E=e_Y$ and $n$ is transverse inward at the right rim. Use its curvature $N=\kappa_\gamma>0$ and its signed torsion $T=\tau_\gamma$. The Frenet equations are already the required two angular equations at $a'=0$: $G_\theta=aNn$, $n_\theta=-aTE-aNG$. Thus periodicity of a candidate form alone is never substituted for closure of the material space curve.

## No singular division on the whole central interval

For an isometric immersion write its orthonormal-frame second form as $(L,T,N)$ in axes $(\partial_x,a^{-1}\partial_\theta)$. Use $p=T/N,\ B=1/N$, $b=a'/a$, and obtain from Gauss–Codazzi
$$
 \begin{aligned}
 p_x &=a^{-1}(p p_\theta+K B B_\theta)-b p(1+p^2+K B^2),\\
 B_x &=a^{-1}(p B_\theta-B p_\theta)-b(p^2-1+K B^2)B.
 \end{aligned}
$$
Then $T=p/B$, $N=1/B$, $L=p^2/B+KB$. In the original frame $N_0=\cos q/a$, $T_0=0$, $L_0=q'$, $B_0=a/\cos q$. The coefficients are independent of $\theta$. In particular the finite axial regularity at the original clock joins does not shrink an angular analyticity radius.

Put $c=9/4$, $s=a\cos q/R$, $d=c\cos^3q/a$, $P=sp$, $D=d(B-B_0)$, and write $b_1=B-B_0$. The linear terms without angular derivatives vanish in these variables. Indeed $(\log\cos q)'=bK B_0^2$, $s'/s=b+bKB_0^2$ and $d'/d=3bKB_0^2-b$. The principal matrix acting on $(P_\theta,D_\theta)$ is
$$
 {1\over a}\begin{pmatrix}p&KBs/d\\-Bd/s&p\end{pmatrix},
$$
and the remaining terms are exactly
$$
 -bP[p^2+K(2 B_0b_1+b_1^2)],\qquad
 -bd[p^2(B_0+b_1)+K(3B_0 b_1^2+b_1^3)] .
$$
These identities preserve both curvature signs and the sign of the true torsion.

Use the periodic Wiener norm $\|u\|_\rho=\sum_j|\widehat u_j|e^{\rho|j|}$ and $\delta=\|P\|_\rho+\|D\|_\rho$. Its algebra norm is submultiplicative, and the derivative in $\rho$ equals the norm with one angular derivative. When $\delta\le1/128$, use $s>.72$, $2.8<d<5.70$, $B_0<.546$. The maximum column sum of Wiener norms of the principal matrix is less than $6.75$. To check the large-looking entries before adding $b_1$, they simplify to
$$
 |K|B_0s/(ad)=|q'|a/(cR\cos^2q)<5.72,\qquad
 B_0d/(as)=cR\cos q/a^2<6.50 .
$$
Replacing $B_0$ by $B$ adds a factor below $1+.0071$, and the diagonal costs at most $\delta/(.72\cdot.395)<.028$. The sum of the two nondifferential norms is less than $45\delta^2$. Direct upper bounds after division by $\delta^2$ are
$$
 1.44[\delta/.72^2+22.2(2(.546)/2.8+\delta/2.8^2)]<12.6,
$$
$$
 1.44[5.70(.546+\delta/2.8)/.72^2+22.2(3(.546)/2.8+\delta/2.8^2)]<28.
$$
All estimates hold also for complex angular Fourier coefficients.

The incoming norm is explicit. Let $u=|\epsilon|e^{20}\le.0004$, $H=\cos^2h+(h')^2$. In the transverse rotating frame the Frenet formulas reduce to
$$
 p=-{\cos^2h\sin h+\cos h\,h''+2(h')^2\sin h\over H^{3/2}},
 \qquad B=R/\sqrt H.
$$
For the sign one can use $\det(G,G_\theta,G_{\theta\theta})$ with the world order $(X,Y,Z)$; the frame $(G,-n_{\rm radial},-\sin h\,T_c+\cos h\,e_Y)$ has determinant $-1$. At $\rho=10$, $\|h\|=u,\|h'\|=2u,\|h''\|=4u$; $\|H-1\|=\|(h')^2-\sin^2h\|<5.01u^2$. The binomial and sine/cosine power series give $\|p\|<5.01u$ and $\|H^{-1/2}-1\|\le3u^2$ (the non-strict bound applies also at zero). At $x=1$, $P=p$, $D=c(H^{-1/2}-1)$, so $\delta(1)<.00201$.

Run the equations towards either side of $x=1$ with $\tau=|1-x|$ and $\rho=10-6.75\tau$. The derivative loss is absorbed exactly by the decreasing angular weight, in either axial direction. The upper right derivative of $\delta$ is thus at most $45\delta^2$ for as long as $\delta\le1/128$. Even using $\tau\le1.4$ gives $\delta<.00231$ and $\rho\ge.55$. Continuation closes the bootstrap. For an existence proof apply the estimates to the symmetric Fourier truncations $|j|\le n$, projecting all polynomial products to these modes. Each finite system exists across the full interval by its bound. The uniform strip estimate gives uniform angular tails and bounds on all angular derivatives on smaller strips. Its equation gives equicontinuity in $x$. Extract a convergent subsequence, pass to the products and then to the equation, with the original periodic Cauchy data. Uniqueness holds in a slightly smaller strip: apply the same moving-weight estimate to a difference with initial radius $9.9$ and loss $6.8$, and bound the additional coefficient-difference times angular derivative of one solution by the remaining strip gap of at least $.1$. Gronwall gives zero. The argument applies to complex $\epsilon$ on its disk using the convergent initial power series. Uniform convergence on compact parameter subdisks and uniqueness give holomorphic dependence there. For a jointly smooth closed parameter range one may take $\epsilon(t)=.0003e^{-20}\sin^2t$, $0\le t\le\pi/2$.

In particular $\|p\|_\infty<.00321$, $\|B-B_0\|_\infty<.000826$, $N>1.82$, $N<2.54$, $|T|<.0082$, and $|L-L_0|<.0185$ everywhere. No singular point of the spatial initial-value formulation occurs. All principal curvature magnitudes are less than $8.9$ on the true cylinder and its auxiliary collars.

## Transfer both closed traces, including their normals and two-jets

Integrate the actual three-vector equations
$$
 E_x=Ln,\quad G_x=Tn,\quad n_x=-LE-TG,\quad F_x=E
$$
with $(F,E,G,n)=(\gamma,E,G,n)$ from the right ring. These are pointwise axial ODEs in a skew-symmetric connection. Unique periodic solutions of the same initial-value equations at $\theta$ and $\theta+2\pi$ agree, including $F$. The angular equations $E_\theta=a'G+aTn$, $G_\theta=-a'E+aNn$, $n_\theta=-aTE-aNG$ propagate by the proved Gauss–Codazzi identities from their verified initial trace. Integrating $F_x$ gives $F_\theta=aG$, so the original three metric entries hold on every material point. Thus there is no independent missed translational or rotational monodromy.

At the left rim take $F,E,G,n,L,T,N$ as returned by this transfer at $x=0$. Both rims have $a=R$, $a'=0$. In angle coordinates their actual material jet is
$$
 (F,\ aG,\ E,\ a^2Nn,\ aTn,\ Ln)
$$
in the order position, angular tangent, axial tangent, angular second derivative, mixed derivative, axial second derivative. Divide the angular slots by $R$ for each occurrence of an $e$ derivative. More generally $F_{\theta\theta}=-aa'E+a^2Nn$ and $F_{\theta x}=a'G+aTn$. This leaves one incoming closed space curve to choose and returns both the other ring and its normal-plane data. They cannot be independently specified without solving a further boundary-value problem. The constructed incoming ring is not planar at positive parameter; neither a circular cap pose nor an arbitrary rigid head can be imposed on it.

## Embeddedness and all directed central normal balls

Uniformly in real $\theta$ compare the two frame ODEs with the original surface $F_0$. The initial frame difference is $<10^{-9}$ in operator norm by the explicit Frenet formulas ($|\epsilon|<10^{-12}$). Orthogonal transport and Duhamel's formula bound the frame difference by this initial discrepancy plus $\int\sqrt{(L-L_0)^2+T^2}\,dx<.025$ on the entire actual and auxiliary domain, since $\tau\le1.2$. Write $F_0=(a n_{\rm radial},A_0)$ in transverse and axial components. The initial zero-mean integrations for the right ring differ by at most $2\pi R \sup|G-T_c|<10^{-9}$ in position. A second integration gives $|F-F_0|<.032$. In particular the true boundary circles are small perturbations in this theorem; these estimates do not pay a $.2D$ motion.

For $|z|\le.045$ put $F^z=F+zn$. Its transverse radius exceeds $.395-.032-.045>.318$. Its world polar angle is denoted by $\vartheta$. The current transverse radial direction differs from the reference radial direction by less than $.21$ in Euclidean norm (the angle is at most $\arcsin(.077/.395)$). Thus the physical normal has radial component $<-.58$: the original normal is $(-\cos q\,n_{\rm radial},-\sin q)$ and the frames differ by $<.025$. Similarly the angular component of $G$ in the current polar frame is $>.76$. The offset tangents are
$$
 F^z_x=(1-zL)E-zTG,\qquad
 F^z_\theta=a[(1-zN)G-zTE].
$$
Consequently $\vartheta_\theta>0$; its degree on each $x$ circle is one by transverse closeness to the original centered circle. Write $\theta=\theta(x,\vartheta,z)$ as a single periodic inverse. Along fixed $\vartheta$ the axial height is strictly increasing in $x$. Indeed the Jacobian of $(Y^z,\vartheta)$ with respect to $(x,\theta)$ has the sign of its nonzero initial value and magnitude $a|\det(I-z\,II)|\,|n\cdot e_{\rm radial}|/|F^z_{\rm transverse}|$. The choice $|z|\le.045$ and the above curvature bound keep the determinant positive. This proves each layer is embedded on the extended cylinder and at $z=0$ gives the desired embeddedness of the actual cylinder.

At the actual rims and both auxiliary endpoints one has $q=0$. At each of these four $x$ stations, $|Y^z-Y_0(x)|<.032+.045(.025)<.034$ for all angles. The extrema of height at each fixed polar angle occur at the endpoints by monotonicity. The original auxiliary extensions each have axial length $.2$. Thus every height and polar angle attained on any actual central offset is also attained in the interior of *every* extended offset for $|z|\le.045$, with a margin greater than $.13$ from either extended axial boundary. There is no disconnected $z$ domain at a material end. At fixed $(Y,\vartheta)$ the derivative of the transverse radius with respect to $z$ is $1/(n\cdot e_{\rm radial})<0$, found by eliminating the two tangent directions and using $n\cdot\partial_z F^z=1$. Distinct layers cannot hit each other at any point of a central offset.

Finally, if a central point were strictly inside the ball centered at $F(p)+zn(p)$ of radius $|z|\le.045$ at another central point $p$, minimize its distance to the ball center on the full compact extended annulus. Its axial boundary cannot minimize by the preceding $>.13$ separation. A minimizing interior point of distance smaller than $|z|$ places the same center on a second signed normal layer. This contradicts strict radial ordering at that center. Continuity includes the limiting radii. The claim pays all ordered central pairs on the actual annulus, without importing any cap normal estimate.

The zero-parameter boundary components are both planar circles. At nonzero parameter the right boundary is nonplanar. A Euclidean congruence of these compact embedded annuli maps topological boundary to boundary, so the family has genuinely noncongruent central images. This statement and the proved $.045$ central ball bound do not extend by themselves across the two unconstructed rolled-cap continuations.
