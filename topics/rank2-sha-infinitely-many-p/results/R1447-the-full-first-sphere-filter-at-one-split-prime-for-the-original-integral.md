# R1447 — 单辅助分裂素第一球上的完整原积分滤器

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-full-conductor-one-filter-at-a-single-split-prime-for-the-original-tilted-integral.md)。以下保留全部证明正文。

# The first sphere at a single split auxiliary prime and the full integral at its two marked vertices

Use the quartic tensor for the ordered pair $E_{225},E_{-1800}$, and the coefficient normalization of [the nonflatness theorem](../notes/2026-12-08-finite-nonflatness-of-the-actual-angular-integral-near-the-original-coefficient-225-row.md). Thus $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $B=K+jK$ with $j^2=-1$, $y_0=2-9\delta$, $h=9\delta+jy_0$, and $h^2=-490$. Put $J=\mathbf Q(h)$ and $L=KJ$. We retain the entire old vector, including both old torus uniformizers. Write $f$ for this vector and $\mu$ for its stabilized distribution at a sufficiently large good prime $p$ inert in $K$. Its total mass is zero. In the original angle $N(t)=-1$ put
$$
 M_0=\int 2\log_p(t)\,d\mu(t),\qquad
 M(z)=\int 2\log_p((1+zh)t)\,d\mu(t),
$$
where the argument in the second formula uses fractional linear action. The $M_0$ here is the original first integral. We show how to recover it to increasing precision with two marked vertices on the first sphere at one different prime for each precision. All other good places keep their spherical vectors. In particular the conductor at the varying place always has exponent one.

## The size of the auxiliary conductor

At a good place $q$ where the order is the standard one for $K+jK$, a rational quaternion $x+jy$ gives a vertex on the tree. Take its distance from the set of standard vertices $T(\mathbf Q_q)o_q$ for $T=K^\times/\mathbf Q^\times$. For a split $q$ this set is the entire standard apartment, and for an inert $q$ it is just $o_q$. If $x,y$ are integral, put $I=(x,\bar y)$ in $\mathcal O_K$. The distance is
$$
 d_q=v_q\left(\frac{Nx+Ny}{NI}\right).                              \tag{1}
$$
Indeed at split $q$ write the matrix as
$$
 \begin{pmatrix}x_+&-y_-\\y_+&x_-\end{pmatrix}.
$$
Multiplication on the left by an element of the local split torus permits independent scalings of the two rows. Removing their two common powers makes both rows primitive, and puts the resulting lattice at distance equal to its determinant valuation from the apartment. To verify minimality, if the scalings put the row minima at $a,b$, elementary divisors give distance to $o_q$ equal to $d_q+a+b-2\min(a,b)=d_q+|a-b|$. At an inert $q$ the order has basis $\mathcal O_{K,q}+j\mathcal O_{K,q}$, and removing the common rational uniformizer from both coefficients gives the formula by the same elementary-divisor computation. In either case the unit-torus stabilizer of an off-apartment vertex at distance $d>0$ is the congruence subgroup of depth $d$ in the projective torus. At split $q$ this follows by the action of the unit ratio on a unit slope modulo $q^d$, and at an inert place it follows by reducing the units of the unramified quadratic ring modulo $q^d$ and then dividing by scalar units. Formula (1) describes the torus orbit of the vertex; we use the actual projected vector separately below.

Write $z=A/B_0$ with coprime rational integers $A,B_0$. A representative of $1+zh$ has $x=B_0+9\delta A$, $y=y_0 A$ and norm $B_0^2+490A^2$. Since $(x,A)=1$, $(x,\bar y)$ divides $(\bar y_0)$, whose norm is $247$. At $3$ the norm is nonzero modulo $3$ since the two squares $B_0^2+A^2$ cannot sum to zero modulo $3$ unless both are zero. At $2$ and $5$ the valuations of the norm are at most one, by coprimality and the valuation one of $490$ there. Thus, using the original maximal integral coordinates at every $q\nmid30$, the conductor of the full good unit-torus orbit obeys
$$
 \frac{B_0^2+490 A^2}{2470}
       \ \le\ \prod_{q\nmid30}q^{d_q}\ \le\ B_0^2+490 A^2.           \tag{2}
