# A compatible Fermi collar continues the full spatial two-jet of a registered negative-curvature rim

Let a smooth periodic hard position supply three Cartesian functions on its boundary circle, $\gamma(u)$, $V(u)=X_t(0,u)$ and $A(u)=X_{tt}(0,u)$. Assume $\gamma_u,V$ are linearly independent. The exterior reference is $g=\lambda(t)^2dt^2+p(s(t))^2du^2$, where $s(0)=0$, $s_t=\lambda>0$, $p>0$. The true wide shoulder cut has $p(0)$ between 1.0256030724598568 and 1.0256030724598624 and $p_{ss}(0)$ between 0.4127161330979515 and 0.4127161330979518 in run [47290542357](https://github.com/Rogerhu12/math-research-public/actions/runs/47290542357). Its finite registered spatial jets and the analytic waist development are separate inputs. The construction below can be applied to either set of smooth traces without identifying them.

## The two orthogonal coordinates and their boundary values

Put $h=|\gamma_u|$, $e=\gamma_u/h$, $T=(V-(V\cdot e)e)/a$ with $a=|V-(V\cdot e)e|$, and $N=e\times T$. Work in new Fermi coordinates $(r,w)$ starting from the same marked circle $w=u$. For a unit-speed outward radial curve, the desired boundary frame and second form are
\[
 F_r=T,\quad F_w=h e,\quad h_1=T_u\cdot e,\quad
 m=T_u\cdot N/h,\quad \ell=\gamma_{uu}\cdot N/h^2 .
\]
Set $c=(V\cdot e)/h$. The normal part of the given second radial derivative fixes
\[
 n=\frac{(A-2acT_u-c^2\gamma_{uu})\cdot N}{a^2},\qquad
 h_2=-h(n\ell-m^2).
\]
Choose smooth compactly supported functions $d_i(r)$, $i=0,1,2$, equal to $r^i/i!$ on an open neighborhood of zero. On the new collar prescribe
\[
 P(r,w)=p(r)+d_0(r)[h(w)-p(0)]+d_1(r)[h_1(w)-p_s(0)]
                  +d_2(r)[h_2(w)-p_{ss}(0)].
\]
Thus $P,P_r,P_{rr}$ have the exact measured boundary values. Require $P>0$. For the metric $dr^2+P(r,w)^2dw^2$, the orthonormal frame $\partial_r,P^{-1}\partial_w$ has $\nabla_r e=0$, $\nabla_e\partial_r=(P_r/P)e$ and $\nabla_e e=-(P_r/P)\partial_r$. These identities allow arbitrary angular dependence of $P$. They give $K=-P_{rr}/P$.

If $K<0$ and $\ell$ is separated from zero on the boundary, the two Codazzi evolution equations on this side are
\[
 m_r=(n_w-2P_r m)/P,\qquad
 \ell_r=(m_w+P_r(n-\ell))/P,\qquad n=(K+m^2)/\ell .
\]
The two speeds of the differentiated flux are $(m\pm\sqrt{-K})/(P\ell)$ up to their order. Thus this is a smooth strictly hyperbolic two-field Cauchy problem locally at the entire compact rim. Smooth local existence follows from the one-dimensional characteristic Cauchy theorem. Larger widths require control of the solution and its derivatives. For any such solution develop
\[
 F_r=T,\quad T_r=nN,\quad e_r=mN,\quad N_r=-nT-me .
\]
The angular frame equations on the rim are $T_w=P_r e+PmN$, $e_w=-P_rT+P\ell N$, $N_w=-P(mT+\ell e)$, and $F_w=P e$. They hold by the boundary definitions. Gauss and Codazzi give compatibility of the two frame systems. Their angular defects solve homogeneous radial linear equations, so they remain zero. In particular $F$ is a single periodic position with the specified first and second form.

## Returning to the original material labels

Use a separate compact cutoff in the original $t$ coordinate. Write $D=A-a^2nN-2acT_u-c^2\gamma_{uu}$. It is tangent by the definition of $n$. Choose $r(t,u),w(t,u)$ so that
\[
 (r,w)|_0=(0,u),\quad (r_t,w_t)|_0=(a,c),\quad
 (r_{tt},w_{tt})|_0=(D\cdot T,D\cdot e/h).
\]
For example add $(a-\lambda(0))d_1(t)+(D\cdot T-\lambda_t(0))d_2(t)$ to $s(t)$ and $c d_1(t)+(D\cdot e/h)d_2(t)$ to $u$; here the two cutoff functions have their defining jets in the $t$ variable. Keep the map orientation preserving. Its Jacobian on the boundary is $a>0$. On a full annulus it suffices to verify positive determinant throughout with the two boundary circles mapped to themselves in the normalized radial coordinate and with the prescribed degree one. The local inverse theorem and the proper covering degree then give a global diffeomorphism.

The composition $Y=F(r(t,u),w(t,u))$ has boundary $Y=\gamma$, $Y_t=V$ and $Y_{tt}=A$ as exact angular functions. Its two angular derivatives and mixed derivative therefore agree with the same hard position. Where both cutoffs have vanished, and $r$ lies beyond the support of the radial correction in $P$, its metric equals the specified rotational metric. This last statement requires the Cauchy development to reach that region. The cutoffs can create a curvature sign switch earlier, which must be detected.

Relative to the original target the exact metric of this collar is $J^\top J$ in its orthonormal basis, where
\[
 J=\begin{pmatrix}r_t/\lambda&r_u/p(s(t))\\ P w_t/\lambda&P w_u/p(s(t))\end{pmatrix}.
\]
Consequently $\|J-I\|_{\rm op}\le d$ implies relative error at most $2d+d^2$. Individual values of $P-p$ at the rim do not control this norm. The entire cutoff band and the two coordinate columns enter the test. A single nonrotation-invariant collar with a positive error produces a candidate for the specified finite tolerance. A sequence for one fixed rotational metric requires separate control tending to zero in this band and on the preserved hard piece. A fixed instance with nonzero error cannot supply that sequence by refining the exterior discretization.

This construction supplies the physical and intrinsic Cauchy data that the finite field needs before a complete static annulus can be tested. It gives no independent bound on the principal curvatures outside its certified range, on cross-collar normal balls, or on a closed surface's reach.
