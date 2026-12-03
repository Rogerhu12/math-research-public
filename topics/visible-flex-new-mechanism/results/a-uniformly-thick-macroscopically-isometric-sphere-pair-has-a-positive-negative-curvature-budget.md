# Uniform reach gives a qualitative negative-curvature cost for any macroscopic isometry of embedded spheres

Fix $r>0$ and $m>0$. There exists $c(r,m)>0$ with the following property. Let $S,S'\subset\mathbb R^3$ be $C^2$ embedded spheres, $D=\operatorname{diam}S>0$, and both reaches at least $rD$. Let $f:S\to S'$ be an intrinsic length isometry. If
$
 \inf_{Q\in O(3),\,a\in\mathbb R^3}\ \max_{x\in S}|f(x)-Qx-a|\ \ge mD,
$
then $\int_S(-K)_+\,dA\ge c(r,m)$. The two images may be identical. No common spatial axis, mark, or shape differentiability in the time parameter is needed. This is a compactness bound; it supplies no numerical value for $c(.1,.3)$.

## A disappearing negative part forces a convex limit

Normalize $D=1$. Translate each first sphere into a fixed ball. The uniform two-sided reach gives compactness of the bounded solids in signed-distance $C^1$ on every strictly smaller tube of the limiting boundary. The limit boundary $\Sigma$ is a $C^{1,1}$ embedded sphere with the same reach lower bound. The nearest maps $P_n:\Sigma\to S_n$ are homeomorphisms tending uniformly to the identity and intrinsic $(1+o(1))$-bilipschitz. More precisely the operator difference between the tangent derivative of $P_n$ and the ambient inclusion tends uniformly to zero; the length result follows for the map and inverse. These conclusions are Proposition 1.3, Lemma 1.4 and Lemma 2.7 with its tangent estimate, in [Privat–Robin–Sigalotti, *Existence of surfaces optimizing geometric and PDE shape functionals under reach constraint*](https://content.ems.press/assets/public/full-texts/serials/ifb/no-issue/14297927/online-first/10.4171-ifb-523-online-first.pdf).

Suppose $\mathcal N(S_n)=\int_{S_n}(-K)_+\,dA\to0$. Every open halfspace cuts $\Sigma$ in a connected set or the empty set. Otherwise there are two points $x,y$ in different components of $\{v\cdot X>a\}$, with $v\cdot x,v\cdot y>a+3h$ for some $h>0$. Local path connectedness holds on this open subset of a topological surface. For all large $n$, and all directions $w$ in one fixed open neighborhood of $v$, uniform convergence and the boundedness of the images give
$
 \sup_{p\in\Sigma}|w\cdot P_n(p)-v\cdot p|<h.
$
The points $P_n(x),P_n(y)$ then lie in different components of $\{w\cdot X>a+h\}$ on $S_n$: a connecting path would pull back to the forbidden original path. For almost every such $w$ the height on $S_n$ is Morse, since its two Gauss directions are regular values. It has at least two maxima, hence a saddle by the Euler relation for the sphere. The Gauss area formula on the original $C^2$ approximants gives
$
 \int_{S^2} \#\{\text{saddles of }w\cdot X_n\}\,d\omega(w)=2\mathcal N(S_n).
$
The fixed positive area of directions is a contradiction. Applying the same argument to every halfspace gives the two-piece property for the topological sphere $\Sigma$. It is therefore the boundary of a convex body. See the [topological-sphere conclusion in Rodríguez, *The two-piece property and convexity for surfaces with boundary*, pp. 235–236](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-11/issue-2/The-two-piece-property-and-convexity-for-surfaces-with-boundary/10.4310/jdg/1214433421.pdf). The argument never differentiates the limiting Gauss map or assumes $C^2$ convergence of the surfaces.

## The given marked isometry survives compactness

Suppose that the theorem fails. Pass to the preceding subsequence for $S_n$. Since $P_n$ has uniformly bounded intrinsic length distortion, the intrinsic diameters are bounded by a common constant. The isometries $f_n$ give the same bound for $S_n'$, hence a bound for their Euclidean diameters as well. Independently translate $S'_n$ into a fixed ball, extract again and obtain $P'_n:\Sigma'\to S'_n$ with the same convergence properties. Independent translations do not change the infimum over registrations. Intrinsic isometries of $C^2$ surfaces preserve the Gaussian curvature measure: equivalently compute the signed measure from angle excess on small geodesic triangles and then take its negative part. Thus $\mathcal N(S'_n)=\mathcal N(S_n)\to0$, so $\Sigma'$ is also a convex body boundary. One may instead assume the negative parts tend to zero separately, dispensing with the use of their intrinsic equality.

The maps $\psi_n=(P'_n)^{-1}f_nP_n:\Sigma\to\Sigma'$ and their inverses are $(1+o(1))$-bilipschitz in intrinsic distance. Arzelà–Ascoli on the two fixed compact metric spaces gives a subsequence converging uniformly, in both directions, to mutually inverse intrinsic isometries. By [Pogorelov's rigidity of closed convex surfaces](https://www.mathnet.ru/eng/tm1069) this *particular* limiting isometry extends to $x\mapsto Qx+a$. The formulation in terms of extending the given isometry is also stated in [Ghomi–Howard, *Total diameter and area of closed submanifolds*, rigidity argument](https://www.ralph-howard.com/Papers/Reprints/chord.pdf). Uniform convergence of both foot maps to inclusion gives
$
 \sup_{p\in\Sigma}\big|f_n(P_n(p))-Q P_n(p)-a\big|
 \ \le\ \|P'_n-\mathrm{id}\|_\infty+
        \|\psi_n-(Q\,\cdot+a)\|_\infty+\|P_n-\mathrm{id}\|_\infty\longrightarrow0.
$
This contradicts the given macroscopic gap. In particular the conclusion applies to an endpoint on a family whose entire intrinsic metric is exact and whose two endpoint reaches have the stated lower bound. It also applies to sequences of material maps with length distortion tending to one provided the total negative curvature tends to zero on **both** endpoint surfaces. A small relative error in the first form alone does not control its curvature.

The symmetric rotational metric $dt^2+p(t)^2du^2$ has $4\pi\int(p'')_+dt$ as its whole negative area, integrating over one half and using angular period $2\pi$. Under uniformly fixed macroscopic amplitude and reach, a design sequence cannot make this *entire* budget vanish by weakening its entrance. The first short shoulder pays only part of the budget. A [separate explicit bound](a-thick-quarter-shift-sphere-with-one-outward-excursion-needs-more-than-point-zero-three-one-negative-Gauss-area.md) applies to the present marked waists under additional whole-meridian conditions.
