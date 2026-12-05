# The actual ordinary analytic disk detects the full marked divisibility

Fix a sufficiently large good Gaussian-ordinary prime $p$ and either ordinary place. Work in the canonical ordinary Igusa frame of the fixed compact marked source. Its coordinate is $x=w_{\rm ST}-1$, its horizontal coordinate is $u=\Omega_p^2\log(1+x)$, and the prescribed line and parameter differ from this frame through integral unit changes. Use the same $V=V_j$, $\mathcal A_b$, eight fixed norm-one rotations and two original multiplication measures as R98. In particular
$$
                  \mathcal A_b V=(T_j-1)H,\qquad
 H(x)=\int_{\mathbf Z_p}(1+x)^z\,d\nu(z),                       \tag{1}
$$
with the compact Hodge factor absorbed into the fixed unit normalization, and $\nu$ is R65's pushforward of the original two measures by multiplication. Let $O$ be the unramified valuation ring containing the old coefficients and marker. Use tame projections after adjoining the finite tame values when needed. No generation hypothesis or nonsplitting of the marker field at $p$ is assumed in this note.

Put $\kappa=1+p,\ d_i=\log\langle\gamma_i\rangle/\log\kappa$, and $\epsilon_i=\omega(\gamma_i)$. For a tame character $\chi$, in the original Mellin parameter define
$$
 W_\chi(T)= {\cal A}_b\big(\chi(\epsilon_i)(1+T)^{d_i}:1\le i\le8\big),
 \quad E_{\chi,j}(T)=\chi(\epsilon_j)(1+T)^{d_j}-1,\quad
 P_\chi(T)=M_{137,\chi}(T)M_{219,\chi}(T).
$$
The convention is integration against $\chi(z)(1+T)^{\log_\kappa\langle z\rangle}$ on units. In this convention the unit-substitution eigenfactor is as written. The sector projector on the distributions is chosen so that this test is retained. The original product $P_\chi$ is its actual integral against $\nu^\times$. By the 49-atom argument $W_\chi$ is nonzero of $\mu=0$, at every tame character. Write $D_\chi$ for its actual distinguished degree in this parameter, including any factor $p^t$ from the depth of the common wild subgroup.

**Ordinary disk theorem.** At each such $p$ the following are equivalent:
1. The true physical $V$ extends to the entire centered open ordinary disk $|x|<1$.
2. For every $\chi$ the distinguished polynomial of $W_\chi$ divides $E_{\chi,j}P_\chi$ in $O[[T]]$.
3. The actual full $V$ is the Amice transform of an integral bounded measure on $\mathbf Z_p$ in the normalized Igusa frame.

For a single character these same assertions hold for its projected section and its own polynomial. In fact if $1\le D_\chi\le D$, $p$ sufficiently large compared to $D$, then analyticity of the projected section on a centered disk of radius strictly greater than $p^{-1/(4Dp)}$ suffices for its divisibility and boundedness. Thus $D=48$ gives $p^{-1/(192p)}$ at an actual degree-$\le48$ branch; at $t=0$ this includes the original principal branch even at marker-split places. The statement with that numerical radius is not asserted for a branch whose actual degree is larger. A unit symbol has no roots to check.

**Mahler pairing with the clopen unit annulus.** Write $V=\sum_n a_n x^n$; finite radius hypotheses below may instead be applied to its tame projection. If $b_n$ are the Mahler coefficients of a test $\varphi(z)$, the pairing is $\sum_n a_n b_n$ whenever it converges. This construction also makes sense uniformly for a test depending analytically on $T$, by taking norms in the $T$-disk algebra. For the tests
$$
 \varphi_T(z)=
 \begin{cases}
 \chi(z)(1+T)^{\log_\kappa\langle z\rangle},&z\in\mathbf Z_p^\times,\\
 0,&z\in p\mathbf Z_p ,
 \end{cases}                                                   \tag{2}
$$
first choose any strict closed weight disk $|T|\le p^{-w}$ with $w>0$. Choose $h\ge1$ so large that $\|(1+T)^{p^{h-1}}-1\|\le p^{-1}$ there, using the binomial theorem. On a unit residue class $a+p^hy$ the varying exponent in (2) is $L_a+p^{h-1} B_a(y)$, where $L_a=\log_\kappa\langle a\rangle\in\mathbf Z_p$ and
$$
 B_a(y)=\log(1+p^hy/a)/(p^{h-1}\log\kappa).
