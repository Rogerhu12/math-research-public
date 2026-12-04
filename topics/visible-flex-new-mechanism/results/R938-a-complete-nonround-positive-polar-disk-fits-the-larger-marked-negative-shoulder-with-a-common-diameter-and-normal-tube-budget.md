# A complete nonround positive polar disk within the larger marked shoulder budget

Fix $S=0.94$, $h=0.47$, $\alpha=0.72$, $1.43\le H\le1.50$ and $r=0.339$. Use the exact larger relieved waist and its two negative shoulders of width $0.30$ from [the hard-piece construction](R938-a-larger-relieved-waist-and-its-complete-negative-shoulder-pay-the-material-amplitude-of-every-thick-completion.md). There is a complete regular positive cap on $0\le\rho\le S\alpha=0.6768$, with its weak meridian on the long mirror of the waist. Together with the reflected cap and the original shoulders, these hard pieces have diameter below $3.366<10r$. Their signed normal offsets through distance $r$ are injective, and the two ordered tangent balls of radius $r$ on each cap clear all other hard pieces. The space between each cap and its shoulder still requires a registered annulus.

## Physical disk and metric

Set $\beta=\rho/S$ and define
$$
 \sin\eta=\sin\beta\cos u,\qquad
 \lambda=\operatorname{atan2}(\sin\beta\sin u,\cos\beta),\qquad
 \psi=\lambda/h,\qquad d(\eta)=\sqrt{1-h^2\sin^2\eta}.
$$
Write $E(\eta\mid h^2)=\int_0^\eta d(t)\,dt$. In the common world coordinates put
$$
 X=\big(S E(\eta\mid h^2),\;Sh\cos\eta\sin\psi,\;
            H-Sh+Sh\cos\eta\cos\psi\big),\qquad
 N=\big(h\sin\eta,\;d(\eta)\sin\psi,\;d(\eta)\cos\psi\big).
$$
Direct differentiation in $(\eta,\psi)$ gives $I=S^2(d\eta^2+h^2\cos^2\eta\,d\psi^2)$. The change from $(\beta,u)$ to $(\eta,\lambda)$ is the ordinary latitude-longitude identity on the unit sphere, so $I=d\rho^2+S^2\sin^2(\rho/S)du^2$. In Cartesian polar coordinates about the pole these maps are smooth, with initial unit radial tangent $(\cos u,\sin u,0)$ and pole normal $(0,0,1)$. The pair $(\eta,\lambda)$ is one-to-one on the disk as a material disk, with a single pole, and $|\psi|\le\alpha/h<\pi$. The complete material disk is embedded.

The principal curvatures in the meridian and circle directions of this surface of revolution about the horizontal axis are
$$
 k_\eta=\frac{h\cos\eta}{S d(\eta)},\qquad
 k_\psi=\frac{d(\eta)}{Sh\cos\eta}.
$$
They are unequal at the material pole and have product $1/S^2$. On the full band $|\eta|\le\alpha$, $1/k_\eta\ge S/h$ and $1/k_\psi\ge Sh\cos\alpha/d(\alpha)>0.348$. For the last inequality, $\cos(0.72)>0.751$, $\sin(0.72)>0.659$, and $d(0.72)<0.952$ suffice; the elementary alternating sine and cosine series give these rounded inequalities.

## Both ordered tangent balls and both offsets

Write $Y=S E(\eta\mid h^2)$ for the horizontal axis coordinate and $A=Sh\cos\eta$ for distance from that axis. At offset $t$ the coordinates are
$$
 Y_t=Y+t h\sin\eta,\qquad A_t=A+t d(\eta).
$$
For $|t|\le0.34$, $A_t>0$ and $\partial_\eta Y_t=S d+t h\cos\eta>0$. At fixed offset,
$$
 \frac{d A_t}{d Y_t}=-\frac{h\sin\eta}{d(\eta)} .
$$
This is strictly decreasing as $\eta$ increases. Every offset meridian is therefore the graph of a concave radial profile, and all its outward normals are the original $N$. For different azimuths, taking their cosine at most one preserves the corresponding support inequalities since $A_t>0$. In particular the inner offset centers $C=X-rN$ satisfy $(C(q)-C(p))\cdot N(q)\ge0$. Thus $(X(q)-C(p))\cdot N(q)\ge r$ for every ordered pair. The support inequality for $X$ itself gives $|X(q)-X(p)-rN(p)|\ge r$ for the exterior balls. Strictness for distinct points follows from strict concavity and the strict azimuthal cosine inequality on distinct rays.

At fixed $Y_t$, differentiating the radius with respect to $t$ gives $1/d(\eta)>0$. The admissible set of $t$ at any fixed axis coordinate is an interval because the two limiting heights $Y_t(\pm\alpha)$ are affine in $t$. Hence all of the offset maps together are injective on this band through $|t|\le0.34$. Restriction gives the claimed signed tube on the whole cap, including its edge.

## Registration, clearances and the remaining annulus

The upper cap has $z\ge H-Sh[1-\cos\alpha\cos(\alpha/h)]>H-0.431$. Indeed $\cos(0.72/0.47)>0.037$ and $\cos(0.72)>0.751$. The hard shoulders satisfy $|z|\le0.30$. Their vertical separation from the upper cap is consequently greater than $0.699>2r$, and the lower cap has the reflected bound. This checks both directed balls and disjoint normal-offset images across the different hard pieces. Its horizontal distance from the pole axis is at most $\rho\le0.6768$ by the actual unit-speed radial meridian, and $0<z\le H$. Thus $|X|\le\sqrt{1.50^2+0.6768^2}<1.647$. The earlier true shoulder bound $|X|<1.683$ proves the diameter claim on the union.

In the pole-to-shoulder direction, the two physical mirror traces at any $\rho=S\beta$ are
$$
 \begin{aligned}
 R_0&=S E(\beta\mid h^2),& H-z_0&=Sh(1-\cos\beta),&
 \theta_0&=\arcsin(h\sin\beta),&
 n_0&=h\cos\beta/[S d(\beta)],\\
 R_1&=Sh\sin(\beta/h),& H-z_1&=Sh[1-\cos(\beta/h)],&
 \theta_1&=\beta/h,& n_1&=1/(Sh).
 \end{aligned}
$$
At the cap edge $P_c=S\sin\alpha$, $P'_c=\cos\alpha$ and $K_c=1/S^2$. The outward normal and complete original-material two-jet are given by the single formula for $X$. At the shoulder edge the meridian direction reverses, so the annular terminal condition is $P'_j=-v_j$, with $K_j=-0.0484$ in the archived large-shoulder register. Matching the two true edges, keeping the annular diameter and all cross-piece contacts within the same budget, and attaining the same rotational metric on the remaining material annulus are outstanding. The waist already supplies the displacement greater than $1.1534$ and its focal diameter upper bound for a qualifying thick completion.
