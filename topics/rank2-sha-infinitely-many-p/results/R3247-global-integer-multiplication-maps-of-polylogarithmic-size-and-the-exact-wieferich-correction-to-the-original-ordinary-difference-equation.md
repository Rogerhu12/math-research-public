# R3247 — Global integer multiplication maps of polylogarithmic size and the exact Wieferich correction to the original ordinary difference equation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-global-integer-multiplication-maps-of-polylogarithmic-size-and-the-exact-wieferich-correction-to-the-original-ordinary-difference-equation.md)。以下保留全部证明正文。

# Global integer multiplication maps of polylogarithmic size and the exact Wieferich correction to the original ordinary difference equation

Use the strong split primes with completely split old data, the height-one ordinary formal group $\mathcal F=\widehat E_1$ over $\mathbf Z_p$, the connected division points $P_b$, and the two integral formal maps $f_A,f_C$ of the [original connected-tower test](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md). Write $\gamma=1+p$, $V(T)=U_A(T)/U_C(T)\in T\mathbf Z_p[[T]]$. Finiteness of the entire usual primary for $E_{225}$ is equivalent to $V'(0)\ne0$.

For any positive integer $a>1$ prime to $p$, put
$$
       u_a=\frac{\log_p\langle a\rangle}{\log_p\gamma},\qquad
       r_a=v_p(u_a)=v_p(a^{p-1}-1)-1,\qquad
       \omega_r(T)=(1+T)^{p^r}-1.
$$
On formal maps vanishing at zero use the difference with two actual multiplication-by-$a$ isogenies
$$
              \mathcal D_a H(t)=H([a]t)-_{\mathcal F}[a]H(t).
$$
This operator is defined with the same global algebraic endomorphism at every study prime. The exact local solvability condition is
$$
 \exists H\in t\mathbf Z_p[[t]],\ \mathcal D_a H=f_A
      \qquad\Longleftrightarrow\qquad
                 T\,\omega_{r_a}(T)\mid V(T)\quad\text{in }\mathbf Z_p[[T]].
                                                                         \tag{1}
$$
For $r_a=0$ this is exactly $V'(0)=0$. For $r_a=1$ it additionally requires vanishing on the genuine first primitive wild orbit. For $r_a\ge2$ it is always false at sufficiently large study primes by the [unconditional primitive nonvanishing at conductor $p^3$](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md).

Uniformly on a dyadic interval $X<p\le2X$, the sum of images of $\mathcal D_\ell$ for the single list of rational primes
$$
                 \ell\le(\log(2X))^{463/252+\epsilon}                  \tag{2}
$$
has precisely the same solvability test for $f_A$ as the normalized principal-unit generator difference. Here $\epsilon>0$ is fixed and $X$ sufficiently large. The same list works simultaneously at **every** connected division level for the projected logarithm lattices below. A direct elementary proof gives exponent $2+\epsilon$ instead. The maps $f_A,f_C$ and the division fields in this assertion still depend on the study prime. The common list concerns the difference operators themselves.

## The action on the tame line

Let $e$ be the projector to the tame character $\omega_p$ on the space of formal maps, with addition in $\mathcal F$ and the action given by precomposition with $[\epsilon]$ for $\epsilon\in\mu_{p-1}$. Thus a map in this part satisfies $H([\epsilon]t)=[\epsilon]H(t)$. The actual $f_A,f_C$ belong to this part: it holds on their logarithm series by the initial tame projection and commuting Frobenius pullbacks, hence on the maps. Projection to $e$ preserves integrality and commutes with each $\mathcal D_a$. It is enough to solve (1) in this part.

Define on the integral maps the operator
$$
              \mathscr T H=[\gamma^{-1}]H([\gamma]t)-_{\mathcal F}H(t).
$$
The formal group module admits the action of $\mathbf Z_p[[T]]$ by $T=\mathscr T$. On the graded piece of degree $j$ of the order-of-vanishing filtration of finite jets, $\mathscr T$ acts by $\gamma^{j-1}-1\in p\mathbf Z_p$. It is topologically nilpotent on every finite jet: one may pass to logarithms over $\mathbf Q_p$, which give a continuous isomorphism on the finite jet spaces with their $p$-adic topology, and filter by degree. Integral finite sums then converge inside the closed integral jets. Raising $1+\mathscr T$ to a $\mathbf Z_p$ exponent agrees with precomposition by the corresponding principal-unit endomorphism and inverse scaling on the target, by continuity from integer exponents. On the $e$-part the tame factor of $a$ cancels. Therefore
$$
                \mathcal D_a=[a]\big((1+\mathscr T)^{u_a}-1\big).
                                                                         \tag{3}
$$
The factor $[a]$ is invertible on these integral formal maps. Writing $u_a=p^{r_a}v$ with $v\in\mathbf Z_p^\times$, the binomial quotient $((1+Y)^v-1)/Y$ has unit constant term. Thus the image in (3) is exactly the image of $\omega_{r_a}(\mathscr T)$.

The two integral maps also satisfy the identity of formal series
$$
                     f_A=(V(T)/T)(\mathscr T)f_C.                      \tag{4}
