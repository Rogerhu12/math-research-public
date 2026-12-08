# Recovering the physical second derivatives on a fixed sphere of positive linear orbits

Let $A$ be constant symmetric positive definite. After translation set its center to the origin. Let an oriented closed material sphere have a $C^1$ immersion $Y$, with consistent unit normal $N$ of class $C^1$ in the material coordinate. Assume the continuous inequality $N\cdot AY>0$. The normal graph after an oriented tangent-plane support change provides one source of such data. Here the shape operator is $B=dN$, so the normal part of an acceleration is $-\langle B Y_i,Y_j\rangle$.

For $X\ne0$ the scalar equation $|e^{-lA}X|=1$ has precisely one real root. The squared norm is strictly decreasing, and its derivative at the root is $-2q\cdot Aq<0$, where $q=e^{-lA}X$. Thus $\pi(X)=q$ is smooth, with kernel of its differential equal to the line spanned by $AX$. The restriction $\pi\circ Y$ is a local $C^1$ diffeomorphism by the transversality assumption. Compactness and connectedness make it a covering of the entire unit sphere. The unit sphere is simply connected, so the covering has one sheet. In particular $Y$ is embedded. In this coordinate the same image has position $X(q)=e^{l(q)A}q$ and $l$ is initially $C^1$.

Choose normal coordinates of the unit sphere at the evaluation point, with orthonormal vectors $T_i$ there. Set $D=e^{lA}$, $w=N\cdot AX$. Differentiating the tangency equations gives
$$
 l_i=-N\cdot DT_i/w,\qquad X_i=DT_i+l_i AX .
$$
The right member defining $l_i$ is $C^1$ in an ordinary smooth chart, including across overlaps. This proves $l,X\in C^2$ with the stated initial regularity. The frame at each sample may be chosen independently. Put
$$
 U_{ij}=-\delta_{ij}X+l_i A DT_j+l_j A DT_i+l_i l_j A^2X .
$$
Then the actual coordinate second derivatives are
$$
 l_{ij}=\frac{-\langle B X_i,X_j\rangle-N\cdot U_{ij}}w,\qquad
 X_{ij}=U_{ij}+l_{ij}AX .
$$
All six entries are derivatives of the displayed global position. No second derivative of the old normal or of the old material registration is needed. For an old world velocity $V$, the forward registration is computable at the same world point by
$$
 d l(V)=\frac{q\cdot D^{-1}V}{q\cdot Aq},\qquad
 d\pi(V)=D^{-1}V-d l(V)Aq .
$$
If $J$ is this differential applied to the original material tangents, the original Gram is $J^T G_q J$. Conversely a specified comparison tensor $H$ in that material gives $J^{-T} H J^{-1}$ in the new sphere frame. Both generalized eigenvalues of the actual and comparison tensors are therefore unchanged. For an old chart known only in $C^1$, this transferred target is initially continuous. A claim about a differentiable target or an exact material solution requires its own regularity argument. A reference sphere of any fixed radius $s>0$ has the same construction with unit coordinate $q=e^{-lA}X/s$ and $D=s e^{lA}$. Choosing its diameter on the physical scale improves numerical conditioning for anisotropic $A$. The global chart is valid on a given surface once positive support is proved on its whole domain. A positive minimum sampled at finitely many points gives the corresponding local numerical reconstruction.

## Physical directions with support in world balls

Let $F$ now be such an embedded $C^2$ surface and $K$ its prescribed closed material portion. For any $C^2$ scalar $v$ with compact support in $M\setminus K$, the world function $v\circ F^{-1}$ extends to a compactly supported ambient $C^2$ function whose support has positive distance from $F(K)$. Indeed, on each of finitely many patches the tangent-plane projection has a $C^2$ inverse. Composing with that inverse extends the function constantly in the fixed transverse direction. A finite partition of unity, and a cutoff equal to one near its support on the surface, give the required extension. Embeddedness and compact support inside the free region provide the positive distance used in choosing the patches.

