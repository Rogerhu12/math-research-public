# R2070 — The ordinary logarithmic derivative on the full marked Hasse polynomial family and its transverse double zero

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-ordinary-logarithmic-derivative-on-the-full-marked-hasse-polynomial-family-and-its-transverse-double-zero.md)。以下保留全部证明正文。

# The ordinary logarithmic derivative on the full marked Hasse polynomial family and its transverse double zero

Let $p>7$ be a sufficiently large split study prime, $L=p-1$, $\pi\mid p$ the connected CM prime, and $\bar\pi=p/\pi$ the unit in the chosen completion. Write $P_r(Y)$ for the **full** original harmonic polynomial from [the Jacobi rows](../notes/2026-12-11-a-fixed-harmonic-jacobi-series-two-fully-divisible-rows-and-simultaneous-prime-power-returns-of-the-original-tangent.md), $r\equiv5\bmod6$. The basic normalization is
$$
        P_r(Y_0)=c_0 c_1^r u_{r+1}(C),\qquad C=s_{225}.
$$
The old selector has its normalized double pole at the one physical mark, and $Y_0^2=-1728$. Let $A=E_{p-1}(\sigma)$, $s=\eta^4$, $T=A/s^{L/2}\in\mathcal O_p[Y]$. The ordinary value $T(Y_0)$ is a unit. We first use any of the marked selectors in the Jacobi construction. To identify the entire transverse double zero we specify a second, fixed selector with additional vanishing at the other sheets. It gives the very same marked values and constants $c_0,c_1$. The two exact trace cancellations specialized to the first selector are unnecessary here.

## Weight interpolation on the ordinary open set

Let $\mathscr A$ be the $p$-adic completion of $\mathcal O_p[Y,T^{-1}]$, over the chosen unramified completion containing the fixed data. For every nonnegative integer $d$ set
$$
 \mathfrak B(d,Y)=\lim_{j\to\infty}
      T^{-(d+p^j)}P_{(d+p^j)L-1}(Y).                                 \tag{1}
$$
This limit exists in $\mathscr A$ and extends to an analytic function of $d\in\mathbf Z_p$ with values in $\mathscr A$. Every order-$m$ forward difference has coefficients divisible by $p^m$.

Here are both the convergence and the depletions. On a common tame cusp cover the normalized row $T^{-D}P_{DL-1}$ equals
$$
       \frac{X}{Y+Y_0}
             \sum_{\gamma}t_\gamma\sum_a H_\gamma(a)\,q^{Na/270}
                                  a^{DL-1}A(q)^{-D}.                 \tag{2}
$$
We use exactly the conjugation-symmetric old finite Weil transforms established in the Jacobi construction. The powers of $s$ have canceled. At a $p$-unit of the lattice the weight unit $a^L/A(q)$ belongs to $1+p\mathcal O_p[[q]]$. Increasing $D$ by a multiple of $p^j$ leaves its power unchanged modulo $p^{j+1}$. For $v_p(a)>0$ the term is divisible by $p^{DL-1}$. The fixed cusp Laurent factors are integral. Divisibility of any algebraic normalized row difference in (2) can be checked in this expansion: modulo $p$ the nonconstant function $Y(q_6)$ induces an injection of the rational function field in $Y$ into the Laurent series field and the monic $T$ has nonzero expansion. Induction gives the same test modulo all $p$-powers, then passage to the completion. One can equally use the global polynomial differences of [the simultaneous Hasse ideals](../notes/2026-12-11-simultaneous-hasse-ideals-and-a-nonzero-discriminant-determinant-of-the-original-harmonic-rows.md). This proves the convergence in (1), independent of the increasing positive sequence used in place of $p^j$, provided it tends to zero $p$-adically. At $d\ge1$ the resulting value agrees with $T^{-d}P_{dL-1}$ modulo $p^{dL-1}$.

