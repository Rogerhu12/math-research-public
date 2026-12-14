# Every pressure site is in the spherical hull of mixed sites on its own rolling ball

**Proved.** Use the limiting surface and actual pressure in the [no-antipodes signed-load theorem](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md). Scale to unit lower reach and write $a=x+N(x)$, $b=x-N(x)$. The pressure has finite positive measures $F_+,F_-$ on focal directions and ordered actual contacts, with the [joint center equation including jumps](./R940-convex-center-potentials-localize-pressure-even-for-accumulating-double-feet.md). Write $P,Q$ for the closed position supports of $F_+,F_-$, respectively, counting **both** endpoints of every actual record. Equivalently project the compact supports of the measures on the space of records to both endpoints, taking the two endpoints of a focal record equal. Put $M=P\cap Q$.

First, as measure supports on the surface,
$$
             \operatorname{supp}(h_-dA)\subset P,\qquad
             \operatorname{supp}(h_+dA)\subset Q,                       \tag{1}
$$
where $h_\pm=(\pm h)_+$. For every $a_0$ in the positive center image and every $b_0$ in the negative one,
$$
 \begin{aligned}
 \{N(x): x\in P,\ a(x)=a_0\}
        &\subset \operatorname{sconv}\{N(x):x\in M,\ a(x)=a_0\},\\
 \{N(x): x\in Q,\ b(x)=b_0\}
        &\subset \operatorname{sconv}\{N(x):x\in M,\ b(x)=b_0\}.
 \end{aligned}                                                        \tag{2}
$$
Here $\operatorname{sconv}$ is the spherical convex hull in an open hemisphere, i.e. the unit directions in the positive cone. The hull of the empty set is empty. In particular a nonzero pressure requires mixed sites. Each unmixed site of a sign belongs to a spherical segment or triangle with mixed vertices, on its own rolling ball of that sign. The segments and triangles are actual subsets of the surface by the shorter-arc property of the center fibers. This conclusion does not presume the support fills each such segment or triangle.

## Support of the load

At almost every point where $h>0$ the negative Jacobian $J_-$ of the negative offset, meaning $\det(I-D_SN)$, vanishes and the positive one $J_+$ is nonzero, by the signed-load theorem. The derivative of $a$ in the tangent plane is invertible there. Such a site must be a singleton of the $a$ fiber. Indeed differentiating $|y-a(\,\cdot\,)|^2$ at a minimum for a second foot $y$ forces the chord normal, and antipodes are excluded. On the relatively open set $S\setminus Q$ the pure-sign result of the joint center equation gives vanishing of the load on all these singleton sites. Hence $h_+dA$ is supported on $Q$. Interchanging the signs proves the other inclusion. These are support statements even for fibers with arbitrarily many endpoints accumulating nearby.

## A positive test on a spherical cap

Hold $a$ fixed at a positive center. For a constant unit vector $w$ put $t=w\cdot (a-b)/2=w\cdot N$. Choose a smooth probability density on a small closed interval of positive $s$ and let $\rho(t)$ be the average of $(t+s)_+$ over this density. Use a density smooth after extension by zero. Then $\rho\ge0$ is smooth and convex, with
$$
        \rho(t)-t\rho'(t)=\int_{s>-t}s\,d\pi(s)\ge0 ,
$$
strict wherever $\rho(t)>0$. On a focal record of positive sign the operator of the joint center equation satisfies
$$
         (1+L_b)\rho(t)
            =\rho(t)-t\rho'(t)+(u\cdot w)^2\rho''(t)\ge0 .
