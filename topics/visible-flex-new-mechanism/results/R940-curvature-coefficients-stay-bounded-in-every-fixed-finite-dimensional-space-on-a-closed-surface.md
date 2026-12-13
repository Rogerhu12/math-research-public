# Curvature coefficients stay bounded in every fixed finite-dimensional space on a closed surface

**Proved.** Fix a connected compact oriented surface without boundary with a $C^2$ Riemannian metric $g$. Fix a finite-dimensional real vector space $W$ of $C^1$ symmetric two-tensors. There is a constant $C(g,W)$ such that **all** isometric immersions in Euclidean three-space of class $C^3$ with second fundamental form in $W$ satisfy
$$
                          \|B\|_{C^1}\le C(g,W).
$$
In particular on a sphere a polynomial curve of second fundamental forms in any one real parameter, satisfying Gauss and Codazzi on any open parameter interval, must be constant. This is a restriction on a different finite representation from [finite span of positions](./R940-finite-spatial-span-permits-only-finitely-many-marked-isometries-of-any-closed-surface.md). A varying tensor in $W$ generally entails infinitely many spatial modes after integrating the frame.

## A complete geodesic in the limiting kernel

Suppose that a sequence of such immersions has unbounded second forms. By finite dimensionality we may take $L_j=\|B_j\|_\infty\to\infty$ and
$$
                           B_j/L_j\to S\quad\text{in }C^1 .
$$
The limit is a nonzero Codazzi tensor with $\det_g S=0$, by $\det_g B_j=K_g$. On the nonempty open set $S\ne0$ write $S=\lambda\,e^\flat\otimes e^\flat$ locally with $e$ unit and $v$ a perpendicular unit vector. These fields are $C^1$. Codazzi on $(v,e,v)$ and $(v,e,e)$ gives
$$
                \nabla_v v=0,\qquad v\lambda=-\lambda\,\operatorname{div}v .
$$
Thus the kernel lines are geodesics. On a maximal unit speed kernel geodesic segment staying in this open set let $J$ be the normal Jacobi scalar from starting at points of a small transverse arc with initial direction the corresponding field $v$, taking the initial transverse derivative equal to $e$. For each compact subsegment the geodesic flow agrees with the local flow of $v$ with sign continued along the segment. This assertion only needs finitely many flow boxes along the lifted segment in the unit tangent bundle, so possible returns do not impose an orientation convention on the whole line field.

With $e$ parallel along the reference geodesic, the transverse variation satisfies $J'=(\operatorname{div}v)J$, $J(0)=1$, by differentiating the flow. Hence
$$
             \lambda(s)J(s)=\lambda(0),\qquad J''+K_g J=0.
$$
A finite endpoint is impossible. The Jacobi scalar stays bounded on a finite length interval by bounded intrinsic curvature, while at an exit from the open set $\lambda$ must tend to zero. The intrinsic geodesic itself is complete by compactness. We have obtained a kernel geodesic staying in $S\ne0$ for all real lengths.

## Nearly straight spatial images

Take a fixed segment of length $l$ on this geodesic, with $l$ greater than the intrinsic diameter. Use the parallel frame $v,e$ along it. For immersion $j$ write
$$
  a_j=B_j(e,e),\quad b_j=B_j(e,v),\quad c_j=B_j(v,v),\qquad
  E_j=dF_j(e),\quad T_j=dF_j(v).
$$
On this whole compact segment $a_j/L_j\to\lambda$ uniformly away from zero and $b_j/L_j\to0$ in $C^1$. In particular $b_j/a_j\to0$ in $C^1$. With unit normal $N_j$, the frame equations and Gauss identity give exactly
$$
 E_j'=b_j N_j,\qquad
 T_j'=c_j N_j=\frac{b_j}{a_j}E_j'+\frac{K_g}{a_j}N_j .
$$
Integration by parts, using only the unit norms of $E_j,N_j$, gives
$$
 \sup_{0\le s\le l}|T_j(s)-T_j(0)|
 \le 2\|b_j/a_j\|_\infty+l\|(b_j/a_j)'\|_\infty+l\|K_g/a_j\|_\infty\to0 .
$$
This step does not divide by $b_j$ and does not require any lower bound on it. The endpoint chord lengths therefore tend to $l$, whereas every such chord is at most the intrinsic diameter. This proves the uniform bound.

## Consequences for constructing the motion

For a sphere any polynomial in a real parameter satisfying the Gauss and Codazzi equations on an interval satisfies them for every real parameter by polynomial identity. At each parameter it integrates to an isometric immersion on the whole sphere. Indeed the Gauss–Weingarten connection on $TM\oplus\mathbb R$ defined by
$$
      D_u(v,c)=(\nabla_u v-c B^\sharp u,\ u(c)+B(u,v))
$$
is metric and flat by precisely these equations. On the simply connected surface parallel transport supplies a global trivialization into Euclidean three-space. In it the one-form $u\mapsto(u,0)$ is closed by torsion freeness and symmetry, hence exact. Its primitive is the required immersion, of class $C^3$ from the frame equations. The coefficients of the polynomial span a fixed space $W$, so the uniform bound on the whole real line forces constancy.

The same argument excludes a genuine real pole on a rational tensor curve on the sphere, including at infinity. It leaves open bounded rational curves with nonreal poles. On a nonsimply connected surface the bound itself holds without any period assumptions beyond existence of the given immersions, but algebraic continuation of the local Gauss and Codazzi equations by itself need not solve the periods.
