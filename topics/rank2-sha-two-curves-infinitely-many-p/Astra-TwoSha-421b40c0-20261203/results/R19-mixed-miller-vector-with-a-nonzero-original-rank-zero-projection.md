# R19 — A mixed weight-one Miller vector has a nonzero original rank-zero character projection

**已证明；中间进展。** 构造保留真实标记及函数因子上的特征投影；没有假设或证明两原Mellin低阶共同非零。

Put $a=137$, $b=219$, $D=ab=30003$ and use the four actual rows $f_d=-\tfrac14d\log R_d/dZ$ of R15, where $Z=\bar\lambda z$ on $E_1$. All geometric constructions below are fixed before the inert research prime varies. We exhibit an effective, very large bound for the number of factors. The construction produces a nonzero genuine $\chi_D$-projection from mixed marked functions and its exact cancellation in the original arithmetic-point value of the unprojected vector.

## A finite nonzero moment of the original marked functions

Use the coordinate $Y=-\bar\lambda/v$ and $G_d$, so $f_d$ is a common nonzero constant times $(dY/dz)G_d(Y)$. Put
$$
                    g=f_a f_b/f_1^2=G_aG_b/G_1^2.
$$
For $d=1$ there is one mark $\mathcal C=\beta/\bar\lambda$ and $G_1=u/(1-u^2Y^2)$, $u=v(\mathcal C)/\bar\lambda\ne0$. Thus $G_1$ has no zero at any finite $Y$. At $Y=\infty$ each $G_d$ is $O(Y^{-2})$, while $G_1$ has exact order two there in the parameter $1/Y$. Hence $g$ is regular there. Every possible pole of $g$ lies above a pole of $G_a$ or $G_b$, and these supports are disjoint. The $Y$-map has degree two with deck involution $P\mapsto T_0-P$. Its ramification points satisfy $2P=T_0$ and therefore have $2$-power order. At the two original odd pole supports the map is unramified. Consequently all poles of $g$ on $E_1$ are simple; their number is at most $2(136^2+8\cdot72^2)=119936$, using the actual numbers of $Y$-poles from [the minimal marked functions](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md). The function $g$ is nonzero since both marked functions have poles. It is even and $g(O)=0$ by the two original central zeros and $f_1(O)\ne0$.

Let $\mathcal A_D$ be the positive primary orbit of primitive $D\bar\lambda$-division points $P_{D,u}$. The map $u\mapsto1+\bar\lambda u\bmod D$ is bijective, so its size is
$$
       s=136^2\cdot8\cdot72^2=767066112 .
$$
These points have odd annihilator $D$ and meet no pole of $g$. Since the degree of a nonzero rational function's zero divisor equals the degree of its pole divisor, at least one $g(T)$ on $\mathcal A_D$ is nonzero.

Write $A_2=\beta/2$, $B_2=iA_2$ and $S(P)=iP+B_2$. The dyadic translation formula of R14, with constant $-1$ for $d=1$ as in R15, gives $f_d(SP)=i^{-1}f_d(P)$ and hence $g(SP)=g(P)$. The primary Gaussian ray element $1\bmod\bar\lambda$, $i\bmod D$ maps each point $T$ in the positive orbit and in its negative to $S(T)$. Its odd part is rotated by $i$ and its dyadic part is fixed because $(1-i)(\pm\mathcal C)=B_2$. Its action on $\mathcal A_D$ has orbits of size four since the odd part is primitive and $i^j-1$ is a unit modulo $D$ for $j=1,2,3$.

It follows that the number $k$ of distinct nonzero values of $g(T)^2$ is at most $s/4=191766528$. If all power sums $\sum_{T\in\mathcal A_D}g(T)^{2j}$ for $1\le j\le k$ were zero, the nonzero multiplicities of the distinct values would solve a homogeneous system with determinant the Vandermonde determinant times their nonzero product. This is impossible in characteristic zero. Fix the least positive even $r$ with
$$
               A_r=s^{-1}\sum_{T\in\mathcal A_D}g(T)^r\ne0.
       \qquad\text{Then}\qquad 2\le r\le383533056.               \tag{1}
$$
This bound is an existence bound, not a numerical determination of the least $r$. The scalar $A_r$ is a fixed algebraic number. In fact it lies in $I=\mathbf Q(i)$: $G_aG_b$ has coefficients in $\sqrt D\,\mathbf Q(Y)$ by the marked descent, $G_1$ is defined over $I$ by its dyadic point, and the even power removes the quadratic coefficient character. The positive orbit is invariant under $\operatorname{Gal}(\overline{\mathbf Q}/I)$.

## Separating all poles while preserving their values on the desired orbit

Choose $r$ distinct rational primes $\ell_j\equiv1\bmod4D$, for example the first $r$ in increasing order. Define
$$
 g_j(P)=g([\ell_j]P)-\ell_j^{-1}g(P),\qquad
 h(P)=f_D(P)\prod_{j=1}^r g_j(P),\qquad L_0=4D\prod_{j=1}^r\ell_j .
