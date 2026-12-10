# An actual reversible Cauchy chart at a moving rim

Use $s\in{\mathbb R}/2\pi{\mathbb Z}$ and signed inward distance $v$. The fixed metric near the proposed joint is $dv^2+A(s,v)^2ds^2$, $A>0$, $A(s,0)=1$. A smooth hyperbolic example throughout is $A=\cosh(\mu v)$, $\mu>0$. At $v=0$ write $T=X_s,\ c=X_v,\ n=T\times c$. In these coordinates the second form is $L\,ds^2+2M\,ds\,dv+N\,dv^2$. All functions and frame coordinates refer to the material parameter $s$. The joint may move with the deformation parameter.

## The two directions of genuine Cauchy evolution

Suppose $K=-A_{vv}/A<0,\ L>\ell>0$. Set $N=(K A^2+M^2)/L$. Gauss–Codazzi becomes
$$
 L_v=M_s+(A_v/A)L-(A_s/A)M+A A_vN,\qquad
 M_v=N_s-(A_v/A)M.                                      \tag{1}
$$
Indeed $\Gamma^s_{ss}=A_s/A,\ \Gamma^v_{ss}=-AA_v,\ \Gamma^s_{sv}=A_v/A$; substitution in $\nabla_v II_{ss}=\nabla_s II_{vs}$, $\nabla_v II_{sv}=\nabla_s II_{vv}$ gives (1). The matrix on the right multiplying $\partial_s(L,M)$ has rows $(0,1),(-N/L,2M/L)$. Its eigenvalues $(M\pm A\sqrt{-K})/L$ are real, separated on compact bounded sets with $K$ bounded strictly below zero, and have right eigenvectors $(1,\lambda_\pm)$. Their inverse eigenvector matrix supplies a smooth positive symmetrizer. The usual one-dimensional quasilinear symmetric hyperbolic Cauchy theorem applies to $v$ and $-v$. In particular on a sufficiently short closed subcylinder it gives a common existence width for a bounded $H^m$ ball with fixed margins in the inequalities above, $m\ge4$, and continuous dependence in $H^m$. Smooth finite-parameter families of smooth data yield smooth finite-parameter solutions on a smaller common width by differentiated energy estimates. This last assertion permits derivative loss in claims of differentiability on Sobolev spaces.

Denote by $E_{a,b}$ the actual trace map from slice $a$ to slice $b$ on its domain of such classical solutions. Uniqueness on each overlapping interval gives $E_{b,a}E_{a,b}=1$ and $E_{a,b}E_{b,a}=1$ on the respective images. These equations compare the *same prescribed $A$* on the entire interval. They do not require analytic traces or formal summation. For each launched strip the full Euclidean moving-frame and position equations on the universal cover have flat connection by (1). The deck action is an ambient rigid monodromy, determined on the initial slice by its Darboux integration. If the initial curve and frame close, this monodromy is identity everywhere, by uniqueness of frame and position with one basepoint value. Thus $E$ transports the subset of physically closed traces both ways. If an initial closed curve is embedded, compactness and its transverse $c$ give an embedded strip at sufficiently short common width for a sufficiently small neighbourhood of the data, by the tubular neighbourhood theorem.

## A real half-turn at the moving curve

Assume the metric collar is invariant under $J(s,v)=(-s,-v)$, or that the second half is endowed with the pullback metric by $J$ and has the same closed first and second metric jets along the seam as required for the chosen smooth fixed metric. In the symmetric case $A(-s,-v)=A(s,v)$. In either case assume $k_g=-A_v(s,0)$ is odd and $K(s,0)$ is even. For the usual reflected copy with one parameter-dependent *proper* Euclidean rigid motion $Q$ the two exact seam conditions are
$$
                 L(s)=L(-s),\qquad M(s)=M(-s).              \tag{2}
$$
Here and below $L$ stays positive. In particular $N$ is even by Gauss. For smooth examples take the symmetric metric above.

For necessity differentiate $X(s,v)=QX(-s,-v)$ at the joint. Both tangent vectors change sign, hence the oriented normal is carried to the same oriented normal; each of the three entries of the second form is even. For sufficiency consider the Darboux system on the rim,
$$
 T'=k_g c+Ln,\qquad c'=-k_gT+Mn,\qquad
 n'=-LT-Mc,\qquad \gamma'=T .