$$
Indeed their logarithms solve the linear Frobenius summation with initial sources $h_A$ and $\mathscr T h_C$ respectively. The [integral lifting identity for these sources](../notes/2026-12-13-the-exact-transferred-kummer-symbol-on-every-base-element-and-a-single-unramified-division-by-difference-field.md) gives $h_A=V(\mathscr T)h_C$. On logarithms $\mathscr T$ is the linear difference $\gamma^{-1}[\gamma]^*-1$, commuting with $[\pi]^*$ and $\pi^{-1}$. Equivalently, compare each additive-coordinate monomial: the Frobenius series on zero-linear-term sources scales degree $j\ge2$ by $(1-\pi^{j-1})^{-1}$. This commutes with $V(\mathscr T)/\mathscr T$, and both input sources for the summation have zero linear term. Taking formal exponential proves (4). Equations (3)–(4) prove sufficiency in (1) without any passage to individual division points.

## The entire obstruction at a finite level

On $L_b=\mathbf Q_p(P_b)$ let $sP_b=[\gamma]P_b$ and $R_b=\mathbf Z_p[\langle s\rangle]$, $s^{p^{b-1}}=1$. Write $x_{D,b}=\log_{\mathcal F}f_D(P_b)$. The original reference calculation gives $\mathcal L_b=e\log_{\mathcal F}\mathcal F(\mathfrak m_{L_b})=R_bx_{C,b}$ freely, and $x_{A,b}=(V(T)/T)(s/\gamma-1)x_{C,b}$. The logarithmic image of $\mathcal D_a$ on the projected local points is $((s/\gamma)^{u_a}-1)\mathcal L_b$, since the omitted factor $a$ is a unit. Here on local points pullback denotes the actual Galois action for the multiplication of their source label, with the $e$-projection canceling the tame factor. In particular a solution of the formal-map equation gives membership in that image at every layer.

For $b\ge r_a+1$ the full marked quotient and its target are
$$
 \mathcal L_b\big/\big((s/\gamma)^{u_a}-1\big)\mathcal L_b
   \simeq (\mathbf Z_p/p^b)[Y]/(Y^{p^{r_a}}-1),\qquad
              x_{A,b}\longmapsto (V(T)/T)|_{T=Y-1}.                   \tag{5}
$$
To verify it put $Y=s/\gamma$. The relations are $(\gamma Y)^{p^{b-1}}=1$ and $Y^{p^{r_a}}=1$ by the binomial unit in (3). These are equivalent to $Y^{p^{r_a}}=1$ and $\gamma^{p^{b-1}}-1=0$, with the latter generating $(p^b)$. The power series can be evaluated because $Y-1$ is topologically nilpotent. As $b$ increases, (5) reads every coefficient of the same element in the finite free $\mathbf Z_p$-algebra $\mathbf Z_p[C_{p^{r_a}}]$ to arbitrary precision. Membership at all levels is therefore equivalent to divisibility of $V/T$ by $\omega_{r_a}$, proving necessity in (1).

The roots of $\omega_r$ are exactly the shifted wild roots of orders up to $p^r$, each with multiplicity one in characteristic zero. The integral implication from their vanishing follows by successive Weierstrass division by their monic distinguished cyclotomic factors; divisibility by $T$ at the center for $V/T$ is equivalent to $V'(0)=0$. At a noncentral root $T$ is nonzero, so only simple vanishing of $V$ is required. This proves the stated three cases, including the exclusion at Wieferich depth at least two.

## One small list across the study primes

For any finite list of $a$ prime to $p$, their image submodules on the projected formal maps are nested: $\omega_r$ divides $\omega_{r'}$ for $r\le r'$. The sum of the images is exactly the one with smallest $r_a$. The same is true on every projected logarithm lattice by (3), without the restriction on $b$ in (5). Thus it suffices that one member have nonzero Fermat quotient modulo $p$. For the unprojected formal-map existence test with target $f_A$, projecting any putative sum of solutions reduces it to this same tame line.

Here is an elementary list bound. Put $y=(\log p)^{2+\epsilon}$ and $k=\lfloor(2-\eta)\log p/\log y\rfloor$ with a sufficiently small fixed $\eta>0$. There are $L\gg y/\log y$ primes up to $y$. Their squarefree products of length $k$ are positive, distinct and less than $p^2$. Their number is at least $(L/k)^k$, whose logarithm is at least
$$
   \big((2-\eta)(1-1/(2+\epsilon))+o(1)\big)\log p>\log p.
$$
If all these primes satisfied $\ell^{p-1}=1\bmod p^2$, their products would belong to a subgroup of only $p-1$ residue classes. Distinct positive integers below $p^2$ give distinct residues, a contradiction. For (2) use [Bourgain, Ford, Konyagin and Shparlinski, *On the Divisibility of Fermat Quotients*](https://www.ford126.web.illinois.edu/wwwpapers/FermatQuot.pdf). The least positive integer with nonvanishing Fermat quotient is prime, since a product of two elements in the kernel stays there. Their almost-all-primes version also permits exponent $5/3+\epsilon$ outside a relative-density-zero exceptional set.

At a study prime the non-Wieferich member of the common list can vary. The resulting simultaneous equation with these globally defined endomorphisms retains exactly the original local derivative criterion; the infinitude of its failure remains to be shown.
