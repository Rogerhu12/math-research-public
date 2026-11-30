# R1070. A global positive moment chart for the clamped nonplanar meridians of R1067, and a computable kernel for its fixed physical clock

This result is about actual spatial changes of the sphere in R1067. It permits arbitrary smooth finite-size changes of the radial tangent on the complement of a finite set of real anchor stations and the two clamp collars, as well as arbitrary positive density changes. It restores *each of the three spatial endpoint coordinates*, the prescribed total length, the initial radial speed at every material radius, both true endpoint jets and sphere periodicity. Existence of this chart does not bound the curvature, or guarantee small mixed and angular errors, for arbitrarily large words. We also give a single disk-polynomial evaluation of the actual physical Poisson measure and its spectral tails. No new inverse spectral donor is introduced.

## The fixed positive clock is computationally explicit

Keep every physical number of R1067. Put \(c=m^2/16,\ z=c(1+\xi)^4\). In R1063's true disk variable the killing potential has the absolutely convergent representation
\[
 V=48c^2\sum_{n\ge0}(n+1)c^{2n}
              (1+\xi)^{4n+3}(1+\bar\xi)^{4n+3}.                      \tag{1}
\]
For \(G=(-\Delta_D)^{-1}\), \(H_k=\xi^k\) for \(k\ge0\), \(H_k=\bar\xi^{-k}\) otherwise, differentiation and the unit boundary give
\[
 G(\xi^p\bar\xi^q)=
 \frac{H_{p-q}-\xi^{p+1}\bar\xi^{q+1}}{4(p+1)(q+1)} .
\]
The unweighted sum of absolute coefficients of (1) is \(v_*<.0402\). The actual Dirichlet solution for boundary Fourier data \(e^{ij\theta}\) is
\(\sum_{h\ge0}(-GV)^h H_j\), converging in coefficient sum with ratio \(<.0201\). The average of this function on the original interior poles \(x_\varphi=-1+2\sqrt{\lambda}e^{i\varphi/2}\), with the same uniform \(d\varphi/\pi\), is the \(j\)-th Fourier moment of \(\bar P_Vd\theta\).

Here the Fourier tail is quantitative too. Let \(\rho_*=\max_\varphi |x_\varphi|=\sqrt{1+4\lambda-2\sqrt{2\lambda}}<.951,\ R=1/\rho_*\). On a monomial coefficient of bidegree \((p,q)\) assign weight \(R^{|p-q-j|}\), holding the input integer \(j\) fixed. \(G\) preserves angular degree and costs at most \(1/2\) in this sum. Multiplication by \(V\) costs at most its absolute coefficient sum evaluated at \((R,R)\), namely \(48c^2(1+R)^6/[1-c^2(1+R)^8]^2<.050\). Evaluation at the source poles costs at most \(\rho_*^{|j|}\) times this weighted norm, since \(p+q\ge|p-q|\ge |j|-|p-q-j|\). Consequently the true killed measure has moments bounded by \(\rho_*^{|j|}/(1-.025)\). The order-\(h\) Neumann remainder at fixed \(j\) has the further factor \(.025^{h+1}\). All constants refer to the finite physical source, including its least separated poles. The series (1) can be truncated by the corresponding geometric tail \(\sum_{n>n_*}(n+1)[c^2(1+R)^8]^n\) with its displayed prefactor. The error of using the finite potential in the inverse is bounded by the resolvent identity on this coefficient space. For all needed angular derivatives of the killed density, the tail after \(|j|\le J\) is bounded by the corresponding constant times \(\sum_{j>J} j^k \rho_*^j\). The actual physical density is the explicit smooth positive factor \(l(\lambda m)/l(w(e^{i\theta}))\) times that density, divided by its integral \(M_0> .915\). Differentiating this factor on the actual compact circle is harmless. Thus neither the physical density derivatives nor its positive lower bound require accepting an empirical density fit.

For an efficient simultaneous calculation, if \(A_{pq}\) evaluates a monomial under the source average after \(h\) applications, first form
\[
 L_{pq}=\frac{A_{p+1,q+1}-A_{(p-q)_+,(q-p)_+}}{4(p+1)(q+1)}.
\]
With \(V_{ij}\) the actual truncated coefficients in (1), the next moment table is \(\sum V_{ij}L_{p+i,q+j}\). Start with \(A_{pq}=\pi^{-1}\int x_\varphi^p\bar x_\varphi^q\,d\varphi\), retaining sufficient upper and right padding for each step. The sums of the successive \(A_{j,0}\) give the moments. The initial moments are ordinary bounded one-dimensional integrals. Their pointwise integrands are explicit trigonometric polynomials in \(\varphi/2\); each monomial moment is, if desired, an exact binomial sum with elementary sine integrals. Positive quadrature avoids cancellation from expanding very large powers. This is integration of the fixed R1067 kernel, not a new choice of target \(g\) at different resolutions.

