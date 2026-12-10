# The belt's weighted radial flow extends to the complete supported caps

**Proved.** Let $A=\operatorname{diag}(1,1,\lambda)$ with $0<\lambda\le1$. A positive **ordinary** radial projection of the inward parallel at the rim is unnecessary. Let a symmetric upper cap have Gauss domain above the rim graph $\beta=b(\alpha)\in(-\pi/2,0)$ in longitude and latitude. Assume its inward centers $Y=X-rN$ are supported at their own normals, with nonnegative spherical radius tensor there; the centers extend continuously to the rim. Assume both vertical coordinate mirror symmetries, and for every rim point
$$
 Y_z>0,\qquad N\cdot A Y>0 .
$$
Then $N\cdot A Y>0$ throughout the cap. This applies to smoothed support constructions and to the [forced support of a positive radial disk](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md) under its stated hypotheses. Only the Gauss graph, symmetry and support assumptions are needed for this transfer.

Fix a horizontal unit direction $e$ and put $n(\beta)=e\cos\beta+e_z\sin\beta$. Write $Y_b$ for the corresponding rim center. Since $Y$ is the gradient of the homogeneous center support, on each compact interior arc
$$
 \frac{d}{d\beta}Y_z=\cos\beta\,Q_Y(n',n')\ge0 .
$$
In particular $Y_z\ge (Y_b)_z>0$. At a negative latitude, support of the current center over the fixed rim center gives
$$
 n\cdot A Y
 = n\cdot Y-(1-\lambda)\sin\beta\,Y_z
 \ge \cos\beta\,[e\cdot Y_b+\lambda\tan\beta\,(Y_b)_z]>0
$$
by the rim hypothesis and $\tan\beta\ge\tan b$. This also covers the equator.

At a positive latitude, comparison with the two coordinate reflections of the current center gives $n_xY_x\ge0,\ n_yY_y\ge0$. The vertical summand is strictly positive. At the pole use continuity of $Y_z$ and its lower bound along any one meridian. This proof does not require the center body to contain the origin. The lower cap follows by reflection in the waist plane, or by the same argument with reversed vertical coordinate.

## Global tube on the same positions

Suppose both caps and the joining belt give a connected closed oriented $C^2$ immersed sphere, with $r|\kappa_i|<1$ and with the same strict weighted inequality on the belt. For every $-r\le s\le r$,
$$
 X_s=X+sN,\qquad N\cdot A X_s=N\cdot A Y+(s+r)\,N\cdot A N>0 .
$$
Each signed parallel is regular with the same oriented normal. Every nonzero $x$ has a unique expression $x=\exp(t A)\omega$ with $|\omega|=1$ by strict monotonicity of $|\exp(-tA)x|$ from infinity to zero. The projection $x\mapsto\omega$ has kernel spanned by $Ax$. On each parallel it is a local diffeomorphism and hence a one-sheeted covering of the sphere, by compactness, connectedness and simple connectivity of the target. On any fixed flow line the uniquely selected parameter $t$ is differentiable in $s$ by the implicit function theorem, with
$$
 \frac{dt}{ds}=\frac{1}{N\cdot A X_s}>0 .
$$
This follows by taking the normal component and includes the change of material address along the selected line. Thus **all** the signed parallels are jointly injective, ruling out both same-offset collisions and collisions between different offsets. Every point within distance $r$ of the compact image has a nearest point, and every such nearest point supplies a representation on a normal segment in this injective family. The actual reach is at least $r$. The same argument is uniform under any sufficiently small $C^2$ perturbations preserving the two strict inequalities on a compact phase interval; no symmetry of the perturbed belt is needed.
