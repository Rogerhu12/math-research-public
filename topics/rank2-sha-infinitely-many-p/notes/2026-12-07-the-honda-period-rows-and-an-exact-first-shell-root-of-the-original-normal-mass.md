# The Honda period coefficients and one exact root on the first cyclic shell

Work at a sufficiently large good inert prime of either of the two elliptic curves over $\mathbf Q$ with CM by $\mathbf Z[(1+\sqrt{-7})/2]$ and twists $506,-506$ used in [the integral period bounds](2026-12-07-integral-divided-period-rows-on-the-two-native-classes-of-the-normal-mass.md). Write $F=K_p$, $\mathcal O=\mathcal O_F$, $\pi=-p$, $d=p+1$, $q=p^2$, and normalize $v(p)=1$. External unramified tensor coefficients may be extended linearly throughout. Use physical Coleman units over $F$ before this tensor extension.

## The crystal on the original deformation

Choose the height-two Honda deformation of formal $\mathbf Z_p$-modules of [Hopkins–Gross, §§21–25](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf#page=32) with their uniformizer $\pi=-p$, their residue cardinality $p$, and parameter $u$. At $u=0$ its formal $\mathcal O$-module is a Lubin–Tate group for $\pi$. The original formal CM elliptic group is another such group: absolute Frobenius squared on its special fiber is $[-p]$, and in a coordinate over $\mathcal O$ its reduction is $Y\mapsto Y^q$. Multiplication by $\pi$ on its tangent line is $\pi$. The derivative-one Lubin–Tate isomorphism identifies the two central formal groups after choosing invariant differentials. Fix the induced identification on the special fiber. The Lubin–Tate deformation theorem and Serre–Tate then identify the complete marked elliptic deformation disk with the Honda disk. Prime-to-$p$ level lifts uniquely, including every point of the old signed divisor after its fixed unramified extension. Pull the full original Coleman function back by this identification.

Use the Honda invariant differential $e=dg_0$, where $g_0$ is its logarithm. In particular $g_0(Y)=Y+(u/\pi)Y^p+O(Y^q)$, so the parameter defined by $p[Y^p]g_0$ in this frame is $-u$. If another tame eigenframe and normal parameter are used, the ratio of the two frames and the ratio of the parameters are integral units in $\mathcal O[[u^d]]$. This follows from their exact Teichmüller characters and their invertible constant or linear term, respectively. The scalar coefficients below use the stated Honda frame.

Let $A,B$ be the scalar coordinates of $e$ in the horizontal basis dual to the two normalized crystal vectors $c_0,c_1$ of Hopkins–Gross. Their (21.6), (21.13), (22.5), and Proposition 23.2 give $A=c_0(g_0)=\phi_0$, $B=c_1(g_0)=\phi_1$. In particular $c_1$ uses $\lim_{k\to\infty}\pi^{k+1}[Y^{p^{2k+1}}]g_0$ and $B'(0)=1$. Their determinant $AB'-A'B$ is an integral unit with constant one, by (21.16)–(21.18). We use this horizontal determinant as the polarization normalization. In an initially different symplectic normalization the projected $n$th raised value is scaled by the corresponding constant unit to its $n$th power.

The height-two formula (25.5)–(25.7) gives
$$
         A(u)=1+u^d/\pi+O(u^q),\qquad B(u)=u+O(u^q).              \tag{1}
$$
One can also see these terms by tiling an interval of even or odd length by singletons and adjacent pairs in the height-two logarithm recursion. A pair at places $i,i+1$ contributes no power of $u$, and a singleton at $i$ contributes $u^{p^i}$. In the even limit the singleton positions $i_1<\cdots<i_{2j}$ alternate in parity starting with even, and the coefficient per tiling after taking the limit is $\pi^{-j}$. In the odd limit there are $2j+1$ singleton positions with the same alternating rule and normalized coefficient $\pi^{-j}$. All finite lists satisfying this rule occur, with a unique tiling after pairs have been inserted in the gaps. The empty even list, the even list $(0,1)$, and the odd list $(0)$ give (1); the next possible odd singleton alone occurs at position $2$. This is also the explicit series description in §25 of the cited source.

For a scalar mass $m(u)$ of weight one, put $R_n(m)=[\tau^n]A(u(\tau))m(u(\tau))$, where $\tau=B/A$. This is its true covariant divided derivative $\mathrm{GM}^n m(0)/n!$ in these normalized horizontal coordinates, by (2) of the integral period note. For $0\le n<q$, (1) allows us to use $u=\tau(1+u^d/\pi)$ up to the required degree. Since $A(u)u^h=u^{h+1}/\tau$ in this truncated model, Lagrange inversion gives the exact formula
$$
 R_n(m)=\sum_{0\le i\le n/d}
 \pi^{-i}\left\{\binom ni-p\binom n{i-1}\right\}m_{n-id}.
                                                                    \tag{2}
$$
Here $\binom n{-1}=0$. Indeed the bracket equals $(h+1)\binom{n+1}i/(n+1)$ for $h=n-id$. Substitution by the true $u(\tau)$ differs from the truncated model beginning at degree $q$ and has no effect in this range. In particular the $u^p$ coefficient of $A'/A$ is exactly $d/\pi$. For $n=ad$ or $ad-1$ with $1\le a<p$, each bracket in (2) reduces respectively to $\binom ai$ or $\binom{a-1}i$ and is a unit. This determines the constants in both short native period rows. An estimate obtained by improving their displayed denominators needs information on the input mass.

## The first cyclic isogenies of the actual Coleman unit

Let $C$ range over the $d$ lines in the $p$-torsion of the central elliptic group. The isogeny $\lambda_C$ reduces, in the relative Frobenius framing of the target, to the single relative Frobenius of degree $p$. In the horizontal period coordinates each target has $\phi_0=0$. Indeed the period point of the central source is $[1:0]$, and the Frobenius matrix in (23.10) takes it to $[0:1]$. Proposition 23.11 applies to the actual deforming isogeny. Write $u_C$ for its target parameter. Its valuation is $1/d$ by the degree-$p$ Hodge-height calculation in [the cyclic-shell note](2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md), or by the first family of simple zeros in Hopkins–Gross (25.8) and the order-$p$ quasi-canonical lift.

For $t\in\mu_{p^2-1}$ the source isomorphism $[t]$ carries $C$ to $tC$ and induces an isomorphism between the two quotient **formal groups**. On their special fibers the latter has framing element $\bar t=t^p$, because relative Frobenius composed with $[t]$ is $[\bar t]$ composed with relative Frobenius. In Honda coordinates change of framing by the Teichmüller element $b$ gives the isomorphism $Y\mapsto bY$ from $u$ to $b^{1-p}u$. This follows directly from $g_{0,b^{1-p}u}(bY)=b\,g_{0,u}(Y)$ in the logarithm recursion; the alternating singleton exponents give the same identity in each degree. Uniqueness of the isomorphism lifting the prescribed framing gives this action also on the quotients. Set $\lambda_C^*e_C=c_C e_0$. Taking derivatives in the commuting square of isogenies now gives the exact equalities
$$
         u_{tC}=t^{p-1}u_C,\qquad t c_{tC}=\bar t c_C.              \tag{3}
$$
Thus $c_C/u_C$ has the same nonzero value on all lines. The $\mathcal O^\times$ action on the lines factors through the transitive quotient $\mu_{p^2-1}/\mu_{p-1}$. This calculation uses the formal isomorphism only to compare the deformation parameters and the invariant differentials.

For arbitrary physical $v$ write $m_v(u)e$ for the weight-one mass of its universal Coleman lift. The norm of this lift along $\lambda_C$ is the universal lift of $v^\varphi$ at the quotient, where $\varphi$ is the unramified $p$-power coefficient Frobenius. The proof in [the full local divided-derivative note](2026-12-07-a-divided-central-derivative-on-the-entire-local-unit-module-at-an-inert-prime.md) applies before specializing the cyclic subgroup. It uses uniqueness of norm-compatible lifts and relative Frobenius on the special fiber. For the geometric unit this norm transports the entire old divisor by $\lambda_C$. In particular (3) does not require $[t]$ to act globally on those old points. The norm identity and the excess multiplicity $p$ of the origin among the lines give
$$
 \sum_C c_Cm_{v^\varphi}(u_C)
     =p\,m_v(0)+(-p)m_v(0)=0.                                     \tag{4}
$$
The coefficient Frobenius on the physical ring has order two. Accordingly (4) is valid with any prescribed physical target unit, by replacing the input by its inverse Frobenius conjugate. The identity extends linearly to external coefficients.

Put $\alpha=u_C^d$. It is independent of $C$ by (3). Moreover $\alpha\in\mathbf Q_p$ and
$$
            \alpha=-\pi+O(\pi^{p^2-p+1}).                           \tag{5}
$$
For completeness, at $v(u)=1/d$ the terms of the even singleton-pair expansion of $\phi_0$ beyond $1+u^d/\pi$ have valuation at least $p^2-p$. For two singleton positions different from $(0,1)$ the smallest exponent is $1+p^3$; for $2j\ge4$ the exponent is at least $d(1+p^2+\cdots+p^{2j-2})$, and the denominator is $\pi^j$. These lower bounds tend to infinity. The coefficients of $\phi_0$ are rational over $\mathbf Q_p$ and occur only in degrees divisible by $d$. Substitute $u^d=\pi z$ in its series. It becomes an integral restricted series $1+z+\pi^{p^2-p}H(z)$, whose reduction has one simple zero. Hensel's lemma gives the claimed scalar and congruence.

For any of the target masses in (4), including the complete original one, form the integral series
$$
     b(X)=\sum_{a\ge1}m_{ad-1}X^{a-1}\ \in\mathcal O[[X]].
$$
Sum (3)–(4) over the $d$ different roots of unity. After division by the common nonzero factor $d(c_C/u_C)\alpha$, this says precisely $b(\alpha)=0$. In particular
$$
                     b(X)\ \in\ (X-\alpha)\mathcal O[[X]].          \tag{6}
$$
Indeed the coefficient of $X^j$ in the quotient is $\sum_{i>j} b_i\alpha^{i-j-1}$, an integral convergent sum, where $b_i=[X^i]b$. This proves, for example, the local congruences $m_p\equiv0\bmod p$ and $m_p/\pi\equiv m_{2d-1}\bmod p$ in the Honda frame. The second congruence uses (5). Combining it with (2), for $2\le a<p$ one obtains
$
       \pi^{a-2}R_{ad-1}(m)\equiv a\,m_p/\pi\pmod p .
$
Indeed the $i=a-1$ term has coefficient congruent to one times $m_p/\pi$, the $i=a-2$ term has coefficient congruent to $a-1$ times $m_{2d-1}$, and all the other terms are zero modulo $p$. For the first extra divided row to kill the native residual finite Kummer line one would still need a vanishing statement about this common residue on that line. A sphere of deeper cyclic isogenies includes a wild trace; (6) uses the first shell alone. Neither formula (2) nor (6) supplies the required infinite set of primes.
