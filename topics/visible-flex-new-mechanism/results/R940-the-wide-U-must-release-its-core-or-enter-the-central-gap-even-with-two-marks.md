# The wide U must release its core or enter the central gap even with two marks

**Proved.** On the [wide U](R940-every-path-between-two-marked-points-of-a-wide-U-passes-the-chord-test-in-every-other-pose.md), all chords between marks of a width $.60$ annulus pass the source path test. Nevertheless two such marks force relative metric error greater than $.027$ on those carriers. Even allowing a shorter core and otherwise arbitrary changes to the target surface and to its labels, retaining just these two marks forces error greater than $.004$ under the two geometric exclusions below. The proof uses a lower bound for **every space curve** subject to the exclusions. It thus allows changes of the topology or the metric of the target disk outside the protected region.

## 1. The prescribed pair and a source path

Keep the notation
$$
 a=2.04,\quad b=1.005,\quad R=a+b,\quad r=a-b,\quad
 H=3.65,\quad e=.04,\quad Z=.30 .
$$
On the two opposite walls of the initial left leg use marks at $z=Z$ and
$$
                           y=H-e-\pi r>0 .
$$
The transverse path over the top on the constant-width reference has length
$$
                     2(2.49-Z)+\pi b<7.53731 .
$$
This uses the ordinary rounded top of a straight leg. In the last pose write the polar positions as $(-\rho\cos\theta,-\rho\sin\theta)$ in the lower half-plane. The outside and inside marks reach respectively
$$
          (\rho,\theta)=(R,\theta_*),\quad (r,\pi),\qquad
                         \theta_*=\pi r/R .
$$
Their $z$ coordinates remain $Z$. Indeed both marks travel an arclength $\pi r$ into the turn. We allow a source path of length less than $7.538$ and target points within $.001$ in space of the two stated positions. These conditions hold for sufficiently close smooth approximations in the cited result.

Let $C$ be the final planar spine with left length $e$ and right length $2H-e=7.26$. For $w\in[2.40,2.49]$ impose the following exclusions on the **target path** at every point $(x,y,z)$,
$$
 \begin{split}
  &\sqrt{x^2+y^2}\ge .90 \quad(y\le0),\qquad
                      |x|\ge .90\quad(y\ge0),\\
  &{\rm dist}((x,y,z),C\times[-w,w])\ge1 .
 \end{split}                                                            \tag{1}
$$
The first excludes a portion of the central gap and the second protects a rounded solid. The reference surface has margins $.135$ and $.005$ respectively even at $w=2.49$. Hence the smooth surfaces sufficiently close to it satisfy both. For $w=2.40$ one can change the target arbitrarily elsewhere while keeping the same lower bound below.

## 2. Coordinates on the entire admissible exterior

In $y\le0$ assign the planar point to the spine station at the same angle $\theta\in[0,\pi]$. In $y\ge0$ assign the corresponding leg at height $\min(y,L)$, where $L$ is its length. The sign of $x$ selects the leg. Write $p$ for the assigned planar station, and $l$ for horizontal distance to it. In a terminal part $y\ge L$ this distance is radial about the leg endpoint. In the turn it is $|\rho-a|$. Put
$$
             h=(|z|-w)_+,\qquad D=\sqrt{l^2+h^2}\ge1.
$$
The inequality follows by testing the assigned station in (1). Let $\alpha\in[0,\pi/2]$ have cosine $l/D$ and sine $h/D$. Use the transverse variable
$$
 u=\begin{cases}
 z& |z|\le w,\\
 \operatorname{sgn}(z)(w+\alpha)& |z|>w .
 \end{cases}
$$
Call $l=0$ a crest. There $|u|=w+\pi/2$. In the $(l,z)$ plane the transverse speed $|\dot u|$ is bounded by Euclidean speed. This is polar angle comparison at radius at least one when $|z|>w$.

Let $\sigma$ measure station arclength along the spine with the turn radius replaced by $.90$. Thus on the turn $\sigma=e+.90\theta$ and on each leg its rate in $y$ has magnitude one. It is constant throughout each terminal part. Everywhere the speed in the pair $(u,\sigma)$ is bounded above by space speed. Indeed on the turn the angular coefficient is $\rho\ge.90$ and on each leg the axial direction is orthogonal to the normal section. In a terminal part just the transverse speed is needed. The coordinates are continuous and locally Lipschitz on the domain, including the crest, since the forbidden gap removes the polar center and $D\ge1$. The inequalities integrate along rectifiable paths by working almost everywhere in arclength. On the coordinate joins the tangent inequalities agree or have the same upper bound, and on the preimage of a smooth join a curve is tangent to it almost everywhere.

For the two perturbed endpoints the turn angles are within $.002$ of $\theta_*,\pi$, counting the right leg as angle $\pi$. This follows from the $.001$ tolerance and radii exceeding one. If the second point has entered the right leg its station only increases. Thus any path touching a crest has length at least
$$
 B(w)=\sqrt{(2(w-.301)+\pi)^2
                       +.90^2(\pi-\theta_*-.004)^2}.                       \tag{2}
$$
This uses the total transverse variation and the difference in $\sigma$, with no restriction on the number of crest crossings.

## 3. Going around an end without reaching a crest

Suppose $l>0$ throughout. Project the path to a circle with the combinatorics of the U outline. In each leg and in the turn the side is determined by the direction of the planar displacement from $p$. The terminal directions trace a semicircle on each end and connect the sides. Set $\beta=\max\alpha$ along the path. Use the following measuring lengths on this projected circle.

* The straight parts use their ordinary axial lengths.
* The inner turn uses radius $.90$, the outer turn $a+\cos\beta$.
* Each terminal semicircle uses radius $\cos\beta$.

For the outer turn, $\rho=a+l=a+D\cos\alpha\ge a+\cos\beta$. For a terminal semicircle $l\ge\cos\beta$. Hence the pair consisting of the projected speed and the transverse speed again has norm at most the space speed. The projected path must connect the outside and inside. The arc around the right end contains both right legs up to an error below $.001$, so already exceeds $14$. The one around the left end has length at least
$$
          (a+\cos\beta)(\theta_*-.002)
                    +.90(\pi-.002)+\pi\cos\beta .
$$
It suffices to use this smaller lower bound. For $\beta\le\pi/3$ insert $\cos\beta\ge1/2$. If the maximum remains zero, the path could stay below the rounding, so we first use the circle bound alone at $\beta=0$. It exceeds $9$. For $0<\beta\le\pi/3$ combine the circle bound with transverse cost $2(w-.301)$ by the Euclidean norm. This exceeds $8.25$. For $\beta\ge\pi/3$ use $\cos\beta\ge0$ and transverse cost $2(w-.301)+2\pi/3$. The norm exceeds $8.03$. These comparisons use $w\ge2.40$.

## 4. Consequences for the metric

Formula (2) gives $B(2.40)>7.572$ and $B(2.49)>7.746$. Thus even though the target chord can be much shorter, the image of the specified source path must lengthen by at least the corresponding ratio to $7.538$ if (1) is respected. Relative squared-length error at most $\epsilon$ for a common metric implies a length factor at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. This gives respectively $\epsilon>.004$ and $\epsilon>.027$.

In particular, with these two marks and this source route, merely widening the turn above the same protected solid cannot repair the transport as long as the central gap stays clear. A changed source path budget or motion of one of the marks can also take the problem outside this obstruction.
