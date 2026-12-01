# R1259. On the thick moving torus, full longitudinal registration preserves eight material witnesses and gives a strictly shorter center curve

**Proved.** On the closed tori of R1258 a single explicit nonlinear material map makes the entire longitudinal coefficient and the whole area density equal to their initial values, for every phase. A transverse curve at fixed new longitude is generally a spatial curve with varying old longitude. Its actual mean position has speed strictly less than one at every longitude and every positive phase, with a uniform explicit gap at each such phase. The same eight material witnesses still give $\delta_{\rm mat}>.49$. All the original closed-image diameter, reach and noncongruence estimates continue to hold. One explicit shear function remains. Its terminal value at a named station exceeds the metric tolerance. We also show why unrestricted material registration alone cannot pay all three coefficients on these two specific endpoint images.

## 1. Real periodic coordinates and a common Bishop anchor

Use precisely the R1258 space curves $\Gamma_t$ and their tubes of radius $\rho=.23$. Recall $B=2^{-128}$, $a=\sqrt{1-B^2}$, $e=10^{-4}$, $q=\theta+(e/4)\sin4\theta$, $\lambda=dq/d\theta=1+e\cos4\theta$, $0\le t\le\pi/2$. Set $u=\theta-t/2$ in this article. The tangent as a function of $u$ alone is
$$
 H=a\cos2u,\quad V=\sqrt{\sin^22u+B^2\cos^22u},\quad
 \alpha(u)=\tfrac{k}{2}\int_{\pi/2}^{2u}\frac{dw}{\sqrt{\sin^2 w+B^2\cos^2 w}},
 \quad T(u)=(V\cos\alpha,V\sin\alpha,H).
$$
Here $k>0$ is the reciprocal of the circular average of $1/V$ and $k<.018$. R1258 established $|\Gamma_t''|<2.001$ in the common arclength $q$. Also $|T_u|^2=k^2+4a^2\sin^22u/V^2<2.001^2$ in $u$. Choose the two Bishop directors of the tube using a common $u=0$ anchor. This is a constant normal-plane change of angle at each phase relative to R1258. It moves neither closed image nor center curve. At $t=0$ it agrees with the original anchor.

In detail let $L=(-\sin\alpha,\cos\alpha,0)$, $N=T\times L$, and rotate $(L,N)$ through
$$
 \psi(u)=-k\int_0^u \frac{a\cos2z}{\sqrt{\sin^22z+B^2\cos^22z}}\,dz.
$$
Thus $E_1=L\cos\psi+N\sin\psi$ and $E_2=-L\sin\psi+N\cos\psi$. These are full periodic Bishop directions since $L_u\cdot N=kH/V$ and the full integral vanishes. Define $\mathbf K(u)=(T_u\cdot E_1,T_u\cdot E_2)$. Let $S$ rotate the horizontal plane through $\pi/2$ and reverse the vertical coordinate. At $u+\pi/2$ the tangent and $L$ are $S$ times their original vectors and $N$ is $-S N(u)$. The integral defining $\psi$ vanishes from $0$ to $\pi/2$, and its derivative changes sign at this shift. Hence $\psi(u+\pi/2)=-\psi(u)$, $E_1(u+\pi/2)=S E_1(u)$ and $E_2(u+\pi/2)=-S E_2(u)$. In particular $K_1$ is $\pi/2$ periodic and $K_2$ is $\pi/2$ antiperiodic.

Write $\gamma_t(s)=\mathbf K(\theta(s)-t/2)/\lambda(\theta(s))$ for the two actual arclength curvature coefficients, using $s$ for an old longitude. Put $e_v=(\cos v,\sin v)$, $e_v'=(-\sin v,\cos v)$, and
$$
 \mathbf P_t(s)=\int_0^s\gamma_t(b)\,db
  =\int_{-t/2}^{\theta(s)-t/2}\mathbf K(z)\,dz,\qquad
 h_t(s,v)=1-\rho\,\gamma_t(s)\cdot e_v .
