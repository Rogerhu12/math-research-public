# The signed toric integral of the two-edge reader

**会话核验：2026-11-30。** 本条将 [真两旗读者](R1082-two-edge-reader-and-actual-steinberg-tangent.md) 的同一完整求和识别为收敛积分。外部 ν_z、所有 tame/137/完整 Pic 权及实际符号均保持；局部角公式没有代替全局非零。

Work at the original physical place with $p\equiv11\bmod56$, $p>7$. Fix an allowed $d$ with $(d/p)=1$. The input $x$ has trace zero and reduced norm $d$, so $\mathbf Z_p[x]$ is the unramified quadratic order. Retain the entire fixed tame test $\phi_z^{(p)}(x)$, including the norm twist at $137$ when the scalar Brandt vector $h$ is written on $E_1$. Use every ordered marked embedding, its multiplicity, its actual transport and its stabilizer weight from (A2) in *The two-edge reader at nonsplit discriminants*. Write $M(d)$ for (A2), with its initial minus sign. The formulae below apply over the original unramified integral coefficient ring. Finite tame orbit averages are taken before reduction, for $p$ large enough to be prime to their fixed denominators.

## 1. The signed integral

At each starting vertex $z$ root the $p$-neighbor tree there. Regard the transported values $h_n=\iota_{e_1,\ldots,e_n}h(z_n)$ as lying in the initial coefficient module, and put $h_0=h(z)$. The cylinder $C_n$ of an oriented nonbacktracking path of length $n\ge1$ is an element of $\mathbf P^1(\mathbf Z/p^n)$, viewed as an open compact of $\mathbf P^1(\mathbf Q_p)$. Choose $\alpha^2=-p$. Define
$$
 \mu_\alpha(C_n)=\alpha^{-n}(h_n-\alpha^{-1}h_{n-1}),
 \qquad
 \mu^+=\tfrac12(\mu_\alpha+\mu_{-\alpha}).
$$
The first-edge sum is $\sum h_1=0$ because $a_p(h)=0$. On the $p$ children of any $C_n$ one has $\sum h_{n+1}=-h_{n-1}$, since the missing direction is precisely the reverse isogeny. This gives the distribution law and
$$
 \mu^+(C_n)=
 \begin{cases}
   (-p)^{-n/2}h_n& n\ \mathrm{even},\\
   -(-p)^{-(n+1)/2}h_{n-1}& n\ \mathrm{odd},
 \end{cases}
 \qquad
 \mu^+(\mathbf P^1(\mathbf Q_p))=\dfrac{p+1}{p}h(z).
 \tag{S1}
$$
In particular the two choices of the square root define the same signed distribution. The valuation of a cylinder mass is at least $-\lceil n/2\rceil$. This is a distribution of order at most $1/2$ on these discs, sufficient for integration of locally analytic functions.

Choose the reference with the law $\nu_z$ of (A2). It is a finite average over nonsplit norm-one references, independent of the individual input $x$, invariant by $\Gamma_z$, and transported by the full fixed tame type. In particular the same average at $z$ is used for every CM mark $x$ at $z$. For one such reference $x_0$ let
$$
 q_x(v)=\det(v,xv),\qquad R(v)=q_x(v)/q_{x_0}(v).
$$
Both quadratics are units on primitive vectors. Their ratio is a degree-zero analytic unit in the two integral line charts. Use the logarithm on $\mathbf Z_p^\times$ killing Teichmüller units. For $g=\log_p R$ let $S_n(g)$ be its Riemann sum with (S1) on the $n$th partition. On any cylinder of depth $n\ge1$, differences of $g$ belong to $p^n\mathcal O$. Thus
$$
 v_p(S_{n+1}(g)-S_n(g))\ \ge\ n-\lceil(n+1)/2\rceil .
$$
The bound tends to infinity and gives a positive valuation already for $n\ge3$. At the exceptional refinement $2\to3$ all $p$ child masses of one depth-two cylinder equal $-h_2/p^2$. Take lifts $t_0+p^2k+O(p^3)$ of those children in an integral affine chart centered at the chosen parent representative. Then
$$
 \sum_{k\bmod p}\bigl(g(t_0+p^2k+O(p^3))-g(t_0)\bigr)
 \equiv p^2g'(t_0)\sum_{k\bmod p}k\equiv0\pmod {p^3}.