$$
The triple $(-T(-s),-c(-s),n(-s))$ solves precisely the same equations. At $s=0$ the frame triples differ by rotation by $\pi$ about $n(0)$. Choose $Q$ as that rotation about the actual line $\gamma(0)+{\mathbb R}n(0)$. Frame and position uniqueness gives the required identities on the entire closed rim. The second derivatives along and across the material seam follow from the identical metric Christoffel terms and all three matched scalar entries. This constructs a true $C^2$ joint of the mirror copy; for smooth symmetric metrics and smooth Cauchy traces, (1) also gives the smooth continuation by uniqueness. In particular there is no extra rigid displacement to tune separately at $s=\pi$ for an already periodically closed physical trace. Moving $Q$ with the family is allowed, since it is attached to the moving rim.

Consequently the local seam-closure locus on any other noncharacteristic slice $a$ for this joint is exactly
$$
 \{u:\ u\text{ is a closed physical trace and }\
       \Pi_{\rm odd}(E_{a,0}u)_L=
       \Pi_{\rm odd}(E_{a,0}u)_M=0\}.                       \tag{3}
$$
The second odd row is a mixed second fundamental form entry; matching only the space curve or only its normal curvature does not control it.

## An infinite-dimensional chart of actual nonplanar moving rims

For the geodesic waist $A=\cosh(\mu v)$ take $T(0)=e_x,\ c(0)=e_y,\ n(0)=e_z,\ \gamma(0)=0$. Use smooth functions $L,M$ on $[0,\pi]$ with even extensions across both endpoints and $L>0$. Integrate the Darboux system on the half circle. In a neighbourhood of the data $L=1,M=0$, the resulting mirror curve and its frame close if and only if
$$
 \Pi_{xy}n(\pi)=0,\qquad \Pi_{xy}\gamma(\pi)=0.            \tag{4}
$$
The neighbourhood fixes the choice $n(\pi)$ near $-e_z$. At the far fixed parameter of the half-turn, (4) places the second point on its axis and its normal along it, so the required frame and position agree there. Reflection then supplies the remaining half. All derivatives glue since the coefficients are smooth even extensions and the ODE is unique. Conversely a periodic closed rim with this symmetry has (4).

At the reference $T=(\cos s,0,\sin s),\ c=e_y,\ n=(-\sin s,0,\cos s)$. The first variation of the frame has generator $\Omega(s)=\int_0^s(\delta M(t)T(t)-\delta L(t)c(t))\,dt$; for instance $\delta T=\Omega\times T$. Its four endpoint outputs are
$$
\begin{split}
 \delta n_x(\pi)&=\int_0^\pi\delta L,&
 \delta\gamma_x(\pi)&=-\int_0^\pi(1+\cos t)\delta L(t)\,dt,\\
 \delta n_y(\pi)&=\int_0^\pi\cos t\,\delta M(t)\,dt,&
 \delta\gamma_y(\pi)&=-\int_0^\pi(1+\cos t)\delta M(t)\,dt .
\end{split}                                                  \tag{5}
$$
For each input separately choose two compactly supported smooth bump functions of integral one with disjoint supports and distinct cosine moments. The four controls give a nonsingular $4\times4$ derivative in (5). The ordinary finite-dimensional implicit function theorem solves the four controls for any sufficiently small finite-dimensional smooth general choice of the remaining data (and the bounded Banach-space parameter version gives local charts in each $C^m$). In particular take a nonzero $\delta M$ supported away from both $M$ controls, so the corrected $M$ stays nonzero there for small nonzero parameter. Since the rim is geodesic, $L>0$ and its signed space torsion equals $M$, proving genuinely nonplanar examples; $L$ and $M$ both remain even. The entire resulting family has the *same* prescribed $A$. Its two sides really solve (1), embed at common positive short width and match by (2). This is a local family of moving joints. Its other rims are free. Requiring localization along a different fixed curve is the additional full functional condition (3) on its prescribed outgoing trace.

## What free data can and cannot control at first order

Equations (4) cost four real controls in the space of even data when designing the moving curve from its waist. They do not buy (3) for the output of a preconstructed stationary collar. A single fixed metric choice must map the *whole* interval of prescribed input data into (2). For an input curve $u(d)$, differentiating (3) in $d$ gives two entire odd angular functions for $E'_{a,0}(u(d))u'(d)$ at each parameter, in addition to a common reference closure. The positivity and width guard on $L$ is essential; (1) cannot be used in these variables across a characteristic fixed seam with $L=0$.