$$
In old coordinates the induced metric is $h_t^2ds^2+\rho^2dv^2$ and the longitude derivative of the world position is $h_t T(\theta(s)-t/2)$. Uniformly
$$
 h_-:=.539<h_t<h_+:=1.461,\qquad
 |\partial_t\mathbf P_t(s)|=\tfrac12|\mathbf K(-t/2)-\mathbf K(\theta(s)-t/2)|<2.001 .        \tag{1}
$$
The real function $Q_t(s,v)=s-\rho\,\mathbf P_t(s)\cdot e_v$ is strictly increasing onto $\mathbb R$ in $s$. Its increment on adding $2\pi$ to $s$ is $2\pi-\rho\,e_v\cdot\int_0^{2\pi}\mathbf K(z)\,dz$. This increment is positive and independent of $t$ and $s$. Moreover at every $q_j=j\pi/2$ and $v=0,\pi$, $Q_t(q_j,v)=Q_0(q_j,v)$: only the integral of $K_1$ occurs, over $j$ whole periods. Equality does not require the integral to be zero.

## 2. One global material map, with a true shear formula

Take $\zeta(t)=10^{-3}\sin t$ and define the actual real lift $s=s(q,v,t)$ by
$$
 Q_t(s,v)=Q_0(q,v)+\zeta(t)\sin2v .                                 \tag{2}
$$
The monotone inverse exists for every argument by (1). Its arclength deck is $s(q+2\pi,v,t)=s(q,v,t)+2\pi$, its $v$ deck is periodic, and $s(q,v,0)=q$. The derivative $s_q=h_0(q,v)/h_t(s,v)$ is positive and both inverse derivatives and higher derivatives exist by the smooth implicit function theorem. Thus this is a smooth diffeomorphism of the whole material torus at every phase. Its extra second harmonic leaves all eight labels $(q_j,0),(q_j,\pi)$ in their old positions under the longitude map.

Let $\widetilde X_t(q,v)=X_t(s(q,v,t),v)$ use the common-anchor world tube of §1. Differentiating (2) in both directions gives the full pullback
$$
 \begin{split}
 \widetilde X_t^*e&=(h_0(q,v)dq+A_t(q,v)dv)^2+\rho^2dv^2,\\
 A_t&=\rho[\mathbf P_t(s)-\mathbf P_0(q)]\cdot e_v'+2\zeta(t)\cos2v . \tag{3}
 \end{split}
$$
It follows that the longitudinal entry $h_0^2$ and area density $\rho h_0$ are exactly the initial ones. The remaining mixed entry is $h_0 A_t$ and the transverse entry is $\rho^2+A_t^2$. For the original fixed initial metric, the relative operator error is exactly $(d^2+|d|\sqrt{d^2+4})/2$ where $d=A_t/\rho$, by the eigenvalues of the two-by-two difference after whitening. At $q=v=0$ one has $s=0$, so $A_t=2\zeta(t)$. The terminal relative error there is at least $.002/.23>.008$. It has not reached one part per million.

The eight original center witnesses survive even though the angular anchor of the Bishop frame has been changed. At each of the four fixed $q_j$ the antipodal pair of actual registered points has average $\Gamma_t(q_j)$ by (2) and antipodality of (9) in R1258, for either Bishop anchor. Their signed center average at $t=0$ is zero and its terminal vertical absolute value is $a(1-e/3)/2>.49$. This is the same lower bound on the supremum of the true eight label errors for every element of $E(3)$, including reflections. A change of material coordinates does not change any image here, so $D_0<1.927$, all-phase reach at least $.225$, and $\delta_E>0$ follow for these same closed images from R1258.

## 3. Strict physical shortening with a finite gap

Consider the new section center
$$
 C_t(q)=\frac{1}{2\pi}\int_0^{2\pi}\widetilde X_t(q,v)\,dv .
$$
Its velocity is $\langle h_0(q,v)T(\theta(s(q,v,t))-t/2)\rangle_v$, with normalized circular average denoted by brackets. Since $\langle h_0\rangle=1$, triangle equality would give a single tangent direction for almost every $v$. The following estimates give strict loss uniformly over $q$. For every real $s_*$ the function $Q_0(q,v)-Q_t(s_*,v)$ contains only Fourier modes zero and one in $v$. Orthogonality in (2) and (1) therefore imply
$$
 h_+^2\langle|s-s_*|^2\rangle
 \ \ge\ \left\langle|Q_t(s,v)-Q_t(s_*,v)|^2\right\rangle
 \ \ge\ \zeta(t)^2/2.
