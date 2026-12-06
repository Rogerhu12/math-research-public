# A whole periodic Cauchy problem and the position closure of a curved translation-disk shoulder

Take the full positive oblique generator on the retained material range $|y|\le .80$. Its true material arclength is $dw=p_0dy$, where $p_0=\sqrt{1-P^2q^2}$ and $P=\tanh(.99\cdot3.2)$. All four original samples at $y=0$ remain. This narrower input changes the closed completion under study. Its two ends have strictly positive transverse curvature in every phase.

**A periodic material curve.** In the plane normal to the original straight cylinder direction $L_\lambda$, the native unit tangent makes an angle $\theta_\lambda(y)=\operatorname{atan2}(m_\lambda q,\sqrt{1-\lambda^{-2}q^2})$ with $e_y$, where $m_\lambda^2=\lambda^{-2}-P^2$. Its derivative with respect to $w$ is the curvature $k_\lambda=m_\lambda q_y/(\sqrt{1-\lambda^{-2}q^2}\,p_0^3)$. At the right endpoint let $\alpha=\theta_\lambda(.80),\, k_e=k_\lambda(.80),\, d_e=\partial_w k_\lambda(.80)$. Reflecting $y$ changes the sign of $\theta$ and $d_e$, and preserves $k_e$.

For a return of fixed material length $L=3.65$, put $\delta=.30$, $d(v)=v(1-v/\delta)_+^4$ for $v\ge0$, and let $\psi(v)$ ramp from 0 to 1 inside $[0,\delta]$ with the quintic $10u^3-15u^4+6u^5$, then remain one before tapering by reflection at the opposite end. Use
$$
k(v)=k_e+d_e\{d(v)+d(L-v)\}+A\psi(v),\qquad
A={\pi-2\alpha-Lk_e-d_e\delta^2/15\over L-\delta}.
$$
The integral of $d$ is $\delta^2/30$ and the integral of $\psi$ is $L-\delta$. Consequently the tangent turns exactly $\pi-2\alpha$ on this return and exactly $\pi$ across the original arc and the return together. The curvature and its first derivative match at the joins. Setting the material tangent on the next half-period equal to the negative of the first gives exact closure of position, tangent and curvature. The integral of $k$ is $2\pi$. The registered rational calculation gives $.00030<k<.94$ throughout the full closed curve and every phase. A closed plane curve of positive curvature and rotation index one is embedded and convex. Its unit normal angle is a global parameter. For each normal its support has $\rho=1/k>1/.94$; subtracting any constant radius below $1/.94$ preserves positive curvature radius and yields the interior parallel support. This proves the two-sided planar rolling bound for the isolated initial cross-section. The same bound transfers to the infinite straight cylinder over it. Interaction with the remaining translation disk, the reflected pieces and the offset receiver is a separate spatial condition.

**A necessary radius failure on this particular planar completion.** It already occurs at phase 1 and $s=0$. Let $h$ be the displacement of the half-period point from the native arc midpoint in the $n_0=(-P,0,M)$ direction. Reflection symmetry about the transverse midline gives zero $e_y$ displacement. Explicitly,
$
h=2Mf(.80)+\int_0^L\sin\theta(v)\,dv .
$
For the soft turn, put $U(v)=\int_0^v\psi$. On the left half $0\le v-U(v)\le\delta/2$ and $0\le \delta v/L\le\delta/2$; symmetry gives $|U(v)-(1-\delta/L)v|\le\delta/2$ on the whole interval. The total curvature formula therefore gives $|\theta(v)-\pi v/L|\le \alpha+|d_e|\delta^2/15+A\delta/2<.142$. The last inequality uses $\alpha<.00028,\ |d_e|<.00007,\ A<.939$ at phase 1, obtained directly from the endpoint formulas. Using $|\sin x-\sin y|\le |x-y|$ yields $1.79<h<2.85$.

Consider the original left marked point at $x=-3.2,y=0$, with outward unit normal $(-P,0,-M)$. Write $a=A_{1,x}(3.2)$. One has $.083<M<.085,\ .996<P<.997$ and $1.49<a<1.51$ from $a=(\pi/2-\arcsin M)/.99$. In increasing $x$ from 3.2 to 3.27 the two increments $\Delta x,\Delta z$ in its position lie in $[0,.07]$. The new opposite point minus the center of the left *inward* ball of radius $r=.75$ has components
$
(2a+\Delta x-P(h+r),\quad 0,\quad \Delta z+M(h-r)).
$
Their absolute values are below $.610,0,.249$, respectively, so the point lies strictly inside that ball. The original upper and opposite reflected marked points already have separation greater than $7.5$, since $A_{1,z}(3.2)=\log\cosh(3.168)/.99>(3.168-.70)/.99$ and the reflection plane is $z=-1.015$. Thus the required radius $D_0/10$ exceeds $.75$. This obstruction survives every continuation preserving this input rim and the marked point. Its circle is individually thick; its placement beside the original material defeats the proposed closed-surface completion. The numerical periodic calculation below still tests the independent common-metric development of the isolated shoulder.

