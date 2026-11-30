# Changing the entire lower developed curve while keeping both quarter meridians isometric

Use the same fixed $g_\epsilon$, $\epsilon=1/4096$, and the same lower rounded quarter as in [the weak initial bend](R938-a-weak-initial-bend-with-one-direction-of-strain-on-the-complete-turned-back-sphere.md). Use $a=\epsilon+(1-\epsilon)S(t)$, and let $m(u)=\alpha(u)-\pi/2$, with the original turn of radius $.28$ and ramp width $1/256$. Start from the complete constant-strength shear seed in [the uniform shear construction](R938-uniform-shear-and-ramp-independent-second-derivatives-on-the-weak-sphere.md). In this result we change the shape of its lower developed curves. A whole ring has its correct material angular metric, and the two opposite meridians have their entire original first fundamental forms for a positive radial interval at the bottom. Their two material witnesses of the strong U remain available.

Write the original lower quarter parameter as $s=k_3-v$, and its unbent material radius and height as $R=1.005+c(v)$ and $h=j(v)$, with $0\le v\le k_3-k_2$. At fixed height the initial arclength coordinates trace the closed planar curve
$$
D(p)=(u+h\epsilon m(u),\,R\sin p),\qquad u=R\cos p .
$$
Every calculation below is on the material quarter, so smoothness uses $v$ itself and needs no inverse of $j$ at zero. Put $\chi(h)=1-S((h-.05)/.045)$, with the clipped quintic $S$, and $k=h\chi(h)(a-\epsilon)\pi/2$. Only $0<h<.095$ can change. Write $n=(\cos\theta,\sin\theta)$ for the outward unit normal of $D$, $t_\theta=(-\sin\theta,\cos\theta)$, and $H_0$ for its support function. The target developed curve has support
$$
H_0(\theta)+k f(\theta),\qquad f(\theta)=(21\cos(2\theta)-\cos(4\theta))/20 .
$$

### One closed convex curve on every affected radial level