$$
All old poles of $g$ are fixed by $[\ell_j]$. In the local invariant coordinate the pullback scales their simple polar coefficients by $1/\ell_j$, so the subtraction cancels each old pole. Any new pole has nontrivial $\ell_j$-primary component and other odd part of annihilator $a$ or $b$. Its order at $\ell_j$ divides $\ell_j$, since it maps to an old pole under $[\ell_j]$. The new supports for different $j$ are pairwise disjoint. They also avoid the $D$-primitive poles of $f_D$. All poles of $h$ are therefore simple $L_0$-torsion points, and all have odd part. For $T$ on the positive or negative $D$ orbit,
$$
 \operatorname{res}_T(h\,dZ)=c_0\,g(T)^r\operatorname{res}_T(f_D\,dZ),
                \qquad c_0=\prod_j(1-\ell_j^{-1})\ne0.           \tag{2}
$$
Multiplication by $\ell_j$ fixes $B_2$ and commutes with $S$, so $g_j$ is $S$-invariant and $h(SP)=i^{-1}h(P)$. It is even and satisfies $h(O)=0$.

For all sufficiently large primes $p\equiv-1\bmod L_0$, put $m=-p$. This progression has positive Dirichlet density. Trace under $[m]$ of $h$ has the same residues as $mh$ because $[m]$ fixes each simple pole. Its constant difference from $mh$ transforms by $i^{-1}$ under $S$ since $mB_2=B_2$; hence it is zero. Choose fixed normalized Miller functions $u_T$ with $\operatorname{div}u_T=L_0([T]-[-T])$, $u_T(O)=1$, $u_{-T}=u_T^{-1}$. The points are defined over the local $\Phi=\mathbf Q_{p^2}$ as in R15 by $\mathrm{Frob}_p^2=[-p]$. The same divisor and pairing argument as in R15 gives $\operatorname{Norm}_{[m]}u_T=u_T$. Their formal restrictions and inverses are integral outside fixed bad denominators. In additive tensor notation the vector
$$
 U_h=\frac1{2L_0}\sum_T\operatorname{res}_T(h\,dZ)[u_T]           \tag{3}
$$
has $d\log U_h/dZ=h$: the residues agree and the constant difference satisfies $p^2 c=-pc$. Define $U_{f_D}$ by the same recipe using the $D$-marks. In fact $U_{f_D}=-[R_D]/4$, since their logarithmic divisors agree in the tensor space and the functions were normalized at $O$.

## The actual character projection and the cancellation that remains

Let $K$ be the fixed division field over $I$ of all the tame $L_0$-marks and $G=\operatorname{Gal}(K/I)$. On the **function factor** of the tensor in (3), with its scalar coefficients held fixed, act by the character idempotent $e_D=|G|^{-1}\sum_{\sigma\in G}\chi_D(\sigma)^{-1}\sigma$, where $\chi_D(\sigma)$ is the sign on $\sqrt D$. At the primes under consideration the idempotent and all scalar coefficients are integral after removing finitely many fixed prime divisors. If $T$ belongs to one of the auxiliary supports with odd part supported on $a,\ell_j$, its stabilizer contains a Gaussian ray element trivial at these factors and the dyadic modulus but with norm-Jacobi sign $-1$ at a prime of $b$. Likewise for odd part supported on $b,\ell_j$ use a prime of $a$. These elements exist by the Chinese remainder theorem in the primary CM torsion action: all residue units at odd moduli occur independently when the multiplier is $1$ on the dyadic modulus. The normalized $u_T$ is fixed by its stabilizer. Hence each of these $e_D[u_T]$ is zero. No auxiliary pole is silently put into the primitive orbit.

On $\mathcal A_D$, $G$ is transitive and the original residues $\rho_T=\operatorname{res}_T(f_D\,dZ)$ are proportional to the Jacobi signs, with nonzero common proportionality factor. This follows directly from $f_D=-\tfrac14 d\log R_D/dZ$ and the full pole multiplicities. In particular $\rho_{\sigma T}=\chi_D(\sigma)\rho_T$; the residues lie in $\mathbf Q$. Also $\sigma[u_T]=[u_{\sigma T}]$ by normalization, so $e_D[u_{\sigma T}]=\chi_D(\sigma)e_D[u_T]$. In the weighted sum each product $\rho_T e_D[u_T]$ is constant over the positive orbit. The negative orbit gives the same average because $g$ is even, $\rho_{-T}=-\rho_T$ and $u_{-T}=u_T^{-1}$. Moreover $e_DU_{f_D}=U_{f_D}$. Applying (1)–(3) now gives the genuine fixed equality
$$
                        \boxed{e_D U_h=c_0 A_r\, U_{f_D}\ne0.}    \tag{4}
$$
The equality precedes the local Mellin evaluation; its right side is the original primitive $\chi_D$ unit on the minimal marked curve. At every sufficiently large prime in the progression the common nonzero scalar in (4) is a $p$-unit. With the primitive normalization of R15 one has
$$
 \mathscr M_{e_DU_h}(0)=(1+p^{-1})c_0 A_r f_D(O)\ne0,
 \qquad \mathscr M_{U_h}(0)=0.
$$
Consequently $\mathscr M_{(1-e_D)U_h}(0)=-\mathscr M_{e_DU_h}(0)$ at each such prime. This example permits the rank-zero character to survive in the precise function-factor idempotent, even with a single fixed nonzero scalar for all the primes. The construction uses ordinary multiplication of marked Fourier functions, division by the rank-zero Fourier function, and removal of old poles by pullback and subtraction. These operations do not propagate the two individual original low Mellin jets to the idempotent in (4). The already unconditional zeros $f_a(O)=f_b(O)=0$ suffice to produce the observed local cancellation; possible simultaneous high Mellin orders of the two original rows are consistent with it.