$$
In particular this product is $\gg p^{2r}$ if $v_p(z)=r>0$. Conversely $z=A_0p^r$, for fixed $A_0$ divisible by the fixed old test levels, gives a product of this order. This elementary argument allows several good auxiliary primes. We next arrange just one.

## Simultaneous norms and a degree-one prime

Take a fixed rational modulus $M$ divisible to sufficient depth at $2,3,5$ for elements congruent to one to preserve the complete old vector and trivialize the finite factors of the inducing character $\varphi_{225}\Omega^{-1}$. Here the arithmetic version of $\varphi_{225}$ on principal prime ideals is a finite character times the generator. Include $7,13,19$ in $M$. In particular the embedding $J=\mathbf Q(\sqrt{-10})$ into $B$ sends $\sqrt{-10}$ to $h/7$ and requires the condition at $7$ for integrality in this choice of coordinates. Enlarge the fixed exponents if necessary. Take $p\nmid M$ as above. For every $r\ge1$ we can find a rational prime $q$ and integral elements $\beta\in\mathcal O_J$, $\lambda\in\mathcal O_K$ such that
$$
 N\beta=N\lambda=q,\qquad \beta\equiv\lambda\equiv1\pmod{M},\qquad
 \beta\equiv 2(1+p^rh)\pmod {p^{r+1}},\qquad
 \lambda\equiv2\sqrt{1+490p^{2r}}\pmod {p^{r+1}}.                   \tag{3}
$$
The square root in this formula is the one congruent to one. If $\beta=B_q+A_qh$ then $B_q,A_q$ are rational integers by the condition at $7$, $z_q=A_q/B_q$ has $v_p(z_q)=r$, and the projective conjugate $\bar\beta$ has parameter $-z_q$. For each fixed $p,r$ a positive-density set of primes can be used. We may choose one satisfying
$$
                          p^{2r}\ll q\ll_M p^{2084(r+1)}.             \tag{4}
$$
Both $q$ and its designated prime ideals will always mean the choices in (3).

Here are the actual local norm conditions. Put $\beta_p=2(1+p^rh)$ and $\lambda_p=2\sqrt{1+490p^{2r}}$. They have equal rational norm. If $p$ splits in $J$, then $L_p=K_p\times K_p$, and the two norms are $(Na_+,Na_-)$ and $a_+a_-$. Choose $a_+$ with the first prescribed unit norm and set $a_-=\lambda_p/a_+$. If $p$ is inert in $J$, identify its unramified completion with $K_p$, so $L_p=K_p\times K_p$ with the two copies of $K_p$ embedded diagonally and conjugate-diagonally. The norms to $J_p,K_p$ then read $a_+\bar a_-,a_+a_-$ respectively, up to the indicated choice of embedding. The equation $\bar a_-/a_-=\beta_p/\lambda_p$ has a solution by Hilbert 90. Dividing by a rational uniformizer power makes it a unit. Put $a_+=\lambda_p/a_-$. This proves compatibility at every sufficiently large inert study prime. At the old factors and $7,13,19$ prescribe the element one in $L$.

Take the class in the ray group of $L$ modulo $Mp^{r+1}\mathcal O_L$ of a principal ideal generated by an integral element with these local residues. A degree-one prime ideal in that ray class admits an integral generator $a$ with those residues. The two relative norms of $a$ give (3). Since $L/\mathbf Q$ is Galois, the underlying rational prime splits completely in $L$. To ensure it is prime to the modulus even if a local conductor drops in the full ray field, note that any ideal in the original ray class is by definition prime to the modulus. In the least-prime application the finitely many fixed excluded rational primes can instead be forced to ramify by enlarging their fixed exponents. The varying prime $p$ cannot be the designated prime: for sufficiently large $p$ it ramifies in the ray field, already in its cyclotomic subextension. Degree-one primes in the designated class have positive density by the prime ideal theorem for ray classes; the fibers over rational primes have size at most four. For the quantitative bound use Thorner and Zaman, Theorem 1.1, with ground field $L$, extension the ray class field, and the entire abelian Galois group as its abelian subgroup. Their definition (1–3) requires the norm of the prime ideal to be a rational prime. The ground field and its discriminant are fixed, and their parameter $\mathcal Q$ is at most $\mathrm{Norm}(Mp^{r+1}\mathcal O_L)\ll_M p^{4(r+1)}$. The larger exponent on this parameter in the theorem is $521$, proving the upper bound in (4). The nonzero integer $A_q$ is divisible by $p^r$ and $q=B_q^2+490A_q^2$, giving the lower bound. [Thorner–Zaman, Algebra & Number Theory 11 (2017), equations (1–3), (1–6), Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf).