In the limit only the $\pi$-unit lattice terms survive in (2); their weight parameter is $(a^L/A(q))^d$, with the factor $a^{-1}$. An order-$m$ ordinary forward difference inserts $(a^L/A(q)-1)^m$. Equivalently apply the mixed polynomial bound at the increasingly large starting indices in (1) before passing to the limit. Hence $\Delta^m\mathfrak B(0)\in p^m\mathscr A$. Its Mahler expansion $\sum_{m\ge0}\binom dm\Delta^m\mathfrak B(0)$ is a restricted power series in $d$: the coefficients of the binomial polynomial are in $(m!)^{-1}\mathbf Z_p$ and $m-v_p(m!)\to\infty$. In particular the following normalized derivative is integral on the entire ordinary open set:
$$
              \mathfrak D_p(Y)=\partial_d\mathfrak B(0,Y)/\log(1+p).
$$
There is a finite formula for its reduction there,
$$
 \mathfrak D_p(Y)\equiv
        \frac{P_{2L-1}(Y)-T(Y)P_{L-1}(Y)}{p\,T(Y)^2}\pmod p.        \tag{3}
$$
Indeed the constant and first finite differences give the entire expansion modulo $p^2$; all terms of degree $m\ge2$ in its Mahler sum have coefficients in $p^2\mathscr A$. Thus $\mathfrak B'(0)\equiv\mathfrak B(2)-\mathfrak B(1)\bmod p^2$, the positive weight values can be replaced by the raw rows at that precision, and $\log(1+p)/p\equiv1\bmod p$. The numerator before division by $p$ in (3) is globally divisible by $p$ as a polynomial. Hence the reduced derivative on the $Y$-line has finite poles only at the supersingular roots of $T$, of order at most two there.

## The exact ordinary normalization at the original point