**The common metric.** Orient the initial spatial frame $(E_1,E_2,N)$ by taking $E_1=L_\lambda,E_2=T,N=L_\lambda\times T$. Use the same reference metric in all phases of each design,
$$
I=ds^2+r^2dw^2,\qquad r=1-k_1(w)F(s),\quad
F(0)=F'(0)=0,\quad F'=\sin\theta,\quad
\theta'=-\omega\,u^2(3-2u),\quad u=\min(s/.12,1).
$$
The two registered designs have $\omega=.84$ and $.28$ and are assessed separately. At $s>0$ through $1.12$ one has $r>0,\ K=-r_{ss}/r=k_1F''/r<0$. The incoming straight cylinder and this new strip share both fundamental forms at $s=0$. In the orthonormal material frame write the signed second form as $(a,b;b,c)$. With $m=rc,\ p=r^2 b$, the two Codazzi equations and the Gauss equation are
$$
m_s=b_w+r_s a,\qquad p_s=(ra)_w-r_w a,\qquad
a=(rb^2-r_{ss})/m .
$$
The data $m(0,w)=k_\lambda(w),\,p(0,w)=0$ are periodic. These equations follow using $\nabla_{E_2} E_1=(r_s/r)E_2$ for the intrinsic connection. They have no singularity at the initial rim since $m>0$. The hyperbolic characteristic speeds have absolute value at most $(|b|+\sqrt{-K})/m$ where $K<0$.

**Developing a true closed cross-section.** Given a continuously differentiable solution with $m>0$, propagate the frame by
$$
\begin{array}{lll}
(E_1)_s=aN,&(E_2)_s=bN,&X_s=E_1,\\
(E_1)_w=r_s E_2+rbN,&(E_2)_w=-r_s E_1+mN,&X_w=rE_2 ,
\end{array}
$$
and use orthogonality to obtain the derivative of $N$. Gauss and both Codazzi equations are precisely frame compatibility. The two derivatives of position are compatible as well. Periodic coefficients transport the Euclidean monodromy of the closed material rim by conjugation. Initial identity monodromy therefore remains identity and every cross-section closes in both position and frame for as long as this solution exists. Similarly, the half-period has the initial proper half-turn about the line parallel to $L_\lambda$ through the transverse center. The developed second half must equal this same fixed half-turn of the first by uniqueness, because the two initial frames and positions are related by that rigid isometry. This gives an independent, quantitative test of a numerical development without forcing its last frame or position to agree.

At phase 1 the exact solution has $p=0$ and $m=k_1\cos\theta$. The numerical implementation subtracts the smooth local state $m_b=k_\lambda\sqrt{1-(k_1F'/k_\lambda)^2}$ and uses its differentiated source. It reconstructs actual Cartesian positions and frames over the period, compares the two endpoint data using the known half-turn, and records both metric and curvatures from position differences in addition to the prescribed shape tensor. A finite-time loss of the $m>0$ numerical chart cannot establish nonexistence of a spatial surface.

**An alternative free return in space.** A regular unit-speed closed space curve can carry the same flat incoming cylindrical material band. Write its tangent, Frenet normal and Frenet binormal as $T,N,B$, assume positive curvature $k$, and put $u=\tau/k$. Along the curve $(B+uT)'=u'T$. If $1+s u'>0$, the degree-one circle map $\ell=w+s u(w)$ is invertible and
$$
Y(s,\ell)=C(w)+s(B(w)+u(w)T(w))
$$
satisfies $Y_\ell=T$, $Y_s=B$ exactly. Negating $B$ and $u$ reverses the longitudinal orientation. The rulings, their period and the material area form all close exactly. This is the rectifying developable. It agrees with the original straight cylinder on every original planar subarc of zero torsion. It permits a nonplanar free return when the planar one encounters other hard pieces. Its spatial placement, global tube and the sign of $1+s u'$ must be verified on a concrete curve.

[Periodic shoulder evaluator](../scripts/r940_evolve_one_periodic_negative_curvature_metric_from_the_complete_strictly_positive_plane_cross_section_of_the_translation_disk.py)