## The actual reference tangent is never contained in an affine plane

First work at a fixed original physical longitude \(\phi\), in the inner frame, before the increasing radial registration. Write \(x=r-a\), \(e=(\cos\phi,\sin\phi)\), \(e_\perp=(-\sin\phi,\cos\phi)\), \(v=U_x\sin\phi-U_y\cos\phi,\ d=U\cdot e,\ f=\sqrt{1+v^2}\). The genuine unit tangent is
\[
                   T=S(r)(e+ve_z)/f ,
\]
where for this calculation \(S(a)=I\), by one constant frame change. Since \(B\) is even at the cusp and strictly positive, the inverse of \(x=W\int_{-\pi}^{\theta} B\) has \(\theta+\pi=k_0x+O(x^3)\), an odd smooth Taylor expansion, with \(k_0>0\). Thus at the corresponding inner end
\[
              U_x=-Ax^2+O(x^4),\qquad U_y=-Bx^3+O(x^5),
              \qquad A,B>0 .                                        \tag{2}
\]
The second \(B\) in (2) is a scalar Taylor coefficient, not the density.

For \(\sin\phi\ne0\), \(v\) has leading order two with nonzero coefficient; \(d\) has leading order \(j=2\) if \(\cos\phi\ne0\), otherwise \(j=3\). In the basis \(e,e_\perp,e_z\), the three scalar functions
\[
       T\cdot e_z,\qquad T\cdot e-1,\qquad T\cdot e_\perp
\]
have distinct orders \(2,4,j+3\) with nonzero leading coefficients. In detail the first is \(v+\int_a^r v/y\,dy+O(x^{3+2})\) up to terms of higher order than its leading term; the second has leading term \(-v^2/2\) by \(|T|=1\). The last has leading term \(-v\int_a^r d/y\,dy\). To see that the rotating frame produces no competing term, expand \(S\) as ordered integrals of \([U/y]_\times\). The first planar contribution of \(S e\) in the \(e_\perp\) direction is \(-\int_a^r(v/y)(\int_a^y d/z\,dz)dy\), one order higher than the displayed product. Subsequent rotations add higher orders. This also proves the asserted estimates at \(\cos\phi=0\), where the additional zero of \(d\) matters.

For \(\sin\phi=0\), write \(v=v_3x^3+O(x^5),\ d=d_2x^2+O(x^4)\) with \(v_3d_2\ne0\). Now the two planar terms both start at order six. Retaining the true \(1/(a+x)\) gives
\[
 \begin{split}
 T\cdot e_z&=v_3x^3\{1+x/(4a)+O(x^2)\},\\
 T\cdot e-1&=-\tfrac12 v_3^2x^6\{1+x/(2a)+O(x^2)\},\\
 T\cdot e_\perp&=-\,v_3d_2 x^6/(3a)\{1-17x/(28a)+O(x^2)\}.
 \end{split}                                                        \tag{3}
\]
Indeed \(\int d/y=d_2x^3/(3a)-d_2x^4/(4a^2)+O(x^5)\). Besides \(-v\int d/y\), the nested term in \(S e\) above is \(-v_3d_2x^7/(21a^2)\); since \(1/4-1/21=17/84\), this gives the last coefficient in (3). Terms from dividing that planar component by \(f\) occur later. The two order-six factors have unequal nonzero first relative corrections. No nontrivial affine linear relation between the three components of \(T\) can hold on a full inner neighborhood. This is true for all longitudes, including the two directions at which the quartic term disappears.

The representation from (1) also shows that the reference clock is real analytic on every open physical radius: the killed moments have geometric decay, its elementary factor is positive real analytic on the circle, and the cumulative physical clock has nonzero derivative. The actual ODE with analytic coefficients and the increasing analytic arclength registration preserve real analyticity on the interior. A real linear relation with constant right side on *any open radial interval* therefore extends to the whole interior and contradicts (2)–(3). Actual phases only change \(\phi=s-\alpha\), apply a rigid rotation and reparametrize a meridian increasingly. Those operations preserve this affine-span conclusion. They also preserve the two genuine cap traces already proved in R1067.

## Frozen end collars, a uniform finite anchor set, and the full nonlinear chart

