# Exact reflected response range and factorization of the two radial branches

Work on a small physical longitude-reflecting R176 disk, for example the finite Sobolev ones constructed by the parity-projected enlarged equations. Use $R f(\theta)=f(-\theta)$, $P_0^\perp$ for deletion of the angular mean, and $c=\sqrt{-q(0)}>0$. Write the two *nonlinear physical* waist coordinates
$$
 h=P_0^\perp\!\left(\frac{z-c}{1+b}+c\right),\qquad
 k=P_0^\perp\!\left(\frac{z+c}{1+b}-c\right).
$$
A longitudinal reflection sends a disk to a disk and its ordered pair of traces to $(-Rk,-Rh)$, exactly at finite amplitude. Hence the differentials at a symmetric disk have the same transformation. The mean projection is essential, as both physical means of the shape equations are set by the true pole.

Let $\mathcal U$ take a specified incoming differential $\delta h$ to the outgoing $\delta k$ for the regular *homogeneous* fixed-metric linearized disk at this background. This is an operator on real mean-zero functions of the prescribed period. Let $s(F)$ denote the outgoing for a compactly supported inhomogeneity $F$ and zero incoming. Both definitions use the same polar condition. Then
$$
 R\mathcal U R=\mathcal U^{-1},\qquad
 \mathcal T=\mathcal U R,\qquad \mathcal T^2=I.
$$
For every reflection-invariant source $F$, one has $\mathcal T s(F)=s(F)$. In a hyperbolic support where the two actual principal lines are distinct, let $E_o$ project onto the outgoing line along the incoming line. For the orientation corresponding to the short radial path put $F_o=E_o F$. There is the exact identity
$$
 s(F)=(I+\mathcal T)\,s(F_o). \tag{1}
$$
The identity concerns the complete response. It requires no division of the size of the short symbol by the size of the long symbol, and uses no turning-phase convention. It does not assert that the remaining one-sided response $s(F_o)$ has an inverse.

## Well-defined incoming solution space

In R176's scaled shape fields one linearizes about the symmetric small background, including both pole mean conditions. At zero the linearized $h$ is $P_0^\perp(\delta z+c\delta b)$, the usual incoming divided by the positive constant $H(0)$. At the small background the exact differential is
$$
 \delta h=P_0^\perp\left(\frac{\delta z}{1+b}
       +\frac{c-z}{(1+b)^2}\delta b\right).
$$
The difference from the baseline incoming expression has $L^2$ trace norm bounded by $C\varepsilon\|(\delta b,\delta z)(0)\|_2$, with the same operator bound after the mean projection. The homogeneous physical $\delta z_0=0$ and the physical first mean, including its waist value, has the $C\varepsilon\|(\delta y,\delta r)\|_{L^2}$ backwards bound of R176. In particular the full trace on the right can be used in the R176 linear estimate and the small part absorbed. The coefficients of the homogeneous first-order problem are the true derivatives of $n$ at the disk, uniformly small perturbations of the baseline. The weighted R173 far inverse with both physical mean conditions is bounded after small coefficient perturbation. For a smooth compactly supported inhomogeneity the additional mean contributions are the backwards integrals of the two corresponding compact sources, hence finite with controlled waist traces. The scalar source in the R176 estimate for first-order forcing $F=(F_1,F_2)$ includes $P_0^\perp F_2+I(\partial_x+\ell)F_1$ as follows directly by eliminating the perpendicular mixed field. In particular smooth compact sources cause no range condition. These estimates also hold at finite angular cutoff. The far linearized Dirichlet chart has one complex parameter for each positive cutoff angular mode. Solving the inhomogeneous finite ODE to the waist gives an affine incoming map of equal input/output dimensions, with injective linear part by the estimate just described. It is onto. Compactness and the uniform estimate yield the full incoming solution; uniqueness follows from the same estimate with homogeneous data. Equivalently require first enough finite angular regularity that all sources, traces and compact radial derivatives used here exist, and then work on that regularity class, lowering the order finitely if needed. For the homogeneous problem smooth data on a smooth background give these conclusions at every fixed finite order, via commuting the linearized equations and controlling the usual coefficient commutators. The reflection identities below can also be read directly on the regular trace space and extended by continuity in $L^2$ for the homogeneous operator. This does not require an arbitrary noncompact inhomogeneous mean inverse.

