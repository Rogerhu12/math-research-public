# R884. A full marked transfer of the R877 cone, with a noncircular embedded input and both normal balls

The material is the one recorded as R877-a1over25-w6over25-fixed-two-angle-shoulder-v1. On the segment from \(s_0=.43+B\) back to \(.43\) the fixed metric is \(ds^2+D(s)^2d\phi^2\), \(D=D_0+U(s-s_0)\), \(U=-3/4\). R877 and R878 give \(.867<D_0<.972\), \(0<B<1.49\). For the upper bound one may use \(D(.43)<1.69+.15(1.95)\) and \(B=(D(.43)-D_0)/.75\). The intrinsic coordinate \(\phi\) is periodic modulo \(2\pi\). No observer may silently change this zero. A nonrotational curve at the R881 point \(U=1\) is on a different material circle. Transport across its intervening positive-curvature component is a separate boundary problem.

## 1. Exact full-width development

Give a genuine smooth periodic marked circle \(\Gamma(\alpha)\), \(\Gamma'=D_0T\), a unit transverse tangent \(P\perp T\), and \(N=P\times T\). With primes referring to this same material angle the compatibility conditions are
\[
 T'=-UP+cN,\qquad P'=UT+qN,\qquad N'=-qP-cT .
\]
Assume \(c\ne0\), put \(w=-q/c\) and \(V=P+wT\). Thus \(V'=-UwP+(U+w')T\). In the flat development put \(\epsilon=\operatorname{sign}U,\ r=D/|U|,\ r_0=D_0/|U|,\ \eta=|U|\phi\). From the initial point of polar angle \(|U|\alpha\), follow the straight vector \(\epsilon e_r+w e_\eta\) for signed time \(\lambda\). At the requested radius set
\[
 L=(1+w^2)r^2-w^2r_0^2,\quad
 \lambda=\epsilon\,\frac{r^2-r_0^2}{r_0+\sqrt L},\quad
 \Phi=\alpha+|U|^{-1}\arg(r_0+\epsilon\lambda+iw\lambda).
\]
This is the branch continuous from \(\lambda=0\). The radius is at least \(r_0\) throughout the actual backward transfer. Consequently \(L\ge r_0^2,\ r_0+\epsilon\lambda>0,\ |\lambda|\le B\). The last inequality follows because \(d r/d|\lambda|\ge1\) for this branch. Write
\[
 H=D_0+U(1+w^2)\lambda,\qquad C=H+\lambda w'.
\]
The Jacobian in the initial orthonormal radial and tangential basis is \(C\). At fixed \(\alpha\), \(s_\lambda=H/D\). The material area form gives \(\Phi_\alpha|_s=C/H\). In particular \(H\ge D_0\). A uniform positive lower bound for \(C/H\) makes every \(\Phi\) a degree-one diffeomorphism of the original circle since its lift increases by exactly \(2\pi\) per period. Inverting on that lift defines
\[
 F(s,\phi)=\Gamma(\alpha)+\lambda V(\alpha),\qquad \Phi(s,\alpha)=\phi .
\]
For the opposite radial direction the discriminant, chosen turning branch and \(H,C\) must be checked on the entire interval. At a focus no smooth inverse follows. A failed interval and its data remain part of an actual transfer.