Convolve the extension with the radial kernel proportional to $(1-|x|^2)_+^5$ at successively smaller radii. Its mollifications converge in $C^2$. At any fixed radius finite Riemann sums converge with both derivatives, by uniform continuity of the translated kernel and its first two derivatives on the common compact set. Their constituent balls can all retain strict distance from $F(K)$. After restriction to $F$, finite sums of ambient ball functions therefore approximate $v$ in $C^2$. Spatially separate surface patches can receive independent displacements even when their oriented tangent planes agree. The statement permits centers anywhere in the ambient neighborhood. A prescribed finite bank with all centers on the surface has only the directions it actually contains.

For every such scalar $u$, the position $F_u=e^{uA}F$ has exactly the same orbit coordinate $\pi(F_u)=\pi(F)$, including on arbitrary-amplitude updates. For regular small changes its tangent planes and curvature follow from differentiating this single position. The initial positive support also yields a formula for testing the new offset. Write $a=N\cdot A F$, $b=AF-aN$ and $v=\nabla_F u$. Then $M=e^{-uA}[(1+b\cdot v)N-av]$ is perpendicular to $dF_u$ and $M\cdot AF_u=a$. Thus the outward normal is $M/|M|$, with no smallness assumption on $u$. The exact inward-offset condition is $a|M|>rM\cdot A M$. For any unit test vector $Z$ the sufficient inequality $aZ\cdot M>rM\cdot A M$ agrees with the exact value at a reference state where $Z=M/|M|$. Quantitative diameter, inward-offset support, focal and common-metric requirements remain checks on the changed surface. The original open seat remains fixed if $u$ vanishes there. Its exact material clock in unit-sphere coordinates is $\pi(\Gamma(s)+y e_y)$. Comparison against a standard latitude density without this registration would test a different material action. The relative approximation statement gives a complete family of free local physical variations inside this fixed gauge. It grants neither an admissible minimizer nor an isometric cap.

## The realized 53rd upper cap and the literal waist

Run 48177515208, job 147871374548, restored the actual 43rd physical shape. Of 27,456 over-curved stations, the 765 spatial functions (including directional quadratic Hessian functions) reached 27,172. The maximum on the uncovered stations was 1.04118138484. Ten accepted positive-flow changes reduced the two-sided peak from 1.08394735795 to 1.08077145840 on 110,336 stations. The fixed material tensor log error changed from .29888194870 to .29878212609. Refitting the circle averages on that same last shape gives .29868851627. The diameter proxy was 9.54003879514 and the minimum inward flow support was .13697618658. The independent focal derivative check differed by $4.22\,10^{-12}$.

At the last shape the recovered first and second tangent identities differed by $2.34\,10^{-15}$ and $7.33\,10^{-15}$, and the relative reconstruction of the old Gram by $2.60\,10^{-15}$. The largest discrepancy between the two generalized logarithmic spectra was $1.55\,10^{-14}$. The sample orbit coordinates changed by at most $6.67\,10^{-16}$ across ten exponential changes. On 16,640 separate cylinder stations the literal material clock had a Gram discrepancy below $2.14\,10^{-14}$. These are numerical identities in the sampled physical charts. The curvature peak remains above one. The upper-cap scatter approaches a material polar radius of .00008; the full-cap clock solver handles the polar node separately using its Cartesian coefficients.

Source `c44f723a248170ad4eeb183d1d9b3e37608f244b`, trigger `11be2159071d529800cc8dad5a749144934b67f7`, archived native artifact 16224108876 (32,361,548 bytes, SHA256 `75fade655b80f333ad044339bf07096298d6ad83b93ffbe89258b6b112080b7e`). The artifact contains the physical second derivatives, sphere coordinates, the comparison tensor in both frames, the true waist, and the coefficients of every new world step.