## The two physical marks at this prime

All the vectors below have the initial old factors. For a first-sphere vertex $v$ at $q$ let $M_q(v)$ be the principal study integral after replacing the spherical vector at $q$ by the translate to $v$. This definition respects the initial marked torus and the chosen $p$-stabilization. Indeed left translation by a rational quaternion $g$ integral and invertible at $p$ fixes the root and predecessors there and replaces the full away-from-$p$ vector by its adelic translate. With right translation $R(g^{(p)})$ the mass on a $p$-shadow becomes the old mass on its inverse image by $g_p$, so the integral reads $\int 2\log_p(g_p t)\,d\mu(t)$. For $g=\beta,\bar\beta$ in (3) the only nontrivial away-from-$p$ component of this operation is the specified vertex at $q$: all other good places are integral units and the entire fixed old test is preserved. Thus the two actual full integrals are $M(z_q),M(-z_q)$ respectively.

There are two axial vertices for the split $K$-torus at $q$, and its units permute the other $q-1$ vertices simply transitively through $\mathbf F_q^\times$. Both marked vertices are off the apartment. For example by (1) the distance is one for $g=\beta$ and its conjugate, since their norm is the prime $q$ and their possible common row factor has norm dividing $247$. The unit average of the translated spherical vector on this orbit is therefore the total unnormalized Hecke operator minus the two axial translations, divided by $q-1$. The eigenvalue is the arithmetic $a_q=\lambda+\bar\lambda$, since $\lambda\equiv1$ on the full old modulus of $\varphi_{225}\Omega^{-1}$, and the center of this transfer is trivial. The two axial translations have principal integrals exactly $M_0$: use $\lambda$ and $\bar\lambda$ as rational representatives. At $p$ each changes the angle by multiplication by a fixed unit, whose logarithm is added to the test and integrates to zero against the original mass zero. At all old places these representatives are in the specified stabilizer. This direct calculation keeps any unramified study-character rotation before differentiation.

Let $N_q(v)$ denote the sum of the projections to *all nontrivial* characters of this unit orbit, evaluated by the original study integral. Equivalently subtract the true trivial unit average from $M_q(v)$. For either mark the same scalar is subtracted, giving
$$
 N_q(v_\pm)= (1-c_q)M_0+M(\pm z_q)-M_0,\qquad
 c_q=\frac{a_q-2}{q-1},\qquad 1-c_q\equiv\frac13\bmod p.            \tag{5}
$$
In fact $q\equiv4$ and $a_q\equiv4\bmod p$. All the appearances of division by $q-1$ are thus by units in the actual study completion. The nontrivial part here is a sum over the complete unit-conductor-one spectrum; possible global character constraints do not require inserting any arbitrary nonzero projection. This definition keeps the individual complex or $p$-adic character embeddings out of the total scalar (5).

One may label $v_-$ from $v_+$ by an explicit unit in $\mathbf F_q^\times$. In the chosen split coordinates the two eigenline slopes of $h$ at $q$ are $(9\delta-s)/\bar y_0$ and $(9\delta+s)/\bar y_0$, with $s^2=-490$ and the sign selected by the prime over $q$ of $J$. These are distinct nonzero finite slopes. The reductions of $\beta,\bar\beta$ each have rank one and image on opposite lines. Hence, up to interchanging the labels, the unit slope ratio is
$$
 R_q=\frac{9\delta+s}{9\delta-s}\pmod{\mathfrak q},
$$
where the two signs correspond to a prime of $L$ over $q$. Its lift belongs to $\mathbf Q(\sqrt{30})$ and is not a root of unity: it is real, neither $1$ nor $-1$. In particular the difference $N_q(v_+)-N_q(v_-)$ compares the marked Fourier sums with the actual relative phase $\chi(R_q)$, or its inverse in the dual convention.