At fixed \((\lambda,\alpha)\) the differential has columns \(P+wT,-\lambda UwP+[D_0+\lambda(U+w')]T\). They are the same coefficients as those of the plane development in its initial frame. This proves all three metric identities throughout the material cylinder. The normal stays \(N(\alpha)\). Put \(\delta=|U|(\phi-\alpha)\). The cylinder derivatives and the only possibly nonzero principal curvature are
\[
 \begin{aligned}
 F_s&=\cos\delta\,P+\epsilon\sin\delta\,T,&
 F_\phi&=D(-\epsilon\sin\delta\,P+\cos\delta\,T),\\
 \alpha_s&=(\epsilon\sin\delta-w\cos\delta)/C,&
 \alpha_\phi&=D(\cos\delta+\epsilon w\sin\delta)/C,\\
 b_{ij}&=c C\alpha_i\alpha_j,&
 \kappa&=c(1+w^2)/C.
 \end{aligned}
\]
Indeed \(b_{\alpha\alpha}=c C\) at fixed \(\lambda\), and both ruling coefficients vanish. Thus \(F_{ss}=b_{ss}N,\ F_{s\phi}=(U/D)F_\phi+b_{s\phi}N,\ F_{\phi\phi}=-DUF_s+b_{\phi\phi}N\). These are the complete marked second traces at both ends, in the same increasing \(s\) convention. The formulas also apply over every cut inside the cone. Orientation changes in a donor must be applied to its transverse and mixed terms.

## 2. An explicit finite-amplitude periodic datum at the real outer cut

For every \(|a|\le1/25\) set \(\theta=\alpha+\pi/2+(a/2)\sin2\alpha,\ k=1+a\cos2\alpha,\ T=(\cos\theta,\sin\theta,0),\ n=(-\sin\theta,\cos\theta,0),\ b=e_z\).
The unique centered primitive \(\Gamma'=D_0T\) closes since \(T(\alpha+\pi)=-T(\alpha)\); its height is the actual reflected cut height \(Z_c\) in R878 §5. With \(\sigma=-1\), define
\[
 c_0=(k^2-U^2)^{1/2},\quad P=(-U n+\sigma c_0 b)/k,\quad
 N=(\sigma c_0 n+Ub)/k,\quad
 c=\sigma c_0,\quad q=\sigma U k'/(k c_0).
\]
Direct differentiation proves the three frame equations and \(w=-Uk'/f(k)\) with \(f(k)=k(k^2-U^2)\). At \(a=0\) these are the reflected rotational data, with \(P_z<0\). At nonzero \(a\), the boundary curvature \(k/D_0\) is nonconstant. No Euclidean motion can match this curve to the circular trace of the original reflected exterior at this cut. With that exterior and the original material marking held fixed the magnitudes of the second angular traces alone differ by \(D_0|a|\) at \(\alpha=0\). A new compatible exterior is required.

For completeness the uniform bounds on the two initial quantities that drive focusing are
\[
 |w|<.176,\qquad |w'|<.35 .
\]
It suffices to check \(a\ge0\) by shifting the angle. Write \(x=\cos2\alpha\). Up to the factor \(4Ua\), \(w'\) is \(G=x/f+a(1-x^2)f'/f^2\). Write \(R=f'/f=1/k+2k/(k^2-U^2)>0\), decreasing for \(k>|U|\). Its derivative obeys \(fG'=1-3axR+a^2(1-x^2)(f''/f-2R^2)\). If \(ax\ge0\), \(R\le R(1)=39/7\) and \(fG'\ge1-.12(39/7)-.0032(39/7)^2>.23\). For \(ax<0\) use \(R\le R(.96)<6.40\) to obtain \(fG'>.86\). Its largest absolute value is at an endpoint. The two bounds follow from \(2|U|a/f(.96)\) and \(4|U|a/f(.96)\). On the true cone \(C\ge D_0+(.75-.35)|\lambda|\), \(C/H\ge 1-.35B/D_0>.39\), and \(|\kappa|<.86\).

## 3. Global embedding and all ordered normal balls within the cone

The following proof covers distinct points arbitrarily close together, on different rulings, and on opposite end circles. It also gives a larger open continuation of the same surface solely to control chords near the ends. The transverse height is \(P_z=\sigma c_0/k\), with \(.62<|P_z|<.70\). On a horizontal plane of height \(z\) take \(\lambda=(z-Z_c)/P_z\) for all initial angles. At fixed height the horizontal derivative is exactly \(C T\): subtract the vertical component from \(F_\alpha\) by adding \(\lambda Uw F_\lambda\). On all planes
\[
 Z_c-.24\ \le z\le Z_c+.70 B+.24
\]
we have \(C>.43\). Indeed for \(\lambda\le0\) one has \(C\ge D_0\) and for \(\lambda>0\) use \(\lambda<.24/.62\) and \(C\ge .867-\lambda[.75(1+.176^2)+.35]\). Each section is a regular closed plane oval, with strictly increasing tangent angle of total turn \(2\pi\), so it bounds a strictly convex disk. For example, each linear support functional has precisely one maximum and one minimum on this section by its derivative \(C T\). Its support in the outward normal direction \(-n\), which is independent of \(z\), increases with height at the rate \(U/(\sigma c_0)>.75/.721>1.04\). All section boundaries are therefore strictly nested. The surface on this larger slab is a single graph over the planar region between its end ovals. The smaller material cone lies in this graph. This proves embedding.

The graph satisfies \(|\nabla g|=c_0/|U|<.962\) and \(\max|\kappa|<.721(1+.176^2)/.43<1.74\) on the larger slab. The graph second form yields \(\|D^2g\|\le1.74(1+.962^2)^{3/2}<4.7\). All projections of the physical cone have planar distance greater than \(.24(1.04)>.249\) to either boundary of the larger annular graph. This follows from the support increase in *every* direction, equivalently inclusion of each shorter-height disk plus a Euclidean disk of that radius in the longer-height disk. Let \(X,Y\) be any two physical cone points. For \(|X-Y|\le2\tau,\ 0<\tau\le.12\), the entire straight segment of their projections stays in the larger graph. Taylor's formula at either endpoint gives
\[
 2\tau |N_X\cdot(Y-X)|\le4.7\tau |Y-X|^2 .
\]
For \(|Y-X|>2\tau\) strict clearance follows by Cauchy–Schwarz. Both signs and both ordered normal centers thus clear all other points of the cone for every such \(\tau\). This includes \(.068\) and includes \(.03D_{\rm whole}\) if the independently verified whole-image diameter is at most 4. It does not test points of the two bridges, both caps or the stationary closure against these balls.

## 4. Finite measurements, endpoint ports and remaining obligations

An endpoint consists of the material identity, \(s\) and full unshifted periodic angle labels, world frame and six marked position traces, plus the genuine first derivatives of \(q,c\) for the no-focus test. The incoming and outgoing maps retain \(\alpha,\lambda,C,H,\Phi_\alpha\), inverse errors and orientation. On the outgoing cut one can form its own \(c,q\) from the actual second traces as \(c=N\cdot F_{\phi\phi}/D,\ q=N\cdot F_{s\phi}\). Their angle derivatives must come from the actual differentiable trace or an independently enclosed derivative. An arbitrary array, or an R881 candidate still at \(U=1\), gives no evidence that such a Cauchy trace has reached either end of this cone. At a fixed-material parameter variation of the shape, \(\dot\alpha=-\dot\Phi|_\alpha/(\Phi_\alpha|_s)\). With \(r,r_0\) fixed, \(\dot\lambda|_\alpha=-w\lambda^2\dot w/[\epsilon(r_0+\epsilon\lambda)+w^2\lambda]\); all quantities on the right concern the same initial marker. This permits actual old and new controls to be propagated without freezing the inverse. If either material endpoint or the metric changes, the corresponding \(r,r_0,D,U\) derivatives must be included as well.

For a finite representation, the source evaluates the literal initial Cartesian primitive and its first two angle derivatives, and differentiates the full composition \(\Gamma+\lambda(P+wT)\). A smooth Cartesian angle interpolation of incoming data generally has nonzero frame or Gram error and cannot inherit the analytic identities. For the explicit seed the zero-mean primitive can be evaluated by expanding \(\exp[(a/4)(e^{2i\alpha}-e^{-2i\alpha})]\). Each term after multiplying by \(ie^{i\alpha}\) has odd frequency, so integration by division by its signed frequency is exact. Truncating the exponential at total degree \(M\) changes the centered position by at most \(D_0 e^{|a|/2}(|a|/2)^{M+1}/(M+1)!\). For derivatives of orders one and two the omitted series is bounded termwise using weight \(1\) and \(2j+1\), respectively, on degree \(j>M\). The finite position, all three observed Grams and the six end differences are retained separately from truth about the ideal analytic field.

To attach either full neighboring patch, compare endpoints at the same material coordinates from both sides and all six traces. The datum at \(s_c\) in §2 for \(a\ne0\) fails the existing round cap seam. The inner positive bridge must be newly solved to hit the other end. A whole-shell consumer still owes the actual diameter, both signs and both orders of the cone/other-patch pairs, the pairs between all remaining patches, all required phases, and the original whole-image and grasp criteria. A cone self certificate or an arbitrary rigid registration at a single seam cannot establish these facts.

## 5. A registered single Cartesian position on both shoulders

There is an explicit full-shell trial on each of the two genuine R879 warm fields \(Y_q(t,\phi)\), or on a further actually retained R879 field with its own identity. Take \(d=.05\). On \([.43-d,.43]\) let \(\chi\) rise from zero to one by \(10x^3-15x^4+6x^5\) in the normalized arclength coordinate. On \([s_c,s_c+d]\) use its reverse. It equals one on the whole cone and vanishes elsewhere. Continue the *same auxiliary* \(F_a\) of §1 over these two short windows. On the right extension \(r\ge r_0-.05\), so the discriminant is at least \((r_0-.05)^2-.176^2[r_0^2-(r_0-.05)^2]>0\), using the recorded range for \(D_0\). The radial branch then has \(|\lambda|<.051\) there, by its stable formula, and \(C\ge.867-.051[.75(1+.176^2)+.35]>.80\). On the left the outward radial branch remains regular. This auxiliary linear radius on the windows does not replace either true R877 bridge radius.

Use the single position
\[
 X_{q,a,b}=Y_q+b\chi(s(t))\,[F_a(s(t),\phi)-Y_q].
\]
The R879 true speed is constant throughout the portion of its middle affine clock containing these supports. This follows from its zero-weight polynomial on the third clock span and is checked by enclosing both cutoffs between the original cumulative endpoints. An implementation specifies one finite affine clock by the actual two stored center coefficients and retains the original enclosures. All first and second jets come from differentiating this one composition. Its regularity at a join only needs the two endpoint derivatives of \(\chi\) to vanish. On every hard collar the original field is identical. Inside the true cone at \(b=1\) the mathematical construction of §§1–3 applies to the analytic input; the stored finite primitive, finite clock and floating inverse are observed on their own terms. A nonzero \(a\) up to .04 specifies the shape of one trial. It supplies no whole-image displacement criterion.

The old fixed-world directions are \((1-b\chi)\partial_qY_q\), the amplitude column is \(b\chi\,\partial_aF_a\), and the insertion column is \(\chi(F_a-Y_q)\); all spatial derivatives obey the same product rule. At \(b=0\) the complete old true position, old columns and any available old observation with identical labels, rows, normalization and representation have the original identity. A new finite mesh of the same surface is charged when its labels or connectivity differ. At \(b\ne0\) neither a previous physical Jacobian nor a preceding spectrum stands for a changed operator. The full space has the 336 free spatial directions plus the two new columns; the ten previously fixed design coefficients remain fixed. If a measured Cauchy port is enrolled instead, its frozen Fourier arrays define an independent new shape. A dynamically refitted port would require the additional derivatives of its fit.

The two actual independent angular/radial representations, and one fixed representation evaluated also on the other material grid, must each be identified. Preserve the original source metric and evaluate its three pointwise entries on both entire transition windows. Use the same complete closed meshes and triangle connectivity as required by the original observable, rebuilding the changed position and six jets for every required material pose. Curvature, ordered normal balls with both signs, all cone/bridge/held-piece mixed pairs, diameter, grasp and complete opposite-image witnesses are measured separately. The pointwise all-shell target, continuous collars and registration conditions are open until their own physical gates hold.

## 6. A shared material with a genuinely changing cone across poses

If every pose simply rotated one active image and retained the original almost-axisymmetric R851 stationary cap, the recorded conjugacy upper bound from that old static side would remain applicable. The new input uses a single shape program with \(a_\beta=a\cos^2\beta\) at phase \(\beta\), where the rotation of the world and the original angular marking are unchanged. The three prescribed observations use \(a,a/2,0\). On the exact cone at full insertion the first and last phases have respectively nonconstant and constant curvature of the right end circle. No single Euclidean motion can carry these marked cone pieces onto one another when \(a\ne0\). Each still has exactly the same cone metric at every intermediate phase. In both actual transition shoulders every phase has the genuine three-component metric pulled back by that same position. The shape derivative in the new amplitude is multiplied by \(\cos^2\beta\). For zero insertion the newly enabled phase dependence vanishes. A congruence obstruction for one marked annulus alone does not give a numerical registration lower bound for its complete shell.

The complete finite meshes retain two different whole-image measurements. The first compares an actual referenced vertex to every face of the other pose in both orders. The second is an intrinsic-to-the-image Euclidean invariant: if the two complete triangle unions have diameters \(d_0,d_1\), then every rigid or reflected registration satisfies \(d_H\ge |d_0-d_1|/2\). Each PL diameter is attained at incident vertices. To bound it, round every binary coordinate to the nearest integer multiple of \(2^{-24}\). Compute the largest integer squared distance over *all* pairs with signed 64-bit operations after checking \(|x_i|<16\) in every coordinate. The pair displacement error is at most \(\sqrt3\,2^{-24}\). If \(k\) is the integer square root of the largest squared distance, the interval \([\max(0,k-2),k+3]\,2^{-24}\) encloses the exact native PL diameter. Disjoint intervals give half their gap as an independent lower bound for the full \(E(3)\)-registered PL distance. Overlap gives zero from this witness; the other unregistered observation is kept under its own name. Continuous-image approximation errors and any claimed macroscopic threshold remain separate.