$$
This proves $S_3(g)\equiv S_2(g)\pmod p$. The same difference bound also proves independence of representatives in the limit. Since $g(v)/p\equiv-q_p(R(v))\pmod p$ with $q_p(u)=(u^{p-1}-1)/p$, the level-two mass $-h_2/p$ gives
$$
 M(d)=
 -\sum_{z,\,Q(x)=d}\frac{\phi_z^{(p)}(x)}{|\Gamma_z|}
    \operatorname {Avg}_{x_0\sim\nu_z}
    \int_{\mathbf P^1(\mathbf Q_p)}\log_p\frac{q_x(v)}{q_{x_0}(v)}
                               \,d\mu_z^+(v) \pmod p .
 \tag{S2}
$$
This proves integrality of every displayed integral. It keeps the scalar resultant and the affine first moment of (A4) in the same arithmetic integral. The reference law is external to the $x$-sum. Subtracting a reference that depends on the individual CM mark changes the formula.

## 2. The actual inert torus and its tame-trivial part

Put $F=\mathbf Q_{p^2}$ with conjugation denoted by a bar. Since the order $\mathbf Z_p[x]$ is unramified and maximal, the two-dimensional integral lattice at $z$ is free of rank one over it. Choose an integral eigen-coordinate $u$ on this lattice. The map $[v]\mapsto r=\bar u(v)/u(v)$ identifies the line space with the norm-one units of $F$ and respects all levels. Indeed before taking the ratio the primitive vectors are exactly $\mathcal O_F^\times$, and line generators differ by $\mathbf Z_p^\times$. At depth $n$ the quotient is $\mathcal O_F^\times/(\mathbf Z_p^\times(1+p^n\mathcal O_F))$. This identifies each depth with the local cyclic-line fiber of the actual embedded torus. Global flags and global units retain their multiplicities in (S2).

Choose integral eigen-coordinates $u_0=a u+b\bar u$ for $x_0$. The matrix with conjugate second row has unit determinant $Na-Nb$. Interchange the two eigen-coordinates of $x_0$ when necessary so that $a$ is a unit. Put $c=b/a$, $t=Nc$, $m=p+1$, and let $\lambda,\lambda_0$ be the eigenvalues belonging to the two chosen first coordinates. Taking the determinants of the two pairs $(u,\bar u)$ and $(u_0,\bar u_0)$ gives the exact equivalence of units
$$
 R(r)=\Lambda\,\frac{1-t}{N(1+cr)},\qquad
 \Lambda=\lambda/\lambda_0,\qquad \Lambda^2=d/Q(x_0).
 \tag{S3}
$$
Here $\Lambda\in\mathbf Z_p^\times$ and $1-t$ is a unit. A change of eigenvalue sign has zero logarithm. For $r=\zeta v$, $\zeta\in\mu_m$, $v\in(1+p\mathcal O_F)^{N=1}$, average the function over the actual tame torus, without averaging the remaining part of (S2) away. Its trivial component is
$$
 g_0(v)=\log_p\bigl(\Lambda(1-t)\bigr)
              -m^{-1}\log_p N(1-c^m v^m).
 \tag{S4}
$$
Indeed $\prod_{\zeta^m=1}(1+c\zeta v)=1-c^m v^m$. As $c^m\equiv t\pmod p$, the two conjugate first derivatives of the norm in (S4) cancel modulo $p$ on $v\in1+p\mathcal O_F$. Equivalently $g_0(v)\equiv g_0(1)\pmod{p^2}$ there.

Write $\pounds_1(X)=\sum_{j=1}^{p-1}X^j/j\in\mathbf F_p[X]$. For $c$ a unit, put $\epsilon=c^m/t$. Then $\epsilon\equiv1\bmod p$ and $N\epsilon=t^{p-1}$. It follows by multiplying the two factors that
$$
 N(1-c^m)\equiv(1-t)^2-pt(1-t)q_p(t)\pmod{p^2}.
