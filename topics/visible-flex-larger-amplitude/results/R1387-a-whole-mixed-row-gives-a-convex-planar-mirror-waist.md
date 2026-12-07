# R1387 — A whole mixed-curvature row gives a convex planar mirror waist

**Status: proved.** Session Astra-larger-6b811939-20261207, 2026-12-07. This registers the complete proof first recorded in the [shoulder and cap note](../notes/2026-12-07-true-hard-shoulder-and-whole-cap-matching.md).

Let a regular oriented $C^2$ isometric immersion $F$ of a complete polar disk have metric $ds^2+r(s)^2dq^2$, where $s$ increases from the regular pole to the rim $s=S$, $r'(0)=1$, $r(S)>0$ and $r'(S)=0$. The angle $q$ has period $2\pi$. Assume $K(S)<0$ and write $e_s=F_s$, $T=F_q/r$, $N=e_s\times T$ and $(\ell,m,n)=(II(e_s,e_s),II(e_s,T),II(T,T))$. Suppose the complete rim row $m(S,q)$ vanishes identically. If $\mathrm{TV}_{[0,S]}(r')<3$, then the physical rim is a simple strictly convex plane curve, and reflection across its plane produces a regular $C^2$ isometric immersion of the doubled disk. The variation hypothesis holds whenever the cap has one positive region followed by one negative shoulder with transition slope $-\sigma$, $0<\sigma<1$.

Indeed, the material Gauss formulas give
$$
 (e_s)_q=r'T+r mN,\qquad T_q=-r'e_s+r nN .
$$
At the rim $e_s=A$ is one constant unit vector. The entire rim $\Gamma$ lies in the plane $\Pi$ through $\Gamma(0)$ perpendicular to $A$, and $N=A\times T$ there. The identity $\ell n=K(S)<0$ makes $n$ nowhere zero and of one sign. Periodicity of both position and frame already holds for a genuine polar disk. In a construction by continuation from a cap, the flat Gauss–Weingarten connection transports this trivial Euclidean monodromy to each latitude. A projected Fourier row or a nonperiodic development does not provide this premise.

Orient $\Pi$ by $A$ and let $k$ be the turning number of the planar unit tangent. Then $k=(r(S)/(2\pi))\int_0^{2\pi}n(S,q)\,dq$, and the equatorial Gauss trace $N=A\times T$ has the same degree. Denote by $d_+,d_-$ the signed degrees of the disk Gauss map at regular values in the two open hemispheres centered at $A,-A$. More intrinsically these are the two integer coefficients of $N_*[D,\partial D]$ in $H_2(S^2,S^1)$, using the sphere orientation on both hemispheres. The boundary of the northern hemisphere has the positive equatorial orientation, and that of the southern hemisphere the opposite one. Thus $d_+-d_-=k$. Integration of the oriented spherical area form and the area formula give
$$
 2\pi(d_++d_-)=\int_D K\,dA=2\pi[r'(0)-r'(S)]=2\pi,
 \qquad
 2\pi(|d_+|+|d_-|)\le\int_D|K|\,dA=2\pi\,\mathrm{TV}(r').
$$
These statements hold for the $C^1$ Gauss map of a $C^2$ immersion. The equator has spherical area zero. Consequently $k$ is odd and $|k|\le\mathrm{TV}(r')<3$, so $|k|=1$. In the single-transition case the slope decreases from $1$ to $-\sigma$ and increases to $0$, giving variation $1+2\sigma$. A closed plane curve with nowhere zero signed curvature and total turn $\pm2\pi$ is the boundary of a strictly convex disk. Indeed the tangent angle is a global parameter modulo one turn, and each linear projection has exactly one maximum and one minimum. In particular each support line has a unique contact point, which also excludes self-intersections.

Let $J$ be reflection in $\Pi$. On the other half set $F(S+t,q)=J F(S-t,q)$. At the seam $F_q,F_{qq}$ are tangent to $\Pi$, $F_s=A$ is normal to it, $F_{sq}=0$, and $F_{ss}=\ell N$ is tangent to $\Pi$ because meridians are geodesics. These identities match positions, first derivatives and all three second derivatives with their correct reflection signs. The even extension of $r$ is $C^2$ by $r'(S)=0$. No condition on $r'''(S)$ or $\ell_s(S,q)$ is needed for a $C^2$ double. All assertions concern one true cap and its attached shoulder. The waist shape returned by $n$ must still furnish the material displacement and any moving circular sectors being used. Embeddedness and reach of the entire double, including possible intersections away from the waist, remain separate geometric tests.
