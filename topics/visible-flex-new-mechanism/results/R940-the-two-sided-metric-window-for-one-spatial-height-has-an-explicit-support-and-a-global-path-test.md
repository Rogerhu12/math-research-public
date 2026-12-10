# A fixed horizontal projection and one free height

Let $P$ be a connected compact material disk or annulus with positive definite comparison metric $g$. Fix a $C^1$ horizontal map $x:P\to\mathbb R^2$. The third spatial coordinate $z$ is unknown. For $0\le\epsilon<1$, put $c=1-\epsilon$, $d=1+\epsilon$. At a material point, choose a $g$-orthonormal eigenframe for $dx^Tdx$ with eigenvalues $a\le b$. Write $dz=(z_1,z_2)$. The complete condition on the first fundamental form of $(x,z)$ is
$$
cI\preceq\operatorname{diag}(a,b)+dz\otimes dz\preceq dI .
$$
In particular some height differential exists at the point if and only if $c\le b\le d$. The least pointwise relative spectral error with unrestricted height gradient is $|b-1|$.

The upper inequality gives the centered ellipse with squared semiaxes $U=d-a$ and $V=d-b$, using the closed segment or point when a semiaxis vanishes. When $a\ge c$ this is the whole admissible set. If $a<c<b$, put $P_0=c-a>0$, $Q_0=b-c>0$. The lower determinant and the diagonal entry give exactly two branches. On the branch selected by $\sigma=\pm1$ they read
$$
\sigma z_1\ge \sqrt{P_0(1+z_2^2/Q_0)} .
$$
The intersection with the upper ellipse is convex. For $a<c=b$ one must have $z_2=0$ and $\sqrt{P_0}\le\sigma z_1\le\sqrt U$. The same segment results when $V=0$ and $a<c\le b$. This includes the zero-tolerance subcase where the two bounds can coincide. A continuous gradient selects an orientation of the smaller eigendirection on each connected strict lower-active component. A closed orbit of the oriented eigenline there precludes a continuously differentiable height on the whole orbit, since its derivative has one strict sign. Inside the region $a\ge c$ no orientation is prescribed.

For a material tangent vector of components $(t_1,t_2)$, set $p=\sigma t_1$ and $s=|t_2|$. The support $h_K(t)=\sup_{\xi\in K}\xi(t)$ of the active branch has the following explicit expression when $VQ_0>0$:
$$
Y=\sqrt{(U-P_0)/(P_0/Q_0+U/V)}.
$$
If $p\ge0$, take $y=\min(Y,Vs/\sqrt{Up^2+Vs^2})$ and $h_K=p\sqrt{U(1-y^2/V)}+sy$. The zero vector has support zero. If $p<0$, put $k=s\sqrt{Q_0}/(-p\sqrt{P_0})$. Take $y=Y$ for $k\ge1$, and $y=\min(Y,\sqrt{Q_0}k/\sqrt{1-k^2})$ otherwise. Then $h_K=p\sqrt{P_0(1+y^2/Q_0)}+sy$. Indeed, at each fixed $|z_2|=y$ one uses the maximal permitted $\sigma z_1$ for $p\ge0$ and the minimal one for $p<0$. The intersection of the two endpoints gives exactly $Y$. Optimizing this one-variable expression gives the displayed clipped critical point. On an inactive ellipse $h_K=\sqrt{Ut_1^2+Vt_2^2}$, and on the active segment it is $p\sqrt U$ for $p\ge0$ and $p\sqrt{P_0}$ otherwise.

Choose the branch field on the entire region, with a uniformly bounded, nonempty compact convex fiber $K(q)$. Assume these fibers vary continuously, or continuously on the interiors of finitely many smooth pieces with possible one-sided limits at the edges. Set the cost of any piecewise $C^1$ oriented path to $\int h_{K(\gamma)}(\dot\gamma)$. A $C^1$ height with $dz\in K$ and fixed values $z_A$ on a nonempty closed subset $A$ requires nonnegative cost on every closed path and
$$
z_A(b)-z_A(a)\le \operatorname{cost}(\gamma)
$$
for each ordered pair in $A$ and each path from $a$ to $b$. For continuous $K$ these conditions are also sufficient for a Lipschitz height with $dz\in K$ almost everywhere. Define $D(a,b)$ as the infimum of oriented path costs and
$$
z(x)=\inf_{a\in A}\{z_A(a)+D(a,x)\}.
$$
In this statement $z_A$ is bounded and continuous. Bounded covectors give a uniform upper bound on the cost of a shortest ordinary path. Closing arbitrary competing paths with such return paths gives a uniform lower bound under the closed-path condition. The ordered boundary inequalities imply $z=z_A$ on $A$, and concatenation gives $z(y)-z(x)\le D(x,y)$. This inequality in both directions implies local Lipschitz regularity. At each differentiability point, a short segment in either direction gives $dz(v)\le h_K(v)$ for all tangent vectors $v$. Separation of closed convex sets yields $dz\in K$. For piecewise continuous fibers, this construction proves the inclusion almost everywhere on the open pieces. Values and pointwise derivative conditions on their interfaces are separate. For continuous fibers a Lipschitz solution with the inclusion almost everywhere satisfies the path inequalities, by local mollification and passage to the limit on each path.

This gives a global material test for a specified choice of horizontal world coordinates and branch. On a disk with a prescribed smooth collar, imposing its values on the entire collar also checks routes returning to that collar. Literal $C^2$ coordinates, focal inequalities and distant normal balls require the developed height and its actual derivatives. A finite directed graph can detect a failed path when its constituent continuous path costs have verified upper bounds. A feasible finite graph alone gives no uniform conclusion. Comparing matrices only at finitely many material points cannot establish integrability of the selected gradients.