$$
Using $m\equiv1\pmod p$ and $\log_p(y)/p\equiv -q_p(y)$ for units, we obtain
$$
 \frac{g_0(1)}p\equiv
 \frac{\log_p\Lambda}{p}
   +q_p(1-t)+\frac{t}{1-t}q_p(t)
 \equiv\frac{\log_p\Lambda}{p}+
          \pounds_1\bigl((1-t)^{-1}\bigr)\pmod p .
 \tag{S5}
$$
For the last step use
$\pounds_1(t)\equiv (1-t^p-(1-t)^p)/p$, $\pounds_1(t)=\pounds_1(1-t)$, and $\pounds_1(y)=-y^p\pounds_1(1/y)$ for nonzero residual arguments. If $c$ is a nonunit, $t\equiv0\bmod p^2$ and (S5) holds directly with $\pounds_1(1)=0$. In the Hamilton realization $g=A+Bj$, where $j$ acts as $J$ times conjugation with $NJ=-1$, the argument $(1-t)^{-1}$ for this relative frame is $NA/(NA+NB)$; interchanging the two eigenlines replaces it by its complement and leaves $\pounds_1$ unchanged.

To integrate $g_0$, apply the level-two computation of §1 to its tame-translated logarithms (the translations permute entire integral discs). Equations (S1) and (S5) give
$$
 \int g_0\,d\mu_z^+
 \equiv (p+1)h(z)
   \left(\frac{\log_p\Lambda}{p}
                +\pounds_1((1-t)^{-1})\right)\pmod p .
 \tag{S6}
$$
The logarithm of $\Lambda$ depends only on $d$ since $Q(x_0)=1$. Its contribution to the entire (S2) vanishes by the old complete scalar theta coefficient, with its original $137$ norm twist. Equation (S6) identifies the actual trivial-angle local term with the finite logarithm already occurring in the spherical Brandt calculation. It makes no claim of nonzero for the complete period.

## 3. The remaining tame angles

Choose any trace-zero unit $\theta\in\mathcal O_F^\times$ and write $v=\exp(p\theta k)$. The coefficient of $k$ in $g(\zeta v)/p$ modulo $p$ is
$$
 -\theta\left(
 \frac{c\zeta}{1+c\zeta}
 -\frac{\bar c\zeta^{-1}}{1+\bar c\zeta^{-1}}\right).
$$
Its coefficient of $\zeta^j$ for $1\le j\le p$ is
$$
       \frac{\theta}{1-t}
          \left((-c)^j-(-\bar c)^{m-j}\right)\pmod p .
 \tag{S7}
$$
This follows by expanding $(1+c\zeta)^{-1}$ as the length-$m$ geometric sum divided by $1-c^m$. All denominators are units. The constant coefficient is zero, and the $j=1$ and $j=p$ coefficients also vanish since $\bar c\equiv c^p\bmod p$. Equation (S7) concerns the first wild variation. The tame values $g(\zeta)/p$ and the other Fourier components must still be included in (S2), with the same signed endpoint distributions. In particular (S7) alone neither kills the full two characters nor tests whether the complete period in (S2) is nonzero.

The appearance of a first geometric derivative at a reverse edge in (A5) can be checked on one projective component: the rational differential with binary numerator $H_w$ has denominator $X^pY-XY^p$ and the projective differential numerator $X\,dY-Y\,dX$. Its simple-pole residues are, up to the fixed common sign, the endpoint values. On neighboring components the endpoint data are respectively $h(w')$ and $h(w)$, with the prescribed transports. A dualizing differential on a nodal curve requires opposite residues on its two branches. That condition on every edge would give $a_p(h)h=-(p+1)h$, which contradicts $a_p(h)=0$ and nonzero $h$ even modulo $p$. Allowing a bipartite sign would require $a_p(h)h=(p+1)h$, with the same contradiction. This rules out interpreting these uncorrected local differential expressions as a single regular dualizing differential. The signed integral (S2) uses the original spherical coefficient at $p$ throughout.