Use the actual integral measure $\nu_C$ on $\mathbf Z_p^\times$ from [the ordinary logarithm and its exact lattice](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Its mass is zero. With the original marked eigenvalue $\eta_C$ and the unit CM period $\Omega$, its moments are
$$
 m_n(C)=\left(1-\frac{\eta_C}{\bar\pi}(\pi/\bar\pi)^n\right)
                              \Omega^n u_n(C).
$$
The scalar in that note is $A_p=\int\log(x^L)/\log(1+p)\,d\nu_C(x)$. For $n=dL$ tending to infinity in the ordinary sense the Euler subtraction tends to zero. For the limit at $Y_0$ put $U=c_1^L/(T(Y_0)\Omega^L)$, a local unit. To take the limit in (1) at a fixed integer $d$, the increasing shifts tending $p$-adically to zero can also be chosen divisible by the finite order of the residue of $U$. It follows from the exact marked formula that on nonnegative integers
$$
             \mathfrak B(d,Y_0)=
                  (c_0/c_1)\,U^d\int_{\mathbf Z_p^\times} (x^L)^d\,d\nu_C(x).
$$
For differentiation at zero take $d$ itself divisible by that residue order and use the principal-unit branch of $U^d$; these integers are dense in $\mathbf Z_p$. The mass-zero term kills the derivative of this possibly $p$-dependent frame. Thus exactly
$$
       \mathfrak B(0,Y_0)=0,\qquad
       \boxed{\ \mathfrak D_p(Y_0)=(c_0/c_1) A_p.\ }                 \tag{4}
$$
In particular the only factor remaining on the right is fixed, algebraic and a unit away from the original finite exclusions. The Euler deletion was used at positive weights prior to taking the limit. An infinite usual primary group forces the right side to vanish by the original ordinary comparison.

For example one can form a second family with the true normalized reference $V=s_{5625}/s_{5625}(0)$ and the same odd test $D$, measuring the two old coefficients against the same fixed normalization $h_0$ as for $C$. The same formula (2) holds with its true old weights. In
$$
   \partial_d\mathfrak B_C(0,Y)\,\mathfrak B_V(M,Y)
            -\mathfrak B_C(0,Y)\,\partial_d\mathfrak B_V(M,Y)
$$
the logarithmic factor for each pair of $\pi$-units $a,b$ in the cusp convolution is exactly $\log((a/b)^L)$: the two $\log A(q)$ terms cancel. At the mark, (4) removes the second term. This statement uses the actual reference Euler term in its moments; there is no division by its mass.

## A selector that detects the transverse order

For the remainder fix the selector $t$ with polar part $v^{-2}+O(v^{-1})$ at $P_0$ and vanishing to order at least seven at all the other points above $P_\eta$. A rational function with these prescribed finite jets and remaining poles only at a fixed cusp exists by Riemann–Roch. Apply the earlier order-three projector; it fixes the desired leading term and preserves the vanishing conditions because it permutes the other points of the fiber. Its cusp poles still have fixed order. All normalized Gauss, mixed-ideal and marked-curvature formulas continue to apply. Its polynomial rows away from the mark may differ from those of a less restrictive selector.

Use the fixed fine local parameter $v$ and Cayley period coordinate $\xi=\alpha K/A_{\rm per}=\xi_1v+O(v^4)$ from the [exact harmonic expansion](../notes/2026-12-11-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md). We have $X\sim \text{unit}\cdot v$, $x:=Y-Y_0=\rho v^3+O(v^4)$, with $\rho,\xi_1$ fixed units outside finitely many places. Put $h=(\kappa/\kappa')/a_0$ as in that expansion and
$$
              E(v)=\frac{X}{Y+Y_0}\frac{t(v)\,\xi(v)}{b_0 h}.
$$
This is a fixed regular unit at $v=0$. Indeed the orders in its three nonconstant factors are $1,-2,1$. In the jets through order six of $T^{-d}P_{dL-1}$, all other sheets vanish: the factor $X/(Y+Y_0)$ adds one to their prescribed order seven. At the original sheet the exact harmonic identity gives, writing $n=dL$,
$$
  E(v)\left(\frac{h^L}{A(v) A_{\rm per}(v)^L}\right)^d
   \left[u_n(C)\overline{u_1(D)}
           +u_{n+6}(C)\overline{u_7(D)}\,\frac{\xi(v)^6}{7!}\right]
                                                        \pmod {v^7}. \tag{5}
$$
Here $A(v)$ is the ordinary Hasse lift in the same algebraic local frame. The next allowed harmonic term has exponent $13$ before removing the common $\xi$, a consequence of the two actual $\mu_6$ orientations. Formula (5) applies to each positive integral weight and keeps the two distinct moments.

Pass in (5) to the interpolation (1). For clarity write
$$
            I_i(d)=\int_{\mathbf Z_p^\times} z^i(z^L)^d\,d\nu_C(z)
                    \qquad(i=0,6).
$$
In the finite jet ring over the completed unramified field, choose the dense integer indices as in (4), also killing the residual order of the constant part of the weight unit in (5) after multiplication by $\Omega^{-L}$. Its nonconstant part is a formal unit with constant one after this separation, and powers of it converge coefficientwise in the fixed jet ring by the finite binomial theorem. On this dense set (5) continues as
$$
  E(v)\,\mathcal U(v)^d
   \left[\overline{u_1(D)}\, I_0(d)+
       \overline{u_7(D)}\,\frac{\xi(v)^6}{7!}\Omega^{-6} I_6(d)\right]
                                                        \pmod {v^7},
$$
where $\mathcal U(v)^d$ means the principal branch of the unit
$h^L/(\Omega^L A(v)A_{\rm per}(v)^L)$. In the increasing positive approximants the Euler factors at both $n$ and $n+6$ tend to one; at the interpolated $d=0$ the value $I_6(0)$ is the **unit-restricted** sixth moment and retains its Euler factor. The equality of these finite jets extends analytically in $d$; neither a global chosen branch of the period nor integrality of its logarithm throughout the fine curve is needed.

It follows that
$$
 \begin{split}
        \mathfrak B(0,Y_0+x)&=\beta_p x^2+O(x^3),\\
 \beta_p&=\frac{E(0)\xi_1^6}{7!\rho^2}\,
           \overline{u_7(D)}\,u_6(C)
             \left(1-\frac{\eta_C}{\bar\pi}(\pi/\bar\pi)^6\right)
                          \in\mathcal O_p^\times .                   \tag{6}
 \end{split}
$$
We used $u_6(C)=35\cdot6!$, $u_7(D)=38\cdot6!$, and the sixth Euler factor is $1\bmod p$. The descent to the $x$-coordinate and its integral coefficients follow from (1) and the fact that $T(Y_0)$ is a unit. Since $I_0(0)=0$, if in addition $A_p=0$, both the constant angular term and its entire weight derivative vanish through order five in $v$. Thus
$$
                       A_p=0\quad\Longrightarrow\quad
                    x^2\mid \mathfrak D_p(Y_0+x)
                         \quad\hbox{in }\mathcal O_p[[x]].            \tag{7}
$$
Consequently $\partial_d\log\mathfrak B(0,Y)$ is regular at $Y_0$ under this hypothesis. If $A_p\ne0$, it has an exact double pole there by (4) and (6). This dichotomy concerns the original scalar, including positive valuations of nonzero $A_p$.

In particular Weierstrass preparation in the $x$ variable over $\mathcal O_p[[d]]$ gives a distinguished quadratic $x^2+a(d)x+b(d)$ near this point, with $a(0)=b(0)=0$ and an accompanying unit whose value at the origin is $\beta_p$. Its discriminant $\mathcal W(d)=a(d)^2-4b(d)$ satisfies the exact first-derivative identity
$$
        \mathcal W'(0)
            =-\frac{4c_0}{c_1\beta_p}\,\log(1+p)\,A_p .             \tag{8}
$$
When $A_p=0$, both $a'(0)$ and $b'(0)$ vanish by (7) and formal division by the unit. This uses the transverse quadratic of this one marked polynomial family, not a discriminant of an unrelated modular form.

## What the transverse condition gives to an actual global determinant

For every positive integral $d$ put $R=dL-1$ and $h=1+v_p(d)$. All terms of order at least two in the analytic expansion of $\mathfrak B(d,Y)$ in $d$ have coefficients divisible by $p^2$ in $\mathscr A$, by the Mahler estimate above. Under $A_p=0$, (6)–(7) and the integral approximation to the raw row therefore imply
$$
           P_R(Y_0+x)\equiv x^2 U_d(x)\pmod {p^{2h}},
                            \qquad U_d(0)\in\mathcal O_p^\times .    \tag{9}
$$
Indeed the discarded analytic tail contains $p^2d^2$, while $dL-1\ge2h$ for sufficiently large $p$. Multiplication by $T^d$ preserves the unit. Even without the bad hypothesis the local reduction has a root of exact order two by (6). If $A_p$ is a unit, the constant term of this local distinguished quadratic has valuation exactly $h$ by (4) and the same tail bound, and the linear coefficient has valuation at least $h$ since the whole reduction modulo $p^h$ remains a unit times $x^2$. Hence its local discriminant has valuation exactly $h$ in this case. Under (9) that discriminant has valuation at least $2h$ or may vanish exactly.

For the infinite weights $R=\ell+4$ of the [nonzero determinant estimate](../notes/2026-12-11-simultaneous-hasse-ideals-and-a-nonzero-discriminant-determinant-of-the-original-harmonic-rows.md), the same proof applies to the present fixed selector. Let $\mathcal I_R$ denote the first nonzero translation-resultant coefficient there. Enlarge the original polynomial by the marked linear factor, $Q_R(Y)=(Y-Y_0)P_R(Y)$. The nonzero coefficient for this enlarged polynomial is explicitly
$$
               \mathcal I_R^+=(-1)^{\deg P_R}P_R(Y_0)^2\mathcal I_R.
                                                                        \tag{10}
$$
Indeed its translation resultant is the old one times $(-1)^{\deg P_R}zP_R(Y_0+z)P_R(Y_0-z)$. The marked value is nonzero in characteristic zero by the fixed-ordinary-place nonvanishing of the original positive sixfold Hermite coefficients used in the Jacobi-row note. Thus this identity remains valid if some other roots are repeated. Each bad ordinary $p$ with $p-1\mid R+1$ contributes at least $4h$ through the additional factor in (10), independently of the ordinary supersingular intersections of the old determinant. These primes satisfy $p\le R+2$. Even the sum of these stated extra lower terms is $O(R)$, using $\sum_{p\le R+2}\log p=O(R)$ and $\sum_{p\mid R+1}v_p(R+1)\log p\le\log(R+1)$. The fixed marked factor increases the archimedean log bound by at most $O(R\log R)$ and has only the already paid exponential row denominator. Hence this transverse gain does not close the $R^2\log R$ gap of that determinant estimate.