$$
The coefficients give $\|B_a\|_{|y|\le p^{1/2}}\le p^{1/2}$ at sufficiently large $p$. Indeed the linear coefficient is a unit and the higher denominators have $v_p(n)\le(n-1)/(p-1)$. The exponential of $\log((1+T)^{p^{h-1}})B_a(y)$ consequently converges with norm one on this disk. The constant factor $(1+T)^{L_a}$ is an integral binomial series. On the nonunit classes use the zero function. This proves that (2) lies in the product of Banach algebras on the $p^h$ clopen residue classes, with each rescaled coordinate expanded to radius $p^{1/2}$.

For any expansion radius $p^\delta>1$ in this argument, translation $S:z\mapsto z+1$ has norm at most one on this product (at the wrap it translates $y$ by 1). The difference $S^{p^h}-1$ has norm at most $p^{-\delta}$, by the Taylor series on the enlarged $y$-disk. Since the intermediate binomial coefficients of $(S-1)^{p^h}$ are divisible by $p$, its norm is at most $p^{-\delta}$ for $0<\delta\le1$. Thus the Mahler coefficients $b_n(T)=(S-1)^n\varphi_T(0)$ have
$$
                   \|b_n\|\le p^{-\delta\lfloor n/p^h\rfloor}.  \tag{3}
$$
If $V$ is analytic on the entire open ST disk, choose an ST radius strictly between $p^{-\delta/p^h}$ and 1. Its Taylor Gauss bound and (3) prove uniform convergence of the Mahler pairing on the chosen weight disk. The pairings for different weight disks agree by their series. This defines the true analytic distribution on these locally analytic unit tests, and yields a single analytic Mellin function on the full open weight disk.

For the stated sharper finite radius take $p>2D+1$ sufficiently large, $h=1$, $\delta=1/(4D)$ and the weight disk $|T|\le p^{-3/(4D)}$. Here $\log(1+T)$ has norm at most $p^{-3/(4D)}$, and the $y$-dependent exponent has norm at most $p^{1/(4D)}$. Their product has norm at most $p^{-1/(2D)}<p^{-1/(p-1)}$, so the same proof gives (3) on this disk. An ST radius strictly above $p^{-1/(4Dp)}$ is sufficient for uniform convergence. All roots of a distinguished polynomial of degree $D_\chi\le D$ have valuation at least $1/D$: at a smaller valuation its monic leading term is strictly dominant. Thus the closed weight disk under consideration contains every such root in its interior.

**Intertwining and division.** The compatible Mahler pairing commutes with each integral unit substitution $1+x\mapsto(1+x)^\gamma$ on these disks. One proof is to truncate the Amice series at degree $N$. The polynomial is the transform of the finite distribution $\sum_{n\le N}a_n(\delta_1-\delta_0)^{*n}$, for which the substitution is precisely the pushforward $z\mapsto\gamma z$. On the test (2) it multiplies the value by $\chi(\omega(\gamma))(1+T)^{\log_\kappa\langle\gamma\rangle}$. For the limit choose $r$ strictly between $p^{-\delta/p^h}$ and the available ST radius; (3) makes the pairing continuous in the Gauss $r$-norm. The unit substitutions are nonexpanding on that norm and the truncations converge there. Consequently (1) gives an identity of functions on the entire indicated weight disk,
$$
                 W_\chi(T)\,{\cal M}_{V,\chi}(T)
                       = E_{\chi,j}(T)P_\chi(T).                \tag{4}
$$
All roots of the distinguished polynomial of $W_\chi$ in that disk are canceled, with their multiplicities. In the entire-disk case these are all its roots, whatever the finite actual $D_\chi$. The integral distinguished division theorem gives zero remainder: the remainder has degree less than $D_\chi$ and is divisible by all the roots with their multiplicities over a splitting field. The $\mu=0$ of the scalar makes its remaining factor an integral unit. This proves the claimed integral divisibility without first assuming that the analytic Mellin transform of $V$ is bounded. At finite precision $p^v$, once the actual distinguished denominator is known modulo $p^v$, its quotient contains $T^{vD_\chi}$ in $p^v$, as in the degree supplement; the denominator itself is not recovered just from an arbitrary truncated forcing.

Conversely each integral quotient gives a bounded measure $Y^\times_\chi$ on the true unit annulus by the Mellin–Amice identification. Combine the characters by the integral order-$p-1$ projector. On annulus $h\ge0$ use exactly the bounded $c_h[\delta^h]_*$ of R65 on these same preimages, where $\delta=\pi/\bar\pi$ in that formula. For a continuous test $\varphi$ sum their integrals against $\varphi-\varphi(0)$; the terms tend to zero and this defines a bounded measure of total mass zero. All rotations commute with those annular transports. Applying the scalar and subtracting $(T_j-1)\nu$ therefore gives a bounded measure supported at zero of zero total mass, hence zero. On each positive horizontal coefficient the scalar has nonzero eigenvalue, and both germs have zero constant. Thus the result is exactly the original $V$. The argument also works on one tame projection; hence no unidentified distribution supported at the origin survives the argument. The converse from boundedness to centered open-disk analyticity follows from the integral Amice coefficients.