Use a normalized auxiliary radius \(y=(r-a)/(b-a)\in[0,1]\) for each *registered reference* ray \((s,\alpha)\) from R1067. Denote its actual position \(F^0(y,s,\alpha)\), unit tangent \(T_0\), and positive speed \(v_0=|\partial_y F^0|\). The last equals the actual initial material speed at \((y,s,0)\). Choose one smooth scalar \(g\in[0,1]\), zero on fixed neighborhoods of the endpoints, strictly positive throughout a connected interior open interval, identically one on a nonempty smaller interval. Let
\[
 L=\int_0^1v_0,\quad M_c=\int_0^1 gv_0,\quad
 d=\frac1{M_c}\int_0^1 gv_0 T_0,\quad d\nu=gv_0\,dy/M_c .
\]
All are functions of the indicated ray when appropriate and \(M_c\) has a positive uniform lower bound. The vector \(d\) is *the remaining displacement divided by the remaining length*. The original clamped contribution \(\int(1-g)v_0 T_0\) is accounted for separately. It need not be zero.

Let \(C=\int(T_0-d)(T_0-d)^t\,d\nu\). Its least eigenvalue is positive on every ray by the full affine-span result on the connected interval where \(g>0\). Joint continuous dependence on the compact circle of labels and the closed phase interval gives a single \(\lambda_0=\min_{s,\alpha}\lambda_{\min}(C)>0\). This is a constant of one actual reference, independent of any downstream word. For each unit \(n\) the scalar \(X=n\cdot(T_0-d)\) has mean zero, variance at least \(\lambda_0\) and minimum at least \(-2\). From \((X-\min X)(\max X-X)\ge0\) it follows that \(\max_{\operatorname{supp}\nu}X\ge\lambda_0/2\). Take a finite mesh of points \(y_j\) in the open set \(g>0\), with every point of its closure within distance \(\delta\) of one of them, where
\[
    \sup_{s,\alpha,\ |y-z|\le\delta}|T_0(y,s,\alpha)-T_0(z,s,\alpha)|
                      <\lambda_0/4 .
\]
This involves no unknown future Fourier tails. The compact convex hull of the *actual* anchor directions then contains the ball of radius \(\lambda_0/4\) about the true target \(d\), for every ray. This follows by testing all supporting planes. The criterion specifies finite anchors by the actual reference covariance and common continuity modulus; it is not a numerical assertion of a large spectral gap or a claim for an arbitrary coarse mesh chosen in advance.

Preserve these anchor directions under the space change. Only the station itself need be fixed, as the continuous positive density gives each of its open neighborhoods positive mass. One may alternatively freeze a small genuine open interval around each station. Let \(V(y,s,\alpha)\) be any smooth vector rotation word zero outside \(g=1\), zero on the anchors, with \(V(y,s,0)=0\), and let \(W(y,s,\alpha)\) be an arbitrary smooth scalar word with \(W(y,s,0)=0\). Both are periodic in \(s\), including at the cut. Define
\[
 T=\exp([V]_\times)T_0,\qquad
 \mathcal H(c)=\log\!\int_0^1 e^{W+c\cdot T}\,d\nu-c\cdot d .
\]
In particular \((1-g)T=(1-g)T_0\) exactly. The Hessian of \(\mathcal H\) is the actual tilted covariance, strictly positive in every Euclidean direction: a zero would make a projection of \(T\) constant on the support, violating the anchor ball. The functional is coercive. For each unit \(n\) there is an anchor with \(n\cdot(T(y_j)-d)\ge\lambda_0/4\). For a fixed finite word family, continuity gives an interval around each of the finitely many interior anchors on which the change of \(T\) is at most \(\lambda_0/8\), uniformly in labels and phases. The minimum of the \(\nu\)-masses of those intervals over all rays and anchors is positive. Calling it \(m_I\), one has
\[
 \mathcal H(c)\ge |c|\lambda_0/8+\log m_I-\|W\|_\infty.
\]
The minimizer is unique and uniformly bounded for that family by comparison with \(\mathcal H(0)\le\|W\|_\infty\). It satisfies the actual three-vector equation \(E_{W+c\cdot T}T=d\). On every such compact family the tilted covariance at the minimizer has a uniform positive least eigenvalue by continuity (bounded \(c\), compact ray parameters and strict positivity as above). Ordinary finite-dimensional implicit differentiation gives the same required angular and time regularity as the inputs; no time differentiability is needed if the smooth words are replaced by strongly continuous paths in their spatial norms. No common lower bound on the tilted covariance is claimed over a sequence of unbounded words with unbounded derivatives.

