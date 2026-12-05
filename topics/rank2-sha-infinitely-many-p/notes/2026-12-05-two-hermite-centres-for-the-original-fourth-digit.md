# The two Hermite centres for the original derivative traces

Let $h=(p-1)/6$, $z=17/y^2$, $t=-x/y$, $J(z)=t^6=(z/17)(1-z)^2$, and $W=W_p$ as in [the note on positive Mellin weights](2026-12-05-positive-mellin-weights-and-four-tame-blocks.md). Write $S_k(z)=(W/t)^k\in\mathbb Z_p[[z]]$ for $k=2,3$. All congruences use the selected ordinary split prime $\mathfrak p=(\pi)$ with $\pi\bar\pi=p$. Let $\Psi_\pi(z)$ be the distinguished monic polynomial of degree $h$ of the nonzero $\mu_6$-orbits on the formal kernel. Indeed $z(T)$ is a uniformizer of the degree-$h$ tame invariant field, and its polynomial is Eisenstein. Let $R_k(z)$ be the degree $<(k+1)h$ distinguished remainder of $S_k$ modulo $\Psi_\pi^{k+1}$. One may lift its coefficients modulo $p^4$ to ordinary integers. Then for $F_k=t^k gR_k(z)$ the trace $C_k=\sum_{P\in E[\pi]}D^kF_k(P)$ agrees modulo $p^5$ with the trace of [the two-pure-derivative note](2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md). The formal multiple of $\Psi_\pi^{k+1}$ and its first $k$ derivatives vanish at all nonzero kernel points. A coefficient-lift error lies in $p^4t^{k+6}\mathbb Z_p[[t]]$ after multiplication by $t^kg$. Its $k$th derivative has trace in $p^5\mathbb Z_p$ by local Galois invariance and $v_p(t(T))=1/e$. The summands at $O$ are zero. These remainders are for the specified prime.

Write $\mathcal A$ for the old poles of $g$ and $r_A=\operatorname{Res}_A(g\varpi)$. On the old divisor let $\rho$ be the action of $[\pi]$. Define $K_\rho\in K[z]$ of degree less than the number of distinct old $z$-values by interpolation of
$$
 K_\rho(z(A))=y([\rho]A)/y(A).
$$
The arguments are primitive conductor points, so the denominators are nonzero. The ratios are constant on each $\mu_6$-orbit and Galois covariance descends the interpolating polynomial. Let $\chi_2(\pi)=x([\pi]B)^2/x(B)^2$ at any nonzero two-torsion point $B$. The group $(\mathcal O_K/2)^\times$ has order three and the $\mu_3$-action maps onto it, so this scalar is independent of $B$. Set
$$
 L(\xi)=\sum_{n\ge0}\frac{(2/3)_n}{n!\,(2n+1)}\xi^n .
$$
Here $\operatorname{CT}_\infty$ denotes the coefficient of $z^0$ in the Laurent expansion in $1/z$. Then
$$
 \frac{C_2}{2\pi^3}\equiv
 -\operatorname{CT}_\infty(gR_2K_\rho)
 +\pi\chi_2(\pi)\operatorname{CT}_\infty(gR_2 L(1/z))
 \pmod{\pi^2},
 \tag{1}
$$
and
$$
 \frac{C_3}{6\pi^4}\equiv
 17^{4h}[z^{4h}]\big(g(1-z)^{4h+1}S_3\big)\pmod\pi.
 \tag{2}
$$
Together these give $9C_2+4C_3$ modulo $\pi^5$ and the exact original sufficiency test from the two-derivative note.

For (1), every old pole of $F_2$ is at most simple; at the three nonzero two-torsion points the function is even in the local additive parameter $w_B$ and has pole order at most $2+2(3h-1)-2=p-3$, since $g$ has an even zero there. The distribution formula therefore retains only $2\pi^3\sum_A r_A t(A)^2R_2(z(A))y(\pi A)$ and $6\pi^4\sum_B x(\pi B)^2u_{B,2}(F_2)$. At old points use
$$
 t^2y\varpi=-\frac{dz}{6z}.
$$
Passing to the degree-six quotient gives the first constant term of (1), because $g(0)=0$ and $R_2,K_\rho$ are polynomials. At $B$ put $\xi=1/z=y^2/17$. The identities $x^3=x(B)^3(1-\xi)$ and $\varpi=dy/(3x^2)$ give $3x(B)^2 w_B=yL(\xi)$ exactly. Consequently the sum over $B$ of $x(\pi B)^2\operatorname{Res}_B(w_B F_2\varpi)$ is $\chi_2(\pi)\operatorname{CT}_\infty(gR_2L(1/z))/3$, using the sum of ramification indices six over infinity. This proves (1).

For (2), the poles of $F_3$ at the nonzero two-torsion points have only odd principal powers and order at most $3+2(4h-1)-2=8h-1<2p$. All old poles are at most simple. For $j\ge3$ the wide-window denominator bound gives $v_\mathfrak p(\pi^{j+3}u_{B,j}D^3Z_j(-\pi B))\ge j+3-1\ge5$ for sufficiently large $p$. The only surviving term is $-6\pi^4\sum_B\operatorname{Res}_B(F_3\varpi)x(\pi B)^2$, now summing all poles. Frobenius gives $x(\pi B)^2\equiv x(B)^{2p}$ in the residue field. At a two-torsion point $x^2-x(B)^2$ vanishes to order at least two, so $x^{2p}-x(B)^{2p}$ vanishes to order at least $2p$ on the special fibre. At an old simple pole just the constant matters. Thus the sum equals $-\operatorname{Res}_O(F_3 x^{2p}\varpi)$ modulo $\pi$. Finally
$$
 t^3x^2\varpi=(1-z)\frac{dz}{6z},\qquad x^{2p-2}=17^{4h}(1-z)^{4h}z^{-4h}.
