# R9020：真实赤道的精确位置迹核、锁二jet障碍与38f全圈全时Gauss界

**已证明，限文中固定母场和明确实际子场。** 有限数值优化与独立全域采样在引用note中标明，不作为连续域结论。

# The clamped equatorial two-jet, its exact position-trace kernel and a real 73-frequency successor

The earlier fixed-53d branch set every native quintic control whose closed support touches $q=1/2$ equal to zero. Here $q$ is continuous normalized true meridian arclength through the seam between the two curved charts. On actual d97e5482 all nine such controls, zero-based rows 252 through 260, vanish at every angular frequency and time slot. Therefore its entire added equatorial spatial two-jet vanishes. This remains so for any other native field subject to the identical nine-row constraints, with the same underlying 4492 physical parent and the same 53cc registration.

At the true equator, curved chart 0, material $v=1$, body longitude zero, direct interval jets give $-.856169313<K_g<-.856160175$ and $-1.221651450<K_X<-1.221556435$ throughout the time interval. Consequently no field in this clamped class is an exact realization of this fixed metric. At fixed time the strict gap also excludes a sufficiently small immersed spatial $C^2$ neighborhood of the stated field. The closure conditions and the visible-material requirement do not require this full two-jet clamp.

## The genuine seam freedom

The same single global Fourier/quintic correction is used on both sides of the true equator. Outward coordinates on both charts point away from the seam; their signed common meridian coordinate $q$ crosses $1/2$. Its spatial radius is computed using the true meridian integral. Degree five with multiplicity three gives $C^2$ across the knot. One-sided exact rational Bézier extraction in $q$ gives the following nonzero coefficients for the central point, with zero contributions from all other rows.

| Central native row | 255 | 256 | 257 |
|---|---:|---:|---:|
| Value | $1/6$ | $2/3$ | $1/6$ |
| First $q$ derivative | $-1280/3$ | $0$ | $1280/3$ |
| Second $q$ derivative | $2621440/3$ | $-5242880/3$ | $2621440/3$ |

The independently free profiles $(2,-1,2)$ and $(1,0,-1)$ span the entire exact zero-value trace, since there is precisely the relation $c_{255}+4c_{256}+c_{257}=0$ per angular scalar. The even profile fixes the first derivative and changes the second; the odd profile changes the first derivative. The physical correction in this note uses the even profile. Its amplitude is dyadic before multiplication by the integer pattern. The geometry consumer extracts both one-sided values, first derivatives and second derivatives with rational arithmetic at every native Fourier component of every time block, checks their equality, and checks that the value is exactly zero. It does not require either transverse derivative to vanish. A $C^2$ composition with the existing marking and rigid material phase preserves the same seam.

## A bounded physical second derivative

Let $V=X_x$, $U=X_u$, $n=V\times U$, $S=n\cdot n$, $L=n\cdot X_{xx}$, $M=n\cdot X_{xu}$ and $H=n\cdot X_{uu}$ on the incoming equator. The full-angle all-time directed enclosure of the chart-0 $H$ is contained in $[-12.691909,-2.686774]$ with the specified coordinate orientation. Thus the angular normal section is separated from zero. For a physical correction that fixes the equator value and first jet, the change of Gaussian curvature is exactly $H(n\cdot\Delta X_{xx})/S^2$. The shortest Cartesian vector giving the target curvature at a given longitude is
\[
 \Delta X_{xx}=n(K_g-K_X)S/H.
\]
Fit all three components of this vector in the actual cyclic Cartesian angular basis. Fitting only its scalar normal projection with tiny regularization produced the 77946a38 probe with scalar increment .00194311; the stronger regularization probe 9f829dac reduced that increment to .00000334684 but retained a .117352 held-out angular curvature error. Neither scalar fit is used as the parent of the vector fit.

The vector fit prolongs all 37 incoming harmonics to degree **73** by exact zero insertion. On 513 cyclic angular ordinates it fits the vector with a ridge $10^{-6}$ times its largest singular value, then writes the actual native dyadic controls. The largest physical scalar coefficient change is .00000202635. On 1031 independent shifted sector angles the observed maximum curvature error falls from .36534947157 to .00167040965.

For the actual **38f43166** position, the equator has a rigorous **all-angle, all-time** estimate
\[
 \sup_{t,u}|K_X(1,u,t)-K_g(1)|<.00183558469.
\]
The verifier uses the exact identity $q=1/2$ on the true seam. For each time the unnormalized numerator $(LH-M^2)-K_g S^2$ is a trigonometric polynomial of degree at most $8(d+1)$ with $d=75$ the maximum physical angular degree in the aggregate. It applies trigonometric Bernstein's second-derivative inequality at 6144 full-circle ordinates with cyclic symmetry, and separately bounds $S$ below by 13.13048. Directed bounds hold for the complete convex hull of the actual time controls. At body longitude zero the new actual curvature still lies between −.855077219 and −.854983263, so the equator has not been exactly repaired by this finite-frequency field.

The true closed trajectory is $C^2$ in space, embedded at every time, and preserves every original equatorial witness position. Its own chord transfer gives $D<3.695445146$, $\delta_{\rm mat}/D>.05012116938$ and endpoint image witness $>.15772870472$. The eleven retained complete spatial grids at nine time phases observed full Gram 1641.40648968 ppm, largest absolute principal curvature 2.675261725 and largest absolute Gauss mismatch .23279365491. The last maximum has moved off the equator. Own reach and full-domain isometry remain open.



## 验证来源

[完整复算note](../notes/2026-12-02-fdae-fixed-equator-trace-and-full-angular-gauss.md)给出真实旧场d97e、实际38f、两种未采用标量探针的身份与区别、五个新源完整SHA，以及精确单侧迹提取、全圈全时有向检查和自身全时闭几何的全部命令。

位置迹限制只是当前数值子空间的选择。解除横向二jet并未解该曲线的切向Gram；固定整圈位置并不是本题可见材料的必要条件。后续必须同时检查并按需解除它。
