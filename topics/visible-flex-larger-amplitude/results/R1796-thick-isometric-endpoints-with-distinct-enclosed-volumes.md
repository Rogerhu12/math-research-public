# Thick, noncongruent, isometric endpoint spheres from a nine-parameter change of the physical metric

**Status: proved for the closed endpoint pairs.** The four mothers, the parameter $e=.332$ and the material labels are those of R1732 and R1736. Each admits an open set of isometric pairs with strict endpoint thickness and material margins. Enclosed volume distinguishes the two images for a punctured interval of explicit rank-one parameters and, locally, away from an analytic hypersurface. The finite intermediate fits are reported separately.

## 1. Exact endpoint metric

Write the two original maps on the common marked sphere as $P=X+Y$ and $M=X-Y$. R1732 gives $(dP)^TdP=(dM)^TdM=g$. Put $S\in\mathbb R^{3\times3}$ and define
$$
C=(I+SS^T)^{1/2},\qquad D=(I+S^TS)^{1/2},\qquad
P_S=CP+SM,\quad M_S=S^TP+DM .
$$
The singular-value decomposition gives $CS=SD$. Together with $C^2-SS^T=D^2-S^TS=I$, this implies
$$
(dP_S)^TdP_S-(dM_S)^TdM_S=(dP)^TdP-(dM)^TdM=0.
$$
These maps use the same material points at both endpoints. Constant matrices preserve their spatial $C^2$ regularity across the physical pole charts. For small $S$ the common form is positive definite by the derivative estimate below.

## 2. A closed ball of quantitative parameters

Fix the operator norm $\sigma=\|S\|\le10^{-4}$ and set $\eta=\sigma+\sqrt{1+\sigma^2}-1<.000100006$. For either endpoint use its original $g$-orthonormal frames. R1736 gives $D_0<3.3$, $\sup|S_{\rm shape}|<2.98$ and $p_W=(WF)\cdot n/(n\cdot Wn)>.334$ for $W=\operatorname{diag}(1,1,.12)$ and outward $n$. The two old images are congruent. Both are centrally symmetric about $0$ by $(x,q)\mapsto(-x,q+\pi)$, hence each lies in $B(0,1.65)$. The perturbation obeys
$$
|\Delta F|\le1.65\eta,\quad \|\Delta dF\|_g\le\eta,\quad
1-\eta\le s_{\min}(dF_{\mathrm{new}})\le s_{\max}(dF_{\mathrm{new}})\le1+\eta.
$$
Here the upper and lower derivative estimates hold at every material point. Since the initial connections of $P,M$ agree, both covariant Hessians in $g$ are exactly their respective normal-valued second forms. Testing the new Hessian against any $g$-unit tangent twice and the new unit normal gives
$$
\|S_{\mathrm{new}}\|\le 2.98(1+\eta)/(1-\eta)^2 .
$$
For a unit vector tangent to the new image, its component in the old normal direction has absolute value at most $\eta/(1-\eta)$. The normal taking the continuous orientation close to the old one therefore satisfies $|n_{\mathrm{new}}-n|<1.01\eta$ for $\eta>0$, by the half-angle formula. At $\eta=0$ the two normals agree.

Take $r_*=.33005$. The original numerator $(WF)\cdot n-r_* n\cdot Wn$ exceeds $.12(.334-r_*)=.000474$. Its change has absolute value at most
$$
[1.65+1.01(1.65+2r_*)]\eta<.000400 .
$$
In particular $p_{W,\mathrm{new}}>r_*$ and $\|S_{\mathrm{new}}\|r_*<1$. For completeness, for each $|t|<r_*$ the normal offset $F_t=F_{\mathrm{new}}+tn_{\mathrm{new}}$ is a regular immersion with the same oriented normal, transverse to the flow $\dot X=WX$ since $(WF_t)\cdot n_{\mathrm{new}}>0$. Its projection along those flow lines to the unit sphere is a local diffeomorphism. Every such line through a nonzero point meets the unit sphere once because $W$ is positive definite. Compactness and connectedness make the projection a covering, hence a diffeomorphism. At a fixed flow line the derivative of the flow parameter of this graph in $t$ equals $1/((WF_t)\cdot n_{\mathrm{new}})>0$. Thus all offsets jointly inject. A nearest point on the compact image within distance $r_*$ lies on such an offset, proving $\operatorname{reach}\ge r_*$ at each endpoint.

The new initial diameter is at most $3.3+3.3\eta$. The R1736 four-label lower bound on the uniform material displacement modulo all Euclidean isometries decreases by at most $3.3\eta$, since either endpoint moves each of its four marks by at most $1.65\eta$. In particular
$$
.664-3.3\eta>.2(3.3+3.3\eta),\qquad .33005>.1(3.3+3.3\eta).
$$

## 3. The two embedded images have different volumes

Choose $S=s e_1e_1^T$, $0<|s|\le10^{-4}$, and $c=\sqrt{1+s^2}$. Only the first Cartesian components change, to $c P_1+s M_1$ and $s P_1+c M_1$. Use the same outward material orientation $dq\wedge dx$ for both surfaces as in the meridian parametrization. At zero amplitude of $Y$, $X_q\times X_x$ points outward. The original endpoint parametrizations have this orientation by their true normal, also read off at the east equator where the equatorial angular tangent is east-to-north and the meridional derivative has positive height. The orientation persists throughout the small $S$ ball. Thus signed volume $\int F_1\,dF_2\wedge dF_3$ is true enclosed volume. Since $P,M$ originally have congruent images (quarter turn in the angle and ambient frame), their volumes agree. Hence the volume difference of the changed pair is
$$
2s\int \left[X_1(dX_2\wedge dY_3+dY_2\wedge dX_3)
             -Y_1(dX_2\wedge dX_3+dY_2\wedge dY_3)\right].
$$
In the R1732 signed meridian $x\in\mathbb R$, let $A=e r h/4$, $B_1=e b$, where $z'=Lr^2$, $r,h>0$, $L>0$. Then
$$
X=(r\cos q,r\sin q,z),\qquad
Y=\big(A(\cos3q+3\cos q),\,A(\sin3q-3\sin q),\,B_1\cos2q\big).
$$
Integrating the four displayed wedge terms in order over $q$ gives
$$
\tfrac\pi2(r^2 B_1)',\quad -3\pi rAz',\quad
-3\pi rAz',\quad \tfrac{3\pi}{2}(A^2B_1)' .
$$
The coordinate maps extend across both actual poles, with $r,A\to0$ and $B_1$ bounded. The derivative terms have zero integral. Consequently
$$
\operatorname{Vol}(P_S)-\operatorname{Vol}(M_S)
=-3\pi eLs\int_{\mathbb R} r(x)^4 h(x)\,dx\ne0 .
$$
The integral converges by the physical meridian tails and is strictly positive. Congruence under any element of $\mathrm E(3)$ preserves enclosed volume. For these two compact surfaces the infimum of the Hausdorff distance over ambient rigid motions is attained: bounded Hausdorff distance bounds translations, and $\mathrm O(3)$ is compact. Their image discrepancy is therefore strictly positive. More generally the signed difference is real analytic in the nine matrix entries and has nonzero derivative in $S_{11}$ at zero. In a neighborhood of zero its zero set is a regular analytic hypersurface, and every parameter off that set distinguishes the images.

R1780 supplies a marked movie on the **original** four mothers with the angular metric fixed. The endpoint deformation above changes the common physical metric and supplies actual noncongruent endpoint images. A closed movie preserving all three Gram entries of this changed metric still requires a separate construction.
