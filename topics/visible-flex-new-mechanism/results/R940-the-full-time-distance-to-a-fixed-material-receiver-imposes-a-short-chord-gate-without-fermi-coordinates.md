# A material subset's full-time separation imposes a coordinate-free short-chord gate

**Status: proved.** This necessary condition applies to a general material metric. A global Fermi coordinate, a chosen meridian length and a known material label at the nearest point of the receiver are not required.

## Statement

Let $M$ be a compact connected manifold, $\Gamma\subset M$ a nonempty compact material subset, and $F_t:M\to\mathbb R^3$ a family of embeddings. Suppose one metric $g$ satisfies

$$
 (1-\epsilon)g\le F_t^*\langle\ ,\ \rangle\le(1+\epsilon)g,
 \qquad 0\le\epsilon<1
$$

for every time. Fix a base time $\sigma$ at which $\operatorname{reach}(F_\sigma M)\ge r>0$. For each time choose any known ambient set $A_t$ containing $F_t(\Gamma)$. For $p\in M$, put

$$
 V(p)=\sup_t\operatorname{dist}(F_t(p),A_t),\qquad
 \xi=\sqrt{\frac{1-\epsilon}{1+\epsilon}},\qquad
 a_\sigma(p)=\operatorname{dist}(F_\sigma(p),F_\sigma(\Gamma)).
$$

Then

$$
 a_\sigma(p)\ \ge\
 2r\sin\left(\min\left\{\frac{\pi}{2},\,\frac{\xi V(p)}{2r}\right\}\right). \tag{1}
$$

In particular, $\xi V(p)\ge\pi r$ forbids every initial chord of length less than $2r$ from $p$ to this receiver. The material point attaining the initial minimum may be completely unknown.

## Proof

Write $G_t=F_t^*\langle\ ,\ \rangle$, and use the same symbols for the associated length distances. The spectral metric bounds give, for every rectifiable material path and hence for distance to the same subset,

$$
 d_{G_t}(p,\Gamma)
 \le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,d_{G_\sigma}(p,\Gamma).
$$

Since $A_t$ contains the realized material subset, ambient distance to $A_t$ is at most ambient distance to $F_t(\Gamma)$ and at most intrinsic distance $d_{G_t}(p,\Gamma)$. Taking the supremum proves

$$
 d_{G_\sigma}(p,\Gamma)\ge \xi V(p). \tag{2}
$$

If $a_\sigma(p)\ge2r$, (1) is immediate. Otherwise compactness supplies a minimizing label $q\in\Gamma$. The positive-reach chord-to-length inequality gives

$$
 d_{G_\sigma}(p,\Gamma)
 \le d_{G_\sigma}(p,q)
 \le 2r\arcsin\frac{a_\sigma(p)}{2r}.
$$

Combining with (2) shows first that $\xi V(p)<\pi r$. The sine function is increasing on the resulting argument interval, so inversion proves (1). In the boundary case $\xi V(p)=\pi r$, the assumption $a_\sigma(p)<2r$ is already impossible. This proves all cases.

The only external ingredient is the sharp reach comparison in Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology 3 (2019), 29–58, Theorem 1 and Lemma 3, [DOI and primary full text](https://link.springer.com/article/10.1007/s41468-019-00029-8). The proof above is a direct application to one fixed material subset across the whole time family.

## Planar and cylindrical receiving curves

If the actual receiver lies in a plane with unit normal $e_t$ and equation $e_t\cdot x=h_t$, one may use

$$
 V(p)=\sup_t |e_t\cdot F_t(p)-h_t|.
$$

No correspondence of positions along the receiver is needed; it is enough that it remains the same material subset. If the entire geometric curve is known, using that curve itself as $A_t$ usually gives a stronger bound. For a circular receiver with center $c_t$, radius $a$ and plane normal $e_t$, the exact squared distance is

$$
 \left(\sqrt{|F_t(p)-c_t|^2-
        (e_t\cdot(F_t(p)-c_t))^2}-a\right)^2+
        (e_t\cdot(F_t(p)-c_t))^2.
$$

The conclusion applies separately to every fixed material circle of an exact straight cylinder. It does not assume that shortest paths stay in that cylinder. A freely reselected geometric cross-section at each time is not automatically one fixed material subset and cannot be substituted without establishing that identification.

## The current reflected-disk input

For the real outer d025-c040 disk, the fixed weak $+x$ material label becomes a strong-axis label at the quarter phase. Its directed terminal height is greater than $.84124137$. A receiver that remains in the horizontal plane $z=-.8214752+\ell$ therefore has

$$
 V(p)>.84124137+.8214752-\ell.
$$

At $r=.410$ and the requested $\epsilon=10^{-6}$, the right side after multiplication by $\xi$ exceeds $\pi r$ whenever $0\le\ell\le .3746$. Thus every such fixed material receiver circle must remain at least $.820$ from that true weak-axis label in the initial image. The opposite weak-axis label gives the same restriction.

The numerical constants here use the existing directed axial enclosure, not a new disk integration; it is recorded in [the working reflected double](R940-the-true-positive-exit-disk-and-its-horizontal-reflection-retain-a-working-radius-and-eight-marked-displacements-on-a-fixed-nonradial-collar.md). Formula (1) continues to give a nontrivial lower bound above this level. It is a genuine common-metric gate for general connecting annuli, whereas the earlier uniform-width $W>2.644$ calculation additionally assumes the specific global Fermi cylinder.

This test does not construct a bridge and is not counted as completion of the surface problem. It will be used while changing the actual receiving band and the actual intervening geometry.