Now define a physical positive density, an entire cumulative length, and actual Cartesian positions by
\[
 \lambda(y)=v_0(y)\left[1-g(y)+
          \frac{g(y)e^{W(y)+c\cdot T(y)}}{\int e^{W+c\cdot T}\,d\nu}\right],\qquad
 A(y)=\int_0^y\lambda,\qquad
 P(y)=F^0(0,s,\alpha)+\int_0^y \lambda T .
\]
The total \(A(1)\) equals \(L\) exactly, with both original end neighborhoods retained. The terminal Cartesian vector equals \(F^0(1,s,\alpha)\) by the three recovered moments, including the unchanged \((1-g)\) contribution. Near the first clamp \(A(y)=\int_0^y v_0,\ P(y)=F^0(y)\); near the last clamp the identical equalities follow from the two exact terminal totals and backward integration. This pays the entire true clamped neighborhoods, not just four outer samples. To return to the given material radius \(u\in[0,1]\), define \(Y\) by \(A(Y)=\int_0^u v_0\) and set \(F(u,s,\alpha)=P(Y,s,\alpha)\). Its physical radial derivative is \(v_0(u)T(Y,s,\alpha)\); its radial Gram is exactly that of the fixed R1067 initial sphere. Both cap traces and their two-jets agree on true collars. The \(s\) period, full phase continuity and all joins follow from the positive inverse, the uniqueness of \(c\) and the actual registered reference. At \(\alpha=0\) the unique solution has \(c=0,\lambda=v_0,\ Y=u,\ F=F^0\). The initial metric never changes as the two free spatial word types are varied. This construction fixes only the actual values required of \(V\) at the finite anchor stations, not the deformed positions at those stations after primitive integration and material inversion.

For clarity the covariance is also the derivative needed for an actual physical optimization. For a change in downstream words with \(v_0,T_0,d\nu,d\) fixed, put \(p=e^{W+c\cdot T}/\int e^{W+c\cdot T}d\nu\) and \(E_p\) for \(p\,d\nu\). The *full* variation of the multiplier is given by
\[
 \operatorname{Cov}_p(T)\,\delta c
  =-E_p(\delta T)
   -E_p[(T-d)(\delta W+c\cdot\delta T)] .
\]
With \(B=\delta W+\delta c\cdot T+c\cdot\delta T\) this gives
\(\delta\lambda=v_0 g p(B-E_pB)\). At a fixed actual label the primitive changes by
\[
 \delta Y=-\frac{\int_0^Y\delta\lambda}{\lambda(Y)},\qquad
 \delta F=\int_0^Y(\delta\lambda\,T+\lambda\,\delta T)
                   -T(Y)\int_0^Y\delta\lambda .
\]
Angular differentiation in computing the actual circumferential tangent must also differentiate the entire \(v_0,T_0,\nu,d\) and the material inverse whenever they depend on that angle. The radial tangent and this angular tangent determine the remaining two full metric components. The normal tube and pointwise grip outside the unchanged clamped region have to be evaluated on the changed complete surface; preserving the three endpoint moments buys no uniform curvature control for arbitrary words.

The unmodified macro sphere provides an actual zero-word interior point of these equations. For all sufficiently small words in the needed spatial \(C^2\) norms the resulting embeddings retain the *strict* reach, grip, held and reflection-allowed quotient inequalities: for reach apply the compact normal-product argument for any radius strictly between \(.03D_0\) and .47, using \(C^2\) continuity. The other strict inequalities use Hausdorff continuity, and the entire initial sphere is unchanged. This yields an actual open domain of space deformations on the same fixed macroscopic input, with all radial speeds and both full endpoints restored. Solving both remaining metric functions on the entire annulus at the specified tolerance, while retaining the same geometry and refining the same word, remains open. Finite numerical anchor hulls, quadrature residuals, material derivatives and full surface returns must each be reported for a numerical realization.

There is a stronger global distinction for the marked-endpoint conclusions. At every admitted word the first-phase image is exactly the fixed R1067 image and the terminal rigid crown is exactly its prescribed R1067 crown. The point used for the lower bound is a terminal crown point measured against that *entire unchanged initial image*. Consequently all such words have \(D_0<15.63\), open fixed grip diameter greater than 7 and \(\delta_{\rm hold}>3.19\), even when no small-word curvature bound is available. If the resulting maps are embeddings and the changed active images are \(C^{2,1}\) in local tangent graphs away from the four original floor markers, those remain the only points with their respective non-Lipschitz second-derivative Hölder exponents. The marker argument then also gives \(\delta_E>0\). This last assertion does not assign that regularity to arbitrary \(C^2\) words. The full reach estimate outside the proved small neighborhood still requires genuine control of the changed surface.