Let $d=6k_0$ be the first angular degree in the nonflatness theorem, fixed for this $p$. Set $J_n=\int t^n\,d\mu(t)$. These are rational $p$-adic integers, vanish if $6\nmid n$, and at least one of $J_d,J_{-d}$ is nonzero. The first two Taylor coefficients of the tilted change are
$$
 a_*=\frac2d(\bar y_0^{\,d}J_d-y_0^{\,d}J_{-d}),\qquad
 b_*=-18\delta(\bar y_0^{\,d}J_d+y_0^{\,d}J_{-d}).
$$
For the second, differentiate the factors $(1+9\delta z)^{-d}$ and $(1-9\delta z)^{-d}$ of the first angular mode. The next possible angular mode has degree at least $d+6$. Both displayed coefficients are nonzero. Otherwise, when both moments are present, $(y_0/\bar y_0)^d$ would be rational over $\mathbf Q_p$. It would then equal its inverse; the distinct split-prime valuations of $y_0,\bar y_0$ at $13$ or $19$ exclude this. When only one moment is present the assertion is immediate. Therefore the half sum of the marks in (5) is $(1-c_q)M_0+a_* z_q^d+O_p(z_q^{d+2})$ and their half difference is $b_*z_q^{d+1}+O_p(z_q^{d+3})$. As $r\to\infty$ the ratio of the difference to $z_q$ times the sum tends to $b_*/a_*$ if $M_0=0$, and to zero otherwise. This statement is about two vertices on the *same* prime sphere for every $r$.

## A rational filter on the complete conductor-one spectrum

Fix $\tau=2+\delta$, of norm $7$, and $u=\bar\tau/\tau$. Let $H\ge1$ be an integer independent of the choice of the prime $q$, and impose on $a$ in the preceding ray construction the stronger fixed-place congruence $a\equiv1\bmod 7^{2H+c}$, with $c$ large enough once for the order and the fixed moduli. We are free to let $H$ grow with $r$. We still have (3) and the effective update of (4)
$$
                   p^{2r}\ll q\ll C^{H+1} p^{2084(r+1)},             \tag{6}
$$
with an absolute constant $C$ after fixing the old data. For $0\le j\le2H$ use $g_{j,\pm}=\tau^j\beta_\pm\tau^{-j}$ with $\beta_+=\beta$ and $\beta_-=\bar\beta$. At $7$ the initial matrix is congruent to the identity to depth $2H+c-O(1)$ (passing from $\sqrt{-10}$ to $h/7$ can cost one). The matrix entries of conjugation by $\tau^j$ cost at most $j$ powers of $7$, since $\tau$ is integral of norm $7$. Thus each $g_{j,\pm}$ really is a maximal-order unit there. At other places away from $q,p$ the same fixed old line is preserved, and every good component is still spherical. At $q$ the vertices are $u_q^jv_\pm$ in unit slope coordinates: $\tau$ acts by the ratio of its second to its first diagonal entry, and $\tau^{-j}$ on the right fixes the base vertex. Here $u_q$ denotes the reduction of $u$ at the marked prime of $K$ over $q$. At $p$ the action instead sends the coefficient $y_0$ of the tilted row to $u^j y_0$ while leaving the $K$-coefficient $1+9\delta z$ fixed. These are statements about the same rational quaternion and involve no independent reorientation of the $p$-axis.

For the entire sum at the positive mark set $N_j=N_q(u_q^jv_+)$. Define explicitly a shift on this finite orbit by $(T W)(v)=W(u_q v)$, so that evaluating $T^j N_q$ at $v_+$ gives $N_j$. On a scalar Fourier character it multiplies by that character's value at $u_q$. This convention does not change the normalized reciprocal filter
$$
 P_H(X)=\prod_{k=1}^H(X-u^{6k})(X-u^{-6k})\ \in\ \mathbf Q[X].
$$
The entries of this polynomial are integral at $p$. The exact full-orbit functional is
$$
 \mathcal E_{q,H}=
       \frac{(P_H(T)N_q)(v_+)}{P_H(1)}
       =\sum_{\chi\ne1}\frac{P_H(\chi(u_q))}{P_H(1)}
                                     N_{q,\chi}(v_+),                \tag{7}