$$
Taking $s_*=\langle s\rangle$ gives a uniform lower bound on the variance of the actual lift. Also
$$
 |s-q|\le\frac{\rho\,2.001\,t+|\zeta|}{h_-}<1.35
$$
by (1)--(2). Two values of $s$ at fixed $q,t$ consequently differ by less than $\pi$. The strictly increasing heading $\alpha_t(s)$ changes by $\pi$ over any interval of length $\pi$ and its derivative is $k/(\lambda V)\ge k/(1+e)$. For any two lifts $s_1,s_2$ in this range, their horizontal unit headings have unsigned angle $|\alpha_t(s_1)-\alpha_t(s_2)|\le\pi$. Both horizontal tangent lengths are at least $B$. The norm of their spatial tangent difference is thus at least
$$
 2B\sin(|\alpha_t(s_1)-\alpha_t(s_2)|/2)
 \ge c_*|s_1-s_2|,\qquad c_*=\frac{2Bk}{\pi(1+e)}>0 .
$$
The variance identity for unit tangents with weights $h_0$ now yields
$$
 1-|C_t'(q)|^2
 =\tfrac12\left\langle h_0(q,v)h_0(q,w)|T_t(s(v))-T_t(s(w))|^2\right\rangle_{v,w}
 \ge \frac{h_-^2 c_*^2\zeta(t)^2}{2h_+^2}.                       \tag{4}
$$
At $t=0$ the center is the initial arclength curve. At every $t>0$ its actual speed is strictly less than one at every longitude. The guaranteed gap (4) can be extremely small for this fixed $B$; it is not a quantitative inverse radius for solving a third metric equation.

For comparison, if an exact field for the original metric were required to have unit-speed section centers everywhere, saturation would force $F_q=h_0 T(q)$ where $T$ is the unit center tangent. Orthogonality puts every $v$ loop in the plane perpendicular to $T$. Differentiating $F_v\cdot T=0$ in $q$ gives $F_v\cdot T'=-\partial_v h_0=\rho\gamma_0\cdot e_v'$. Since $|F_v|=\rho$ we get $|T'|\ge|\gamma_0|>0$. Were the inequality strict at a given $q$, the component of $F_v$ in the remaining direction perpendicular to $T,T'$ could never vanish on its closed $v$ loop, contrary to zero total translation. Thus the curvature magnitudes must agree pointwise under that saturation. In particular the two original R1258 center curves with different bending energies cannot be the fully saturated centers of a common-metric isometry. Formula (4) actually leaves this constraint.

## 4. Why a further physical change is needed

The two endpoint tube metrics do not admit an isometry even allowing an arbitrary smooth material diffeomorphism. In any old Bishop chart a noncontractible loop with nonzero $q$ winding has length at least $2\pi h_->2\pi\rho$. Among loops of zero $q$ winding and nonzero $v$ winding the least possible length is $2\pi\rho$, since length dominates $\rho\int|dv|$. Equality requires a single traversal at constant $q$. Precisely these circular sections are the shortest noncontractible closed curves as unparameterized images, at both endpoints. An isometry must therefore take entire circular sections to circular sections. In the old coordinates it has the form
$$
 (q,v)\longmapsto(\phi(q),\,\sigma v+\beta(q)),\qquad \sigma\in\{-1,1\},
$$
because arclength on each circle is $\rho|dv|$ and orientation sign is continuous. Equality of mixed coefficients gives $\beta'=0$. Equality of the longitudinal coefficient gives $h_0(q,v)=|\phi'(q)|h_t(\phi(q),\sigma v+\beta)$, using positivity. Averaging in $v$ shows $|\phi'|=1$. Comparing the two first Fourier coefficients gives $|\gamma_0(q)|=|\gamma_t(\phi(q))|$. Their squared integrals in arclength would be identical, contradicting the strict endpoint bending-energy difference proved in R1258, §4. The registration (2) leaves a genuine physical metric problem. Neither elimination of $A_t$ by a spatial change preserving both periods nor a convergent common-metric refinement for these large displacements has been proved.
