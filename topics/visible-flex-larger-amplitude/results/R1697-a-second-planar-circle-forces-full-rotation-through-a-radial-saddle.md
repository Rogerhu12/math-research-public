# R1697. A second planar circle forces full rotation through a radial saddle

Retain the $C^2$ immersion and radial metric of [R1696](R1696-one-sign-meridional-curvature-fixes-a-negative-annulus-from-a-planar-circle.md), starting inward at a complete planar circular first jet. Thus $p=r_s$, $p(0)=-1$, $r>0$, $P=r r_{ss}>0$ on the open annulus, $P$ locally Lipschitz in its interior, and $T=r^2P$ strictly increasing on some initial collar. **Drop the sign hypothesis on the second form altogether.**

With orthonormal second form entries $l,m,n$, let
$$
                   X(s,u)=\int_0^s r l\,d\sigma .
$$
There is the following alternative.

* The whole annulus is the registered surface of revolution (1) of R1696.
* On **every** subsequent parallel, $X$ assumes strictly positive and strictly negative values. The same holds for any simple closed curve in the open annulus separating the two ends, including a nonparallel one.

In particular, if at the other end one has a regular $C^2$ boundary circle with $m=0$ identically, only the first case is possible. Two planar circular ends therefore force coaxiality, the exact common angular registration and the meridian height separation $\int\sqrt{1-r_s^2}\,ds$. No mutual pose, separation, relation of radii or smallness of the proposed motion is assumed. In fact a single interior parallel with zero mixed form everywhere suffices. No endpoint derivative of $P$ is needed.

## Preventing a reversal in the interior

By Codazzi and Gauss as in R1696,
$$
        X_s=r l,\qquad X_u=r^2m,\qquad
                  X_s=0\quad\Longrightarrow\quad |X_u|=\sqrt T.       \tag{1}
$$
In particular this $C^1$ function has no critical point in the interior. At the initial circle it is zero. If a separating curve carries only nonnegative values, $X$ is strictly positive in the open annular region between it and the start, by the minimum principle for a function without interior critical points. The same applies to a terminal boundary with such values. Reverse the normal if all signs are reversed.

Take $s_*>0$ so small that $X>0$ throughout $0<s\le s_*$ and $T$ is strictly increasing there. Choose
$$
                   0<a<\min_u X(s_*,u).
$$
On nonnegative arguments take an increasing concave cutoff $G$ with $G'(x)>0$ for $x<a$ and $G'=0$ for $x\ge a$, for instance $G(x)=a^2-(a-x)_+^2$. Maximize the drop
$$
                    G(X(s,u))-G(X(t,u))
                        \quad(0\le s\le t\le s_*,\ u\bmod 2\pi).
$$
If the maximum were positive, $0<s<t<s_*$ and $X(t,u)<a$. Hence $X_s(t,u)=0$. By (1), $|X_u(t,u)|=\sqrt{T(t)}>0$. The angular derivative condition at the maximum is
$$
         G'(X(s,u))X_u(s,u)=G'(X(t,u))X_u(t,u).
$$
In particular the first point cannot be on the flat part of the cutoff. Thus $X_s(s,u)=0$ too. Since $X(s,u)>X(t,u)$, concavity gives
$0<G'(X(s,u))\le G'(X(t,u))$. But (1) gives
$$
             |X_u(s,u)|=\sqrt{T(s)}<\sqrt{T(t)}=|X_u(t,u)|.
$$
This contradicts the angular derivative condition. The cutoff is important because an unrestricted maximum could occur at the artificial upper edge of the short collar.

It follows that $G(X)$ is nondecreasing on every meridian there. By uniform continuity, a full smaller collar has $X<a$, so $X_s\ge0$ there. Now the one-sign theorem R1696 applies even if $X_s$ vanishes on a nonempty set. This proves the alternative. At a boundary where $m=0$, $X$ is constant by (1). A planar first jet necessarily gives $m=0$, because the normal is constant along that circle. This proves the boundary assertion.

## Consequence for the two-sign torus

Take the general intrinsic torus in [R1688](R1688-a-support-plane-and-a-sharp-height-defect-on-both-parts-of-a-closed-torus.md) with one strictly positive and one strictly negative annulus, **without** assuming equality of the two meridional heights. Suppose $r^3r_{ss}$ is strictly increasing in the inward distance from at least one rim of the negative annulus on some short collar and $P$ is locally Lipschitz on the open negative interval. At either rim the direction into the negative part has radial derivative $-1$. R1688 gives circular planar first jets at both rims from the positive side. Applying the present argument determines the entire negative part as well. Hence any spatial $C^2$ embedding requires **equality** of the meridional heights and zero twist. The material registration is unique up to one ambient isometry.

This includes a simple zero with a continuously differentiable curvature through the rim and the specified sign change, and also arbitrarily flat strictly increasing onsets. It does not require the embedding to be smooth at the transition. The smooth precedent for this application is discussed in R1688. A nonmonotone onset, intermediate changes of curvature sign, or the absence of a radial metric can defeat the stated hypotheses. The oscillation alternative applies only as far as the connected negative annulus reaches.