Let $P'=1+h\epsilon\alpha'(u)$, $P''=h\epsilon\alpha''(u)$. Direct differentiation of $D$ in $p$ gives
$$
\det(D_p,D_{pp})=R^2(P'-RP''\cos p\,\sin^2 p),\qquad
|D_p|=R\sqrt{(P'\sin p)^2+\cos^2p}.
$$
Here $1.005\le R<1.312$. Since $\|\alpha'\|_\infty\le1/.28$ and $\|\alpha''\|_\infty\le(15/8)/(.28/256)$, on the affected levels the determinant divided by $R^2$ is between $.94$ and $1.06$ (even after replacing $|\cos p\sin^2p|$ by one). The speed is at least $R$. The global parameterization is embedded because $u\mapsto u+h\epsilon m(u)$ is strictly increasing, and its normal makes one positive turn. Thus its curvature radius $\rho_0=H_0+H_0''$ exceeds $R/1.06$.

The added radius is $kq(\theta)$, $q=f+f''=(-63\cos2\theta+15\cos4\theta)/20$. With $c=\cos2\theta$ the polynomial $(30c^2-63c-15)/20$ decreases on $[-1,1]$, giving $q\ge-12/5$. The new radius therefore satisfies
$$
\rho=\rho_0+kq>1.005/1.06-(12/5)(.095)\pi/2>.58 .
$$
An explicit target point at normal angle $\theta$ is $Z(\theta)=D(p(\theta))+k(f n+f't_\theta)$. Its tangent is $\rho t_\theta$. Positive radius and one full turn give a strictly convex closed curve: for each normal $n(\theta_0)$ its scalar product with $Z$ has derivative $\rho\sin(\theta_0-\theta)$, attaining its unique maximum at $\theta_0$. The circumference agrees exactly with that of $D$ since the integral of $q$ is zero. Its upper and lower semicircumferences from normal $0$ to $\pi$ and back agree separately for the same reason.

Match arclength starting at $p=0$ to obtain the entire new material curve. In the genuine original $p$ coordinate define
$$
S_0(p)=\int_0^p|D_\xi|\,d\xi,\quad
J(\theta)=-\frac{63}{40}\sin2\theta+\frac3{16}\sin4\theta.
$$
Take the unique increasing periodic lift $p'$ with $p'(0)=0$ such that
$$
S_0(p')+k J(\theta(p'))=S_0(p).
$$
The left derivative is $\rho\,d\theta/dp'>0$. The full increment equals $S_0(2\pi)$, and $p'(\pi)=\pi$. Write $(\ell,y')=Z(\theta(p'))$ and solve
$$
v_1+ha m(v_1)=\ell .
$$
The embedded spatial position is $(C_a(v_1)+hN_{a\alpha(v_1)},y')$. For each fixed $h$, $(\ell,y')$ are genuine arclength coordinates of the bent layer. Hence $|X_p|=|D_p|$ exactly on this complete ring. The elementary support perturbation and the two positive scalar inverses depend $C^2$ on the original material and on time. The given $C^2$ quarter and $C^2$ cutoffs suffice: its radial dependence enters through $R,h$ and the fixed smooth turn; the curve derivatives with respect to its independent angle are provided by the explicit formula.

### Both full material tangents at both meridians

At $p=0,\pi$, $f=1$, $f'=0$ and $J=0$. Where $h\le.05$ our two new developed positions are $(\pm(R+ha\pi/2),0)$ since $m(\pm R)=\pm\pi/2$. The final inverse therefore gives $v_1=\pm R$, with $y'=0$ on both meridians. Within each affine tail the spatial map of these entire radial material curves is a single rigid motion of its own initial meridian. Their radial lengths are exact. Their angular tangent points along $\pm e_y$ and has the original magnitude $R$ by the arclength equality. The new mixed product and the original mixed product at both meridians are zero. Thus all three material metric entries agree there, throughout this radial interval and at every time.

This uses a shape change of a whole developed ring. To see the limitation of a single planar motion, take any fixed $h>0$ in that interval. If the new ring uses $(\ell,y')=O(h)(w,y)+d(h)$ on the entire level, its metric mixed with the level tangent equals the original one only if the induced infinitesimal planar motion, including the two arclength-origin corrections, has vanishing tangential component there. On a circular arc lying in the original and target left affine tails write the input developed circle as $\xi=c+Rn(p)$. In the input frame this condition reads $(b+\omega J_0 Rn)\cdot J_0 n=0$ on an open angle interval, where $J_0$ is rotation by $\pi/2$, $\omega$ is the angular derivative of $O$, and $b$ is constant on that arc. The three functions $1,\sin p,\cos p$ are independent on every open interval. Thus $\omega=0$ and $b=0$. Applying the same reasoning on a right-to-right arc gives, by subtracting the two constant translations, $O(\epsilon e_1)=a e_1$. For $a>\epsilon$ this is impossible. This last assertion concerns constant strength $a$ on the levels in question and original point identification by that same planar motion; the positive construction has additional shape freedom.

### Completion on the same closed sphere

For $h\ge.095$ the added support vanishes, $p'=p$ and the position is exactly the constant-strength shear. The same holds for the unmarked flat lower disk with $h=0$. At the circle where it meets the lower quarter, $h=j(v)$ has $j(0)=j'(0)=j''(0)=0$, so the change from the shear is $h$ times a smooth bounded function and the two full material jets match. The three small negative marks retain their shear. At $t=0$ the entire sphere equals its original $F_\epsilon$.

The complete original geometry has no other positive level curve for $0<h<.095$. Indeed the two horizontal quarters rise above the flat ends by $j_e$ with $j_e>.29$, and the wall height decreases at each fixed $p$ to $j_e$ measured from the bottom, as in the [whole reference enclosure](R938-a-common-enclosing-ball-for-the-complete-initial-scale-four-sphere.md). The upper cap and upper quarter are higher still. Positivity of the developed radius therefore gives a simple level curve without other partners on that level. Distinct $h$ remain disjoint: project $C_a(v_1)+hN_{a\alpha(v_1)}$ to the supported convex offset $h_*=-.02$; the distance is $h-h_*$ and the foot gives $v_1$. On the unchanged portion use the original embedding. The normal-layer ambient chart and the simple level curves also give immersion on the open affected quarter: $j'(v)>0$ for $v>0$ and the $p$ derivative is nonzero. At the flat seam the two matching tangents give immersion directly.

The original two lower $5/32$ labels have $j<.042$ and lie on the two exact meridians. Their endpoint positions are the previously proved U positions, so the genuine two-label bound $\delta_{\rm mat}>.824$ survives, with the same $D_\epsilon<2.696$. The unchanged two distinguished mark centers have the same strictly changed chord as in the [nested construction](R938-nested-turning-curves-preserve-the-entire-upper-cap-and-the-lower-material-witness.md), giving $\delta_E>0$ for these mathematical seeds. The two exact radial meridians and the continuum of exact angular rows leave other radial and mixed rows, principal curvatures, and the complete ordered normal-ball inequalities open. A finite implementation requires the six derivatives of its own arclength primitive and cannot inherit the exact arclength conclusion from numerical inversion alone.
