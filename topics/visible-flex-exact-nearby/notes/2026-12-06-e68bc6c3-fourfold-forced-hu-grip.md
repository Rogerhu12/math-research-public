# A fourfold gripped polar disk driven by sources on its discarded side

Fix Hu's reference profile \(w_*\), its flat inner endpoint, and an ordinary cut inside a strictly positive cone, before the right endpoint. Fix also a compact source collar on the right of the cut whose closure stays inside the positive cone. The collar may meet the cut. There is a small, fixed \(q_0>0\) with the following property. Every sufficiently small smooth compatible even, \(\pi/2\)-periodic source \(F\) supported in the collar gives a genuine smooth embedded gripped disk on the entire retained side, depending smoothly on the source. Here the source is in Hu's *normalized* height equation; the physical height is \(h+q_0u\). The metric of the disk is exactly \(E(r)dr^2+r^2d\theta^2\), its spatial height is fourfold, and its central open disk is exactly horizontal and stationary under the conjugated material phase. There are such disks for which the true fourth height harmonic or its radial derivative is nonzero on the cut. The basic assertion uses a fixed Hu profile and fixed cut. The final section gives the common source neighborhood after shallow rescaling of that fixed model.

The reference is Boyang Hu, *Smooth isometric bending of a closed sphere*, [complete paper](https://hexagonmath.org/pdf/2611.00534v1), especially Proposition 4.2, Lemmas 7.6–7.8, Proposition 7.11, §§8.1–8.6, and §§9.1–9.4. The discarded-source argument is [R351, Part I](../results/R351-discarded-side-controls-and-complete-nonlinear-planar-waist-closure.md). The following changes of domain, reference state, and scalar columns are needed before applying that argument.

## Spaces and the reference inverse

Use the original physical angle on \(\mathbb R/2\pi\mathbb Z\). In the scalar even spaces take the subspace spanned by \(1,\cos(4k\theta)\), and in the odd chart increments take \(\sin(4k\theta)\), \(k\ge1\). The lift of each left or right chart commutes with translation by \(\pi/2\); its displacement has this period. Projection onto the extra symmetry is the average of the identity and translation through \(\pi/2\) on the original \(\pi\)-periodic spaces. It preserves parity, is bounded in every weighted norm, and commutes with the angular smoothings. Thus these are tame direct summands. The nonlinear operations preserve the symmetry: the coefficients and speeds are equivariant, their characteristic flows commute with translation by \(\pi/2\) by uniqueness, angular reflection interchanges the two flows, and the coordinate changes use their lifts, shifts, even and odd parts. The canonical angular coordinate advances by \(\pi/2\) under a physical quarter turn; the difference of the two lifted feet does not change. This gives the same fixed transmission conditions on the restricted spaces.

Take \(u_*=0\), fix \(\nu=0\), and discard the scalar \(\nu\)-column and the normalization \(\ell_*u=1\). The remaining state is \(x=(u,\kappa,h_L)\) with the same endpoint constant convention as Hu. Use
\[
 n_s^4=|q|+\|u\|_s+\|\kappa\|_{\mathcal K_{\beta,s}}+
                  \|h_L-\mathrm{id}\|_{\mathcal Z_{\beta,s}}.
\]
At the radial state \(z=h\), \(\mathcal F_q(w,0)=0\) for **every** \(w\) in the profile family, and \(D_u\mathcal F_q(w,0)=L_w\) for every \(q\). The second statement follows from (3.11) and the normalization (3.20). The only homogeneous nonzero angular kernel in Hu's Proposition 4.2(i) has frequency two. At the reference the original canonical augmented inverse (8.3) on fourfold sources therefore has \(\mu=0\); the condition \(\ell_*^cW=0\) holds identically. Conversely the restricted reference operator is one-to-one by that same original two-sided inverse. Retain the auxiliary integral column \(\lambda c_*\) and the endpoint column \(a_Ls_*\). In original coordinates the zero harmonic is given by
\[
 \lambda=Qf,\qquad
 P_0(r)=\int_{r_-}^{r}(\langle f\rangle-\lambda\psi)\,dt,\qquad
 \eta_0(r)=-\int_r^{r_+}P_0(t)/w_*(t)\,dt ,
\]
with \(Q\psi=1\) and \(a_L=\eta_0(r_-)\). Thus its compatible target has one scalar integral constraint and permits its determined left endpoint constant. The odd charts cannot correct this height integral.

## The nearby height inverse

This change of reference requires a proof of the nearby inverse, because the old affine slice does not contain zero. At the new origin the **geometric** reference quantities in Sections 7 and 8 agree with the original ones: \(Z=qu=0\), \(\kappa=0\), and \(h_L=\mathrm{id}\). In the coefficient estimates (7.21), (7.42), and (7.52) the state occurs through derivatives of \(Z\), the profile variations, and chart displacements. The original low-order bound \(\|u\|_{b_0}\le\|\Phi_*\|_{b_0}+\epsilon_0\) in Lemma 7.7 is replaced by \(\|u\|_{b_0}<\epsilon_0\); the compact \(\nu\)-variation is absent. These bounds give requirements (N1)–(N4) by the same displayed inequalities. The coefficient \(k_x=D_\nu\mathcal F_q(w,u)\), which really did depend on *unscaled* \(u\) even at \(q=0\), has no place in the new height operator.

In canonical variables take
\[
 P_x^4(W,a_L,\lambda)=L_x^cW+a_Ls_x+\lambda c_*,
 \qquad G_*^4=(P_*^4)^{-1}.
\]
The two neighboring endpoint weights of Lemma 8.2 and its block estimates hold for this restriction, since the reference Fourier blocks are unchanged. The relative operator is exactly
\[
 T_x=(P_x^4-P_*^4)G_*^4 .
\]
Its nonconstant terms are the differential operator difference and the \(a_L(s_x-s_*)\) column; the \(\lambda\)-column difference vanishes. Each term is one already estimated in (8.11)–(8.13): on negative pieces the operator difference is a potential, and on positive pieces (8.9) and the unchanged transmission charts give the second-derivative bound. The compact endpoint column has the same coefficient estimate (7.42). In particular on \(\mathcal V_{0,b}^4\),
\[
 \|T_x\|\le C n_{b_0}^4<1/2.
\]
The commutator estimate (8.13) with \(|D_\varphi|\) holds on this subspace as the projection commutes with that multiplier. The factorization \(P_x^4=(I+T_x)P_*^4\) is on the common graph domain; Lemmas 8.4–8.5 and the radial recursion (8.23) give the higher tame bounds for \(G_*^4(I+T_x)^{-1}\) on that same baseline inverse. The integral identity at the end of §8 gives \(\lambda=Qf\), so it vanishes for compatible inputs also at nearby states. Continuity follows from the resolvent identity. The coefficients are smooth tame, so Hamilton's inverse-families theorem (Hu Theorem 9.3) gives smooth tameness. Denote the resulting height inverse on compatible sources by \(G_x^4\).

## The coupled control and chart equations

Use the notation of (9.2)–(9.4), with \(K=D_\kappa\mathcal F_q\), \(C^\circ=D_Z\epsilon\), \(D=D_\kappa\epsilon\), \(R^\circ=\langle C^\circ\rangle\), \(J=\langle D\rangle\), and \(U=G_x^4K\). At \(u=0\) the **entire** column \(K\) vanishes because \(\mathcal F_q(w,0)=0\) for all profiles. At precisely this same radial state \(J_{mm}=1\) by the travel-time derivative in Lemma 7.6, and the off-diagonal entries vanish. The mean of the return residual therefore continues to determine each \(\delta\kappa_m\). Nearby \(J^{-1}\) is uniformly bounded. Equation (9.4) with the \(\mu\)-column deleted has the explicit inverse
\[
 \xi=(I-qJ^{-1}R^\circ U)^{-1}J^{-1}
       (\langle g\rangle-qR^\circ G_x^4 f),\qquad
 \eta=G_x^4 f-U\xi,\qquad
 \psi=M_T^{-1}(g-qC^\circ\eta-D\xi).
\]
Here the last right side has zero mean on each component by the first equation. On these modes \(M_T^{-1}\cos(j\theta)=\sin(j\theta)/\sin(jT_m)\), \(j=4,8,\ldots\). Proposition 4.2(ii) gives the original one-derivative estimate on this list. The treatment of \(U\) in Lemma 9.1 applies unchanged: every term of \(K\xi\) has a factor \(\xi_m\) and a positive-order derivative of the unscaled \(u\), giving two endpoint factors \(H_m^\beta\). The new norm controls \(u\) itself. Thus \(R^\circ U\) is bounded on the same \(B_\beta\) baseline, and (N6) gives \(\|qJ^{-1}R^\circ U\|<1/2\). Differentiating the displayed equations as in Proposition 9.2 gives its tame inverse \(V^4\) on the fourfold spaces. Formula (9.8) for the difference between the actual derivative and the corrected equations is an identity of the actual variables. Its terms are \(q\partial_\theta(B A\eta_\theta)\), \(\mathcal E_x(\epsilon)\eta\), and \(Q_h(\epsilon,\psi)\). They obey the same bilinear tame estimates and preserve the symmetry.

## Discarded sources and an actual nonzero fourth mode

For the residual \(R_F=(\mathcal F_q-F,\epsilon)\), the extra term from (9.8) is
\[
 T_F y=(q\partial_\theta[B F\,\partial_\theta (V^4y)_u],0).
\]
It is supported in the chosen compact positive cone and compatible by the angular derivative. We give the baseline for inversion since \(V^4\) on its original spaces can lose derivatives. On supported inputs \((z,0)\), use a finite Sobolev baseline \(s_0\) above that loss. On a neighborhood of the support the height \(\eta=(V^4(z,0))_u\) solves the strictly elliptic equation \(\widehat L_x\eta=z\). All \(\kappa\)-controls and return corrections vanish there. On nested compact neighborhoods, its global low bound and interior elliptic estimates bound \(\|\eta\|_{H^{s_0+2}(\operatorname{supp}F)}\) by \(C\|z\|_{H^{s_0}}\). For small \(F\) in a fixed finite norm the restricted \(T_F\) therefore has norm \(<1/2\) on this same supported source space. The supported inverse of \(I+T_F\) bootstraps in every order: its height satisfies the uniformly elliptic equation \(\widehat L_x\eta+q\partial_\theta(BF\eta_\theta)=z_{\rm given}\) through the support, and \(z=z_{\rm given}-q\partial_\theta(BF\eta_\theta)\). Interior tame elliptic estimates and the resolvent identity give a smooth tame inverse as in R351 I.1. On all target pairs extend it by \(y\mapsto y-(I+T_F|_{\rm supp})^{-1}T_Fy\). The quadratic residual identity (9.7) now holds for \(R_F\) with right inverse \(V^4(I+T_F)^{-1}\).

Fix \(q_0>0\) in the preceding neighborhood and apply Hu Theorem 9.4 at the exact zero \(u=0,\kappa=0,h_L=\mathrm{id},F=0\), with \(F\) as parameter. For instance sources can be parametrized on an ordinary tame space by multiplying by a fixed bump in the positive cone and subtracting a fixed bump of unit integral times the resulting total integral. Taking the first bump equal to one on the compact source collar covers every supported input stated above. This avoids any need for a complement to a closed-support subspace. For parameters whose source has the required discarded support, the true retained curvature equation is homogeneous. The weighted endpoint is flat to all orders. Horizontal development over the simply connected filled disk gives its actual embedding for sufficiently small inputs by openness near the compact radial embedding. Normalizing on the horizontal inner disk gives quarter-turn equivariance of that development by uniqueness, and the conjugation of any material phase by the corresponding spatial rotation acts pointwise as the identity on that inner disk.

For a visible nonzero fourth *harmonic at the cut*, take a nonzero regular left-end solution \(v\) of \(L_{4,w_*}v=0\), from Hu §5.7 and §6.1. Continue it past the cut and multiply by a cutoff equal to one on the retained side and zero beyond the source collar. Write \(\tilde v\) for the extension. Take \(F=t L_{w_*}(\tilde v\cos4\theta)\). It is a compatible smooth source on the discarded side. At the radial state and fixed \(q_0\), \(K=0\) and \(D_u\mathcal F_{q_0}=L_{w_*}\), so the derivative of \(u\) with respect to \(t\) is exactly \(\tilde v\cos4\theta\) by the restricted two-sided inverse. The mean return derivative on this nonzero harmonic vanishes by (9.3), hence the first metric variation vanishes too. The derivative of the physical fourth height/radial-derivative pair at the cut is \(q_0(v,v')\neq(0,0)\) by ordinary ODE uniqueness. It remains nonzero for sufficiently small nonzero \(t\).

This proves a fourfold gripped inner disk with an all-mode discarded source port at each fixed admissible reference. Sources produce the regular **one-sided** Cauchy response in each incoming mode. Matching its full normal trace to a given external macro disk and verifying the dimensions and reach of a resulting closed surface are additional requirements.

## The shallow normalization is uniform at a shrinking cut

Fix the reference \(W_*=w_*\), the cut, and the positive source collar in a unit radial variable \(x\). Write \(W=W_*\exp(\sum_m\kappa_m\chi_m)\), \(h'=W\), \(\zeta=h+q u\). For a shallow parameter \(d>0\), the normalized physical disk before spatial homothety will have
\[
 g_d=(1+d^2W^2)dx^2+x^2d\theta^2,\qquad z_d=d\zeta .
\]
There are a *single* finite-order neighborhood of zero sources and \(d_0>0\) for which the preceding construction works for all \(0<d<d_0\). The solution \((u,\kappa,h_L)\) in the fixed weighted spaces can be chosen smooth in \((d,F)\) through \(d=0\). The auxiliary solution at zero belongs to the rescaled height equation defined below. This is an inner-disk assertion with no exterior boundary-value problem.

To prove this, define
\[
 E=1+d^2W^2,\quad k=\zeta_x,\quad p=\zeta_\theta/x,\quad
 D=E(1-d^2p^2)-d^2k^2,\quad Q_0=k+E p_\theta .
\]
Substitute \(w=dW,z=d\zeta\) in Hu (3.3). The numerator \(xD^{3/2}\mathcal N_{dh}(d\zeta)\), divided by \(d^2\), is exactly
\[
 S=-WW'(1-d^2p^2+d^2 k p_\theta)+k_x(k+Ep_\theta)-E x p_x^2 .
\]
Here \(k_\theta-p=x p_x\). At \(u=0\) this is zero for every \(d,W\). Use the height row \(A_d=S/(qD^{3/2})\), defined also at \(q=0\) by the derivative as in (3.20). At fixed \(q\) its derivative in \(u\) has divergence coefficients
\[
 a=Q_0D^{-3/2},\qquad b=-E p_xD^{-3/2},\qquad
 c=(E k_x-d^2WW' k)/(xD^{3/2}).
\]
For \(d>0\) these are precisely the physical coefficients (3.6) divided by \(d\), by differentiating \(d^{-2}\mathcal F_q(dW,du)\). All formulas extend smoothly to \(d=0\). The radial reference coefficients are exactly \((W_*,0,W_*'/x)\) for every \(d\), including zero; no rescaling of the reference inverse is required. The height integral \(QA_d=0\) follows for \(d>0\) by (3.21) and at zero by continuity.

More explicitly, the type correction is \(\bar c=c-qBA_d\), \(B=E/(xQ_0)\); the corrected determinant is \(a\bar c-b^2=WW'/(xD^2)\). The actual derivative residual term in (9.8) is still \(q\partial_\theta(BA_d\eta_\theta)\). The drift and positive speed on a negative component are \(b/a\) and \(\sqrt{-WW'/x}\sqrt D/Q_0\). In particular the reference speed, root locations, and the derivatives \(\partial_{\kappa_m}T_m=1\) are independent of \(d\). For the mean return derivative (9.3) the multiplier is now \(-(1+d^2W_*^2)/W_*\) times the same reference speed. These identities follow by substitution for \(d>0\), and directly or continuously at \(d=0\).

Here is the uniformity in the endpoint estimates. For \(|d|\le1\), \(E=1+d^2W^2\) and its positive-order derivatives have bounds from \(W\) at the same endpoint coefficient cost. Moreover
\[
 D=1-d^2(2Wq u_x+q^2u_x^2+E q^2u_\theta^2/x^2),\qquad
 Q_0/W=1+q(u_x+Eu_{\theta\theta}/x)/W .
\]
Consequently the estimates of the relative entries in Hu (7.12)–(7.13) and (7.21) have the same reference powers of \(W_*,1/W_*\) and the root speeds. The perturbed drift is \(-E p_x/Q_0\), and the corrected \(\bar c\) can equivalently be obtained from \((WW'/(xD^2)+b^2)/a\), including at a root. After factoring the reference heights and root powers, each first-row coefficient of the Table 4 count and each ratio of speeds is a smooth function of the original small relative increments with bounded additional factors \(d^2,E\). Derivatives in the parameter add powers of \(W\), \(u\), or their derivatives to these polynomial factors, without division by \(d\). At the radial state the entire coefficient difference is zero for each \(d\), so the decaying factor \(H_m^\beta\) in (7.42) is retained. All subsequent rows of that table are built from these same speeds, coefficients and the fixed reference charts by the operations in Lemma 7.15. This proves the same low-order neighborhood and tame relative coefficient estimates jointly near \(d=0\). The corrected negative-cell construction (7.32) uses those coefficients and speeds, so its residual correction has the same endpoint estimate. Differentiation in the radial controls still contains a positive-order derivative of \(u\) in every term by the parameter-integral form of (3.20), now applied to \(A_d\).

It follows that the restricted reference operator, the baseline norm in (8.12), the return-control inverse (9.6), and strict ellipticity on the compact source collar all work on a neighborhood of \((d,F)=(0,0)\) with the same fixed \(q_0>0\). The preceding discarded-source correction therefore applies there. Hamilton's theorem with \((d,F)\) as its joint parameter yields the asserted common source neighborhood. At each fixed \(d\), the linearized response at the known radial zero to a pure fourth-mode discarded direction is the same normalized pair \(q_0(v,v')\) as before. In particular the derivative on the joint branch through \((d,F)=(0,0)\) is nonzero there and stays nonzero nearby by continuity. No uniqueness of the nonlinear Nash–Moser branch is needed.

In particular, set \(d=\rho\), and dilate the entire resulting immersion by ambient factor \(\rho\). Its true material radius is \(r=\rho x\), and its physical height divided by \(\rho^2\) is exactly \(\zeta\). Its directional Hessians in physical units stay bounded on the fixed normalized disk as \(\rho\downarrow0\) and the sources remain in a bounded sufficiently high norm. In Cartesian disk coordinates the horizontal metric differs from the plane metric by \(\rho^2(W^2dx^2-d\zeta\otimes d\zeta)\), with a smooth extension over the already flat center; the first and second derivatives of its normalized development differ from the identity development by \(O(\rho^2)\), by the frame and Christoffel equations with the fixed inner normalization. Combining the outer spatial factor \(\rho\) with the vertical factor \(\rho\) gives the stated bounded physical shape. This supplies the correct common scale for an umbilic-pole insertion. The numerical curvature budget, equality of the full external Cauchy data, and the global behavior of the external cap are separate conditions.

