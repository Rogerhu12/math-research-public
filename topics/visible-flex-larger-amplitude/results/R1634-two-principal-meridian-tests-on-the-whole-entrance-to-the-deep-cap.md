# R1634. Two principal meridians of a full entrance to the deep cap

Use the exact metric and initial sphere of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). The calculation below concerns a completion of the entire annulus $0\le x\le2$. The polar boundary can be specified by inequalities on **unit tangents**, with no assumption on axial translation, and the waist can be any admissible spatial curve. In particular neither the spatial waist of R1600 nor a circular terminal waist is imposed.

Consider a $C^2$ isometric embedding with reach at least one tenth of R1600's actual initial diameter. Use the spatial reflection of $x\mapsto -x$ and the vertical planes realizing the reflections in the two material meridians $q=0,\pi/4$. We assume those three symmetries of this state. They apply for example to a terminal state retaining the original two spatial mirrors and gaining the adjacent mirror. The adjacent mirror by itself would not imply all these hypotheses. Write $a$ for the first meridian and $d$ for the second. The arc on either meridian starts at the waist and ends at $x=2$.

The equatorial reflection makes the initial tangent vertical. Orient the vertical axis into this hemisphere, choosing the same direction on both arcs. Use the horizontal direction in the meridian plane picked out by the outward normal at the waist. Denote by $\beta$ the oriented planar tangent angle at the other end, measured from the vertical toward that horizontal. We use the branch between $-\pi$ and $\pi$. The open tangent requirements of interest are
$$
 \beta_a>.335,\qquad .380<\beta_d<.386.
$$
The [developed polar disk and turn measurements](../notes/2026-12-10-r1634-signed-turns-and-physical-two-jet-joins.md) give $.3375430$ and $.3832185$ for the final numerical traces. The proof concerns every actual realization obeying the inequalities. It does not require that those measured traces be the exact boundary data for a true cap.

## A scalar identity on a reflected arc

Use true arclength $s$ from the waist. The tangent $T$ and the orthogonal tangent $T^\perp$ to the surface are eigenvectors of the normal form with eigenvalues $l,b$, since reflection at a fixed point fixes the first line and reverses the second, preserving the outward normal. The arc is a geodesic by the reflection, or directly because its acceleration lies in the mirror plane and is perpendicular to its velocity. In an oriented horizontal and vertical frame its unit tangent and normal have coordinates $(\sin\theta,\cos\theta)$ and $(\cos\theta,-\sin\theta)$. The angle lifts continuously with $\theta(0)=0$. Thus
$$
 \theta'=l,\qquad lb=K,\qquad |l|,|b|\le C ,
$$
where $K$ is the **known intrinsic** curvature and $C=3.754$. The waist labels $q=0,\pi$ of the original surface are at distance $2(1+.332)=2.664$. The reach bound therefore gives the stated curvature cap since $2.664C>10$. In the $C^2$ class the intrinsic curvature identity also follows from convergence of the metric curvature as a distribution under smooth approximation in $C^2$ of the position. The Gram tensors converge in $C^1$ and the classical second-form determinants converge uniformly. The target metric is smooth throughout the annulus.

Let $\ell$ be the arc length and put
$$
 N=\int(-K)_+\,ds,\qquad P=\int K_+\,ds,\qquad D=\int s(-K)_+\,ds .
$$
The [interval bounds](../notes/2026-12-10-r1634-signed-turns-and-physical-two-jet-joins.md) give

|arc|length|$N$|$P$|$D$|
|---|---|---|---|---|
|$a$|$(.59342,.59373)$|$(.08143,.08531)$|$(.02863,.02902)$|$(.02456,.02559)$|
|$d$|$(.56987,.56993)$|$(.56238,.56535)$|$(.00412,.00425)$|$(.13760,.13850)$|

In particular $C\ell<\pi$. Hence the measured angle always equals $\int l\,ds$, with no integer ambiguity.

## The axial arc must flatten in its transverse direction

If $|b|\ge m>0$ on an entire arc it has constant sign. The two signs give, respectively,
$$
 \beta\le N/m-P/C\quad(b<0),\qquad
 \beta\le P/m-N/C\quad(b>0).
$$
These inequalities use both signs of the intrinsic curvature. On $a$, with $m=.25$, **both bounds are less than $.335$**. It follows that $\min_a |b|<.25$ under the axial tangent requirement alone. There is a positive width statement even without any sign assumption. For $B_m=\{s:|b(s)|<m\}$,
$$
 C|B_m|\ \ge\ |\beta|-(N+P)/m .
$$
Indeed integrate $|l|$ on the two parts, using $|l|\le |K|/m$ off $B_m$. Hence $|B_{.5}|>.0283$ on each such axial arc. The estimate is in physical arclength.

There is also a position restriction when the angular data are unknown. Put $\Delta$ equal to the horizontal component of the chord of the arc in the chosen horizontal direction. For $b\le-m$ and $b\ge m$ respectively,
$$
 \Delta\le (\ell N-D)/m,\qquad
 \Delta\le \ell P/m.
$$
These follow by integrating $\sin\theta\le\theta_+$ for $|\theta|<\pi$ and bounding the positive part of the primitive by its positive variation. The first estimate retains the position of the curvature mass along the meridian. For $a$ both right sides are $<.02610/m$, so $\Delta>.11$ alone forces a point with $|b|<.238$.

An equivalent form useful for a general design is
$$
 |\beta|\le \int\min\{C,|K|/m\}\,ds+
 \int_{B_m}\big(C-\min\{C,|K|/m\}\big)\,ds.
$$
It expresses why a small value of $b$ only at a parabolic latitude cannot supply an arbitrarily large turn.

## The diagonal arc must have a region of large transverse curvature

On the diagonal use one **connected** closed interval $I$ on which $K<0$ everywhere. The [ordered interval test](../notes/2026-12-10-r1634-signed-turns-and-physical-two-jet-joins.md) gives
$$
 \ell-|I|<.03546,\qquad \int_I(-K)\,ds>.56349 .
$$
In particular $l$ has a single nonzero sign on $I$. If $l$ were negative there, then $\beta_d<C\cdot.03546<.380$, a contradiction. Thus $b<0$ and $l>0$ throughout $I$. With $M=\max_I |b|$,
$$
 .386>\beta_d\ge \int_I(-K)\,ds/M-C(\ell-|I|)>.56349/M-.13313 .
$$
This forces $M>1.084$. Together the two tangent requirements force more than a factor of $4.33$ between a diagonal maximum and an axial minimum of absolute transverse curvature, in the sense $\max_d|b|>4.33\min_a|b|$. A zero axial minimum is allowed in this statement. Each direction is the physical normal curvature **across** a reflected meridian. No comparison between unrelated coordinate entries of the shape tensors is used.

The adjacent reflection and the original mirror give the quarter symmetry, so the tests repeat on four axes and four diagonal rays. The permitted ranges on the two kinds of ray can coexist. These inequalities restrict exact completions of the indicated polar trace neighborhood. They do not bound all approximate Gram errors from below, or certify a completion in that neighborhood.