**The finitely many hidden wild characters give concrete torsion-shell tests.** Suppose $\chi(\epsilon_i)=1$ for all $i$, and let $\xi^{p^t}=1$. Write $c=1$ for the first ST layer if $\xi=1$; if $\xi$ has order $p^a>1$ put $c=a+1$. If the physical $V$ extends to a centered disk strictly past the primitive $p^c$-th roots then necessarily
$$
                      \operatorname{ord}_{T=\xi-1}P_\chi\ge3 .  \tag{5}
$$
Indeed, suppose the order is $r<3$. Use $B_\xi=\xi^{-1}\sigma_\kappa-1$. The integral quotient $P_\chi/(\xi^{-1}(1+T)-1)^r$ gives a bounded unit measure with nonzero value at $\xi-1$. Transport all its annuli and center the total mass as above to get $B_\xi^r Y=H_\chi$. Here a residual measure at zero has zero mass because the chosen $Y$ and $H_\chi$ both have zero mass, also when $\xi\ne1$. As $p^t\mid d_i$, (1) in this sector reads
$$
 B_\xi^{\,3-r} \widetilde U(B_\xi)V_\chi=U_{d_j}(B_\xi)Y .
$$
The equality follows by factoring the scalar to order four and canceling $B_\xi^{r+1}$ from both sides. Cancellation holds in the positive horizontal series because $\xi^{-1}\kappa^n-1\ne0$ for positive integers $n$. Both sides are centered. The integral operator series converge on every strict ST disk: $B_\xi$ has norm less than one there. For this last statement use $\sigma_\kappa x-x=(1+x)((1+x)^p-1)$, which after division by the disk radius gives a bound strictly less than one, and $|\xi-1|<1$.

For the nontrivial character $\eta=\chi\psi$ on $(\mathbf Z/p^c)^\times$ with $\psi(\kappa)=\xi$, it is primitive of conductor $p^c$ when $\xi\ne1$, and of conductor $p$ when $\xi=1,\chi\ne1$. Sum evaluations at $1+x=\zeta_{p^c}^u$ against $\eta^{-1}(u)$. This functional is killed by $B_\xi$. On $Y$ it is a nonzero primitive Gauss sum times the nonzero specialized unit Mellin value; nonunits make zero contribution. For $\chi=\xi=1$, take the average over the $p-1$ nonzero first roots: on $Y$ it is exactly $-p/(p-1)$ times the nonzero unit mass, since total mass is zero. In both cases the left side of the displayed equation has zero evaluation, while the right evaluates to $d_j$ times this nonzero value. This proves (5). When the marker is inert, every character nontrivial on some $\epsilon_i$ has unit symbol, and on the remaining sectors the symbol is $A^4 U_b(A)$ with $U_b$ a unit and $A=(1+T)^{p^t c_0}-1,\ c_0\in\mathbf Z_p^\times$. Consequently all the tests (5) together are sufficient for boundedness: $E_{\chi,j}$ has a simple zero at each of these roots, so the three supplied zeros complete the required four. This includes nongenerating tame subgroups and any common wild depth. At marker-split places other weights can be genuine additional constraints, covered by (4).

All statements compare one fixed ordinary completion with the full, genuinely marked product and its normalized compact Hodge section. They do not establish nonvanishing at a prescribed weight for infinitely many study primes.


## Registered original-source inputs

The product measure, its fixed ordinary Igusa normalization, and its complete nonunit annuli are the registered R65 construction and its arithmetic Schwarz-frame supplement. The actual target is [R98](R98-one-true-difference-of-the-original-fourth-order-inverse.md), commit `25ca599beab703fb6be0a9f9541f21dcda3c5836`. The all-character absence of a common p-factor and the conditional degree bound are proved in the [Weierstrass supplement](R98-supplement-weierstrass-degrees-and-the-exceptional-tame-characters.md), commit `f8cfd0a0303468f8cd3704cfae1f0befe3a7b56c`. The source measures in every formula remain those of the two original rank-two curves. This is a fixed-prime analytic and integral comparison; it neither proves that these divisibilities hold for almost all primes nor supplies a nonzero principal derivative for infinitely many primes.