$$
On a positive actual record with chord $v=y-x$, write $t'=w\cdot N(y)$. Since $t'-t=-w\cdot v$ and $N(x)\cdot v=|v|^2/2$,
$$
       (1+L_b)\rho(t)
          =\rho(t)-t\rho'(t)
             +\frac{2}{|v|^2}
                  [\rho(t')-\rho(t)-\rho'(t)(t'-t)]\ge0 .              \tag{3}
$$
This is again strict whenever the initial value is positive. It is also strict for a positive terminal value alone, since a zero of $\rho$ has derivative zero. The reversed formula holds with $b$ fixed on negative records and $L_a$ in place of $L_b$. All formulas are continuous in the records including shrinking chords.

## Keeping only mixed sites

The joint equation with $m=-\mu_++\mu_-+h\,dA$, where $\mu_\pm$ are the base projections, can be written
$$
  \int (1+L_b) f\,dF_+ +\int f h_-\,dA
       =\int (1+L_a)f\,dF_- +\int f h_+\,dA.                           \tag{4}
$$
Suppose a positive pressure site $x_0$ with $a(x_0)=a_0$ violates (2). All normals of the fiber lie in one open hemisphere by the cited geometry theorem. Thus a unit vector $w$ exists with
$$
        w\cdot N(x_0)>0,\qquad
        w\cdot N(x)<0\quad(x\in M,\ a(x)=a_0).
$$
Indeed the closed positive cone of the compact set of mixed normals is closed already under finite nonnegative sums, since its generators lie strictly in a common hemisphere. Separate the outside direction and then perturb slightly against the hemisphere pole for strictness. For an empty set use $w=N(x_0)$.

By compactness choose a small spatial neighborhood $U$ of $P$ and a small neighborhood $D$ of $a_0$ such that on $Q\cap\overline U$ with $a(x)\in\overline D$ the scalar $w\cdot N(x)$ stays strictly negative with a common gap. Otherwise shrinking neighborhoods would give a contrary mixed site on the fiber. Use $\rho$ as above supported in $t>-\delta$ for $\delta$ smaller than this gap. Take smooth nonnegative cutoffs $\eta((a+b)/2)$ equal to one near $P$ and supported in $U$, and $\chi(a)$ equal to one near $a_0$ and supported in $D$. Test (4) with
$$
              f=\eta((a+b)/2)\chi(a)\rho(w\cdot(a-b)/2).
$$
On the negative side $f$ is identically zero in an ambient neighborhood of every record site, including every terminal site. The right side vanishes by (1). On the positive records $\eta$ is locally constant one at all sites including terminal sites, and $\chi$ is undifferentiated since the action holds $a$ fixed. The pressure integrand on the left is nonnegative by (3), strictly positive on a support record meeting $x_0$ and thus on a set of positive measure. The remaining load term is nonnegative. This contradiction proves the first inclusion. The second follows by exchanging the signs.

## Consequences for actual fibers

In a gnomonic chart of the common hemisphere the spherical convex hull is an ordinary planar convex hull. Thus at most three mixed normals suffice for each representation: any combination of more may be reduced by an affine dependence until one coefficient vanishes, and compactness gives the closed hull. If a fiber contains at most one mixed site, its pressure sites of that sign are therefore mixed or absent. If all its mixed normals lie on a common great circle, an unmixed site must lie strictly between two mixed ones on the shorter great arc. These statements include an entire coplanar arc of contacts without an assumption on how much pressure is focal.

For a local check take a single great arc of central length $\ell<\pi$ with positive focal density $p(s)$ in its tangent direction, in the absence of any other interior terms. On this arc $L_b f=f''$ for positive sign, with $s$ central angle. Thus the interior equation is $p''+p=0$. A nonzero constant density alone does not solve it. With a distributed opposite load the equation instead includes that source. With $h=0$ in the interior, the positive density $\cos(s-\ell/2)$ does solve the interior equation and leaves the boundary functional $[p f'-p'f]_0^\ell$. It can only be retained if these endpoint terms are balanced. In particular a test supported on a proper interior subarc cannot by itself exclude transmission to mixed endpoints. The hull test does allow these endpoint terms.

The signed-load theorem requires nonzero area load. In combination with (1) and (2), this means the union of the positive and negative spherical hulls generated by $M$ must account for positive surface area. The mixed set cannot be empty, although this does not assert that the pressure measures charge it. The argument does not yet exclude a mixed set that can generate such an area.
