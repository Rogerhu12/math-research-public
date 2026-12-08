# R1453 — An isolated curvature level detects motion of the complete image

**已证明。** Let $F_t:M\to\mathbb R^3$ be a strong spatial-$C^2$ continuous family of embeddings of a compact closed surface, of any genus. Put $\Sigma_t=F_t(M)$ and $H=(\kappa_1+\kappa_2)/2$.

## Criterion and proof

Suppose a fixed material point $p$ satisfies:

1. $K_t(F_t(p))=k_*$ for every $t$.
2. $F_t(p)$ is isolated in the level set $\{K_t=k_*\}$.
3. $|H_t(F_t(p))|$ is nonconstant.

Then some $\Sigma_t$ is not congruent to $\Sigma_0$, even allowing reflections, and $\delta_{\rm E}>0$.

Indeed, the isolated points $A$ of $\{K_0=k_*\}$ are countable. Choose, for each, the first element of a countable topological basis which meets that level only at the chosen point. This assigns distinct basis elements to distinct points. If every image were congruent to $\Sigma_0$, an inverse congruence would send $F_t(p)$ into $A$, preserving $K$, isolation, and $|H|$. Consequently
$$
\{|H_t(F_t(p))|:t\in[0,1]\}
\subseteq \{|H_0(x)|:x\in A\}.
$$
The left side contains a nondegenerate interval by strong-$C^2$ continuity and the intermediate value theorem; the right side is countable. This contradiction needs no continuous choice of congruences.

The rigid-quotient Hausdorff infimum is attained: $O(3)$ is compact, and translations in a minimizing sequence are bounded for two nonempty compact surfaces. Zero minimum would be an actual congruence, so a noncongruent member gives strictly positive image distance. The distance to $\Sigma_0$ is continuous in $t$, by the triangle inequality and $d_H(\Sigma_t,\Sigma_s)\le\|F_t-F_s\|_\infty$. Thus noncongruent times contain a nonempty relative open interval, including a rational time. No quantitative lower bound is asserted.

## Isolated closed components

The same argument applies to a fixed material circle $\Gamma$ if $F_t(\Gamma)$ is a relatively open connected component of $\{K_t=k_*\}$. These components are pairwise disjoint nonempty relatively open sets in a second-countable space, hence countable. Any continuous nonconstant congruence-invariant scalar of the distinguished curve gives the contradiction. For example,
$$
J(t)=\int_{F_t(\Gamma)} \mathrm{II}_t(T,T)^2\,d\ell
$$
is continuous under strong $C^2$ convergence and invariant under reflections. Here $T$ is the unit tangent; squaring removes the normal-sign choice. An annular neighborhood in which $K=k_*$ exactly on that complete circle establishes the required isolation. This does not follow merely from a constant-$K$ band.

## Actual R1421 polar disk

Retain an open polar neighborhood of [R1421](R1421-an-explicit-finite-bending-of-a-nonconstant-positive-disk.md), at fixed scale $\mu>0$, with positive continuous nonconstant ellipticity $a(t)$. Its true material metric and curvatures are
$$
g=4\mu^2(1-|z|^2)^2|dz|^2,\qquad
K(z)=\frac1{\mu^2(1-|z|^2)^4},\qquad
|H_t(0)|=\frac{a(t)+a(t)^{-1}}{2\mu}.
$$
The pole is isolated in the level $K=1/\mu^2$. Its principal curvatures have the same sign and absolute values $a/\mu,1/(\mu a)$. Constant $a+a^{-1}$ permits at most two positive values of $a$; continuity would then make $a$ constant. The criterion applies to **every closed embedded extension** of this hard disk. Other points with the same $K$ or $H$ need not be excluded.

In particular [R1452](R1452-two-active-polar-disks-on-one-thick-marked-sphere-family.md) has positive image displacement from its moving northern pole. Any future annulus retaining that hard polar family inherits this qualitative conclusion, without middle-member symmetry or labels. Its own diameter, material-displacement ratio, reach and whole common metric still require proof. Bare reparametrization with constant pole $|H|$ does not meet the hypotheses.