$$
The ramification at $O$ is six and $R_3\equiv S_3\bmod(p,z^{4h})$. Since $g(0)=0$, these identities prove (2).

## The leading coefficient without a ray

For $n\in\mathbb Z$ put $s_{n,\rho}=\sum_A r_A t(A)^2y(\rho A)z(A)^n$. As $z=17/y^2$ one has $s_{n+3h,\rho}\equiv(17/p)s_{n,1}\bmod\pi$. At negative indices $s_{-j,1}=[z^j]g$ for $j>0$, by the residue theorem applied to $gz^{-j}dz/z$ and regularity at infinity. It follows that
$$
 \frac{C_2}{2\pi^3}\equiv(17/p)[z^{3h}](gS_2)\pmod\pi .
$$
Equivalently $[z^{3h}](gS_2)=-17^{-3h}\operatorname{Res}_O(gW^2y^p\varpi)$. In the integral $W$-coordinate, $y$ has initial term $-W^{-3}$ and all other powers are positive, by the $\mu_6$-action. Thus $(17/p)[z^{3h}](gS_2)\equiv[W^{3e}](g(w(W))\,dw/dW)\bmod\pi$. Similarly the right side of (2) is $[W^{4e}](g(w(W))\,dw/dW)\bmod\pi$, since $x^2$ starts with $W^{-4}$ and all other powers are positive.

## Frobenius quotients in the second digit

There is also an exact rewriting of the first term in (1). The function $y^p$ vanishes to order $p$ at all nonzero two-torsion, greater than the pole order of $F_2$ there. The residue theorem on $F_2y^p\varpi$ therefore gives
$$
 \sum_{A\in\mathcal A}r_A t(A)^2R_2(z(A))\,y(A)^p
 =-\operatorname{Res}_O(F_2y^p\varpi)
 =17^{3h}[z^{3h}](gR_2).
$$
Put $\delta_p(x)=(\sigma x-x^p)/(\pi\sigma x)$ for the residue-field Frobenius lift $\sigma$ acting on the old torsion field (thus $\sigma y(A)=y(\pi A)$). These are integral at the chosen prime for the fixed units in use. The exact replacement in (1) is
$$
 -\operatorname{CT}_\infty(gR_2K_\rho)
 =17^{3h}[z^{3h}](gR_2)+
 \pi\sum_A r_A t(A)^2 R_2(z(A))y(\pi A)\delta_p(y(A)).
$$
All fixed coordinate values under consideration are units outside fixed exclusions. Modulo $\pi$ the map $\delta_p$ is additive on products. From $y(A)^2=17/z(A)$ it follows that $2\delta_p(y(A))\equiv\delta_p(17)-\delta_p(z(A))$. The uniform $\delta_p(17)$ term in the second digit multiplies the complete leading coefficient, so it vanishes whenever that leading coefficient is zero. The relative old-coordinate quotients retain their weights $R_2(z(A))$; the second-centre term in (1) also remains.

## The first lift of the moving divisor

Put $\Psi_\pi(z)=z^h+\pi A_\pi(z)$ with $\deg A_\pi<h$. The quotient $[\pi](t)/t=\Psi_\pi(z)U_\pi(z)$ with $U_\pi\in\mathbb Z_p[[z]]^\times$ follows from formal Weierstrass division and invariance under $\mu_6$. The two sides have the same nonzero geometric kernel points, with their sixfold orbits identified under $z$. Reduction gives $U_\pi(z)\equiv17^{-h}(1-z)^{2h}\bmod\pi$ since $[\pi](t)\equiv t^p$. In degrees below $h$ in $z$, all necessary Abelian logarithm and exponential coefficients have indices $<p$ and are integral, so $[\pi](t)/t=t(\pi w(t))/t\equiv\pi H(z)\bmod(\pi^2,z^h)$ with $H=w/t$. Therefore
$$
 A_\pi(z)\equiv17^h [z^{<h}]\big((1-z)^{1/3}H(z)\big)
 =17^h\sum_{j<h}\frac{(2/3)_j}{j!(6j+1)}z^j\pmod\pi .
$$
Indeed $-2h\equiv1/3\bmod p$, and $dw=t\,dz/(6z(1-z))$. For $b_j=[z^j]S_2$, polynomial division by $\Psi_\pi^3$ now gives
$$
 R_2\equiv\sum_{j<3h}b_jz^j-
 3\pi z^{2h}[z^{<h}]\left(A_\pi(z)\sum_{i<h}b_{3h+i}z^i\right)
 \pmod{\pi^2}.
$$
This follows by reducing $z^{3h}\equiv-3\pi z^{2h}A_\pi(z)$ modulo $(\pi^2,\Psi_\pi^3)$. Terms of degree at least $4h$ reduce to zero modulo $\pi^2$.

The fixed kernels in (1) and (2) and the first lift of the division polynomial do not make $R_2$ common across primes. Its remaining coefficients are the angular coefficients of $W/t$, involving the original moving exponential coefficients and their powers. A favorable estimate on the actual complete constant terms as $p$ varies remains open.