$$
where the projections are formed by the probability average on $\mathbf F_q^\times$; equivalently (7) is a rational linear combination of the $2H+1$ marked vertex values. An inverse in the Fourier labeling permutes the labels with the corresponding change of their phases. The definition by $T$ fixes the shift even in that convention. The value $P_H(1)$ is nonzero since $u$ has opposite nonzero valuations at the two primes over $7$.

Apply the exact nonflatness expansion to $g_{j,+}$ before filtering. Its term for $n=6k\ge6$ is
$$
 \frac{2z_q^n}{n}\left(
     \frac{\bar y_0^{\,n}J_n u^{-jn}}{(1+9\delta z_q)^n}
       -\frac{y_0^{\,n}J_{-n}u^{jn}}{(1-9\delta z_q)^n}\right).
$$
The additive logarithm from the constant factor $\bar x/x$ with $x=1+9\delta z_q$ multiplies the total original mass zero. Every old state in (7) uses this same original distribution via rational translation; no separate mass-zero assertion is assumed for an individual new $q$-character. Likewise, the two axial terms in the trivial unit average contribute their actual original $M_0$ under the preceding probability normalization. Consequently (7) is $(1-c_q)M_0$ plus the sum of the last display over $k>H$, with $u^{\mp jn}$ replaced by $P_H(u^{\mp n})/P_H(1)$. For $1\le k\le H$ the complete angular term, including all orders of its denominator, vanishes exactly.

For $t=\operatorname{ord}(u^6\bmod p)$, the order of the residue of $u^6$, write $w=v_p(u^{6t}-1)$. The order is prime to $p$ and $w\ge1$. The local lifting formula for principal units yields
$$
 v_pP_H(1)=2\lfloor H/t\rfloor w+
                              2v_p(\lfloor H/t\rfloor!).
$$
One can bound this uniformly without a non-Wieferich hypothesis. The nonzero algebraic integer $\bar\tau^{6t}-\tau^{6t}$ has ordinary absolute value at most $2\cdot7^{3t}$. At the inert prime its absolute norm is divisible by $p^{2w}$, so $w\le(3t\log7+\log2)/\log p$. Using the elementary factorial estimate gives $v_pP_H(1)=O(H/\log p+H/(p-1))$ with an absolute constant. Since all $J_n$ are integral and the two denominators are units, for every such $p,r,H$ we have
$$
 v_p\big(\mathcal E_{q,H}-(1-c_q)M_0\big)
 \ \ge\ 6(H+1)r-\log_p(6(H+1))-v_pP_H(1).                          \tag{8}
$$
Here $\log_p$ applied to a positive real in a valuation *bound* means its ordinary real logarithm to base $p$. Indeed $nr-\log_p n$ is increasing for $n\ge6$ and $r\ge1$. This proves (8) from the entire tail and it applies unchanged at the negative mark.

All rational coefficients in (7) have logarithmic height $O(H^2)$, uniformly in the study primes. Each reciprocal quadratic factor has denominator dividing $7^{6k}$ and on the complex unit circle both roots have absolute value one. A common denominator for $P_H$ and $P_H(1)$ divides $7^{3H(H+1)}$, and their archimedean coefficients have absolute value at most $4^H$. The asserted bound follows for each coefficient after division by the nonzero rational $P_H(1)$. Also $(1-c_q)^{-1}=(q-1)/(q+1-a_q)$ has height $O(\log q)$ and is a unit at $p$.

In particular fix $p$ and take $H=\lfloor\sqrt r\rfloor$, choosing a prime as in (6) for each $r\to\infty$. Then $\log_p q\asymp r$, and every rational coefficient of the normalized complete conductor-one test $\mathcal E_{q,H}/(1-c_q)$ has logarithmic height $O_p(\log q)$. If $M_0\ne0$, its valuation at $p$ equals $v_p(M_0)$ for every sufficiently large $r$. If $M_0=0$, its valuation is at least $6(H+1)r-O_p(H+\log(H+1))$, so its ratio to $\log_p q$ tends to $+\infty$ (including possible exact zero). Formula (8) also supplies the corresponding high-precision approximation when $M_0$ is nonzero. This dichotomy uses only the true nontrivial first-sphere spectrum at one prime and retains the same original old and study data across that spectrum. The height estimate is for its rational test coefficients. A comparison of that size with the valuation of the resulting $p$-adic period itself, sufficient to force $M_0\ne0$ for infinitely many $p$, is still missing.