## Reflection of a homogeneous or forced solution

On the physical first-order pair set $\mathscr R(\delta y,\delta r)=(R\delta y,-R\delta r)$. The equations and actual pole condition commute with this action at a symmetric background. Both equations are written with $x$ derivative on the left so the source transforms by the same $\mathscr R$. If a homogeneous solution has traces $(g,\mathcal U g)$, its reflection has traces $(-R\mathcal U g,-Rg)$. Uniqueness of incoming solutions gives $\mathcal U R\mathcal U=R$, so $\mathcal U$ is invertible with inverse $R\mathcal U R$. If the zero-incoming solution of source $F'$ has traces $(0,s(F'))$, its reflection solves source $\mathscr R F'$ with traces $(-Rs(F'),0)$. Add the homogeneous solution with incoming $Rs(F')$. This proves
$$
 s(\mathscr R F')=\mathcal U R\,s(F')=\mathcal T s(F').
$$
In particular an invariant source has outgoing in $\operatorname{Fix}(\mathcal T)$.

In the strict hyperbolic region the first-order principal matrix has eigenlines exchanged by $\mathscr R$ (the opposite speed at the reflected point is minus the original speed). Thus $\mathscr R E_o\mathscr R=I-E_o$ for the pointwise algebraic projectors. For $\mathscr R F=F$ we obtain $F=E_oF+\mathscr R(E_oF)$. Applying the preceding formula and linearity proves (1), without requiring either split source separately to be the derivative of a geometric metric variation. Their common homogeneous operator and pole condition are exactly those of the physical cap. A general invariant source admits the same identity with any splitting $F=F_o+\mathscr R F_o$; where no characteristic label is used, $F_o=F/2$ is always available. Support of an actual radial metric variation can be guaranteed on a strict hyperbolic subband by varying the reconstruction solution $y_g$ by a smooth compactly supported radial function there, with $h$ fixed and $q=y_g''/y_g-k$. This preserves all reference coefficients off that band and the true pole and waist data. Relative to a primitive $B=\delta y_g$ it gives $\delta q=(B''-(q+k)B)/y_g$ and incurs the corresponding finite endpoint moment constraints if one starts with $\delta q$ as the unknown.

For an even incoming variation $g$, the pair that would solve the linearized symmetric waist relation has target $-(I+\mathcal U)g$ in this same fixed subspace: indeed $\mathcal U R(g+\mathcal U g)=\mathcal U g+Rg$. At a symmetric disk $k=-Rh$, so the physical waist condition $z(0,\cdot)=0$ is equivalent to $h$ even. To see this, $h+ k=2P_0^\perp(z/(1+b))$ is odd by parity and hence equals $2z/(1+b)$. Equation (1) identifies the exact target pairing before any microlocal normalization.

Finally, at the level of the real characteristic ray maps on a smooth reflecting cap, the ray pairing associated with $\mathcal T$ pairs a short outgoing angular point $\beta=G_x(p)$ with the long outgoing point $G_*R\beta$. Here $G_x$ is the artificial and $G_*$ the complete return on the waist. In fact the reflected companion incident site is $G_*^{-1}R p$; composition of the long path gives $G_* G_x^{-1}R p=G_*R G_x(p)$ by the exact ray reversibility. The map $G_*R$ is itself an involution. This ray description identifies the reflected long partner. The complete operator identity (1), rather than an asserted single-graph formula for the whole operator, accounts for that partner without assuming it is smaller. Finite response solvability, the other outgoing contributions, and the required nonround closed embedding and displacement are separate issues.
