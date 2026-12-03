# A fixed tame-residue array for every digit of the original ordinary quadratic trace

Let $E=E_1:y^2=x^3-x$, $\omega=dx/(2y)$, $\partial=d/\omega$, $a=137$, $b=219$, and $f_d=\partial\log R_d$ for the two actual minimal Robert functions. Use the original common generators, the ordinary embedding over $\bar\pi$ for $p=\pi\bar\pi$ split in $\mathbf Q(i)$, and the coefficient Frobenius of [the actual full trace, R46](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md). Assume $\chi_a(p)\ne\chi_b(p)$ and omit the fixed exceptions there. The original $C_h$ in (5)–(7) of that work is in the unramified quadratic integers modulo $p^h$. Its two constituents have their original distinct Frobenius signs.

Here is a fixed array of characteristic-zero algebraic numbers constructed from just the original tame marks. It gives every digit of $C_h$ without taking algebraic values on any varying division field or choosing any Igusa period. Put $\zeta(s)=1/s+O(s^3)$ for the Weierstrass zeta Laurent series in the fixed additive coordinate $ds=\omega$. Let $U$ be the rational coordinate on the vectorial extension in [R49, (1)–(4)](../../Astra-2Sha-a091f83b-20261203/results/R49-the-original-ordinary-weights-from-universal-extension-torsion.md), evaluated on the unique torsion lift. For a nonzero mark $T$ put
$$
 B_T(s)=U(T)-\sum_{j\ge1}\partial^{j-1}x(T)s^j/j!,\qquad B_O(s)=\zeta(s).
$$
Thus $B_T$ uses the complex zeta function translated by $T$ with its constant corrected to $U(T)$; after specifying this constant all Taylor data are algebraic. Form the formal constant-coefficient operator
$$
 J(u,D)=\operatorname{Res}_{s=0}e^{-u\zeta(s)}e^{sD}\,\frac{ds}{u}
                   \in\mathbf Q[D][[u]],\qquad J(0,D)=-1.
 \tag{1}
$$
Here $D$ is an indeterminate in (1). Every coefficient is a finite polynomial in $D$: the coefficient of $u^j$ uses at most the pole of $\zeta^{j+1}$ and therefore derivatives of degree at most $j$. The coefficient of $u^{-1}$ is zero. This justifies inversion in the indicated ring. For $k,l\ge0$ define
$$
 S_{k,l,d}=-k!\,[u^k]\!
   \sum_{T\in\{O\}\cup\operatorname{poles}(f_d)}
     \operatorname{Res}_{s=0}
     e^{-uB_T(s)}\big(J(u,\partial)^{-1}\partial^l f_d\big)(T+s)
                      \frac{ds}{u}.                              \tag{2}
$$
Here $T+s$ is the fixed invariant local coordinate and all expansions are coefficientwise in $u$; the total coefficient of $u^{-1}$ is zero by the residue theorem for $\partial^l f_d\,\omega$. The numbers in (2) lie in a fixed number field, for instance $\mathbf Q(i,\sqrt a,\sqrt b,E[4ab])$, independently of $p,h,k,l$. R49 (2) proves algebraicity of each indicated $U(T)$. The pole sets have the exact tame markings of the original functions. In fact conjugating the entire marked residue sum over $K=\mathbf Q(i)$ acts on it by the coefficient character of $f_d$, since $U$ on torsion is equivariant and both the differential and (1) are fixed. Thus $S_{k,l,d}\in\sqrt d\,K$. Every coefficient requires finitely many rational operations.

For $h\ge1$ put
$$
 r=p^{h-1},\quad M=(p-1)r,\quad q=(1+p)^M-1,\quad t=\pi^{-r},
 \qquad \operatorname{ord}_p q=h.
$$
The following expression is interpreted in the given local embedding. Put $\epsilon_d=\chi_d(p)$ and
$$
 \begin{split}
 B_{d,h}={}&(1-\epsilon_d/\pi)
        \big(t^3 S_{3M,0,d}-2t^2 S_{2M,0,d}+t S_{M,0,d}\big)\\
   &+t^4 S_{2M,2M,d}-t^3 S_{2M,M,d}
                      -t^3 S_{M,2M,d}+t^2 S_{M,M,d}.
 \end{split}                                                       \tag{3}
$$
Then $B_{d,h}\in q^2\mathcal O_{\bar\pi}^{\rm ur}$, and the original full trace satisfies
$$
 \boxed{\qquad C_h\equiv \frac{p-1}{q^2}
                 \sum_{d=a,b}\frac1d B_{d,h}\pmod {p^h}.\qquad}       \tag{4}
$$
In particular simultaneous infinitude of the two usual primary groups forces $B_{d,h}\equiv0\bmod p^{3h}$ separately for every $h$ on this ordinary progression. Conversely, any finite $h$ at which the right side of (4) is nonzero detects the original disjunction by R46. This calculation does not prove that the displayed valuations fail for infinitely many $p$.

## The two weights and the period cancellation

R46 uses compatible $Q_m\in E[\pi^m]$, an Igusa isomorphism $\iota$ and $\Omega=\iota^*\omega/d\log(1+T)$. Over the formal line the measure corresponding to $W=vQ_m$ has transform $f_d(W+[\pi^{-m}]\iota(T))$. In particular its $j$th moment on all of $\mathbf Z_p$ is $(\pi^{-m}\Omega)^j\partial^j f_d(W)$, by applying $((1+T)d/dT)^j$. We first compare with this actual measure, and then eliminate the auxiliary frame. All such measures are bounded and integral.

Let $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$ on units. On all of $\mathbf Z_p$ the integer-valued function
$$
            (x^{2M}-x^M)/q
            \equiv 1_{\mathbf Z_p^\times}(x)\ell(x)\pmod{p^h}.        \tag{5}
$$
For a unit, $x^M=((1+p)^M)^{\ell(x)}=(1+q)^{\ell(x)}$. The first binomial coefficient and the extra factor $x^M\equiv1\bmod p^h$ prove (5). For a nonunit, $M\ge 2h$ and the numerator is divisible by $p^M$. The same binomial proof works for unramified argument ratios congruent to a rational unit modulo $p^m$, after raising to $M$, with error $p^{m+h-1}$.

The integral derivation on the chosen ordinary curve has Hasse invariant $\mathrm{Ha}=a_p(E)\bmod p=\pi\bmod\bar\pi$. Concretely the coefficient of $t_0^p$ in the reduced formal $[p](t_0)$ at $t_0=-x/y$ is $\pi$: $[\bar\pi]$ reduces to $p$-power Frobenius on this curve over $\mathbf F_p$, and $[\pi]$ has tangent $\pi$. The linear term of $\iota$ in $t_0$ is $\Omega$. Compatibility with $[p]_{\widehat{\mathbf G}_m}(T)=T^p$ on the special fiber gives $\Omega^{p-1}\equiv\pi^{-1}\bmod p$. Since $\pi$ is a rational $p$-adic unit under the selected embedding, $\pi^{p-1}\equiv1\bmod p$. Raising to $r$ proves
$$
                (\pi^{-m}\Omega)^M\equiv t\pmod {p^h}.                \tag{6}
$$
Put $A=\pi^{-1}\partial^{p-1}$ and $D_{h,d}=(A^{2r}-A^r)f_d/q$. For the true measure $\mu_{W,m}$, (5) and (6) show that $D_{h,d}(W)$ is integral and that for a constant $c_m$ independent of $W$,
$$
 D_{h,d}(W)\equiv \int_{\mathbf Z_p^\times}\ell(x)d\mu_{W,m}
                  +c_m\int_{\mathbf Z_p^\times}1\,d\mu_{W,m}
                  \pmod {p^h}.                                      \tag{7}
$$
Indeed if $t/(\pi^{-m}\Omega)^M=1+q c_m$, the change in the polynomial multiplier in (5) is $c_m(2x^{2M}-x^M)+q c_m^2x^{2M}$. Its reduction is exactly $c_m 1_{\mathbf Z_p^\times}$. All constants here are integral in the completed unramified ring. This verifies the necessary precision after division by $q$.

For a nonzero $\pi^m$-division point set
$$
 V_m(W)=p^m U(W),\qquad X_m(W)=t\,V_m(W)^M,\qquad L_m(W)=(X_m(W)-1)/q.
$$
For primitive $W$, R49 (1),(4) and the Hasse calculation give $V_m(W)^{p-1}\equiv\pi\bmod p$. For the actual Weil-dual generator (4) gives $V_m\equiv-\Omega^{-1}$, and every other generator differs by a rational nonzero residue multiplier by (1). Hence $X_m(W)\equiv1\bmod p^h$. If $m\ge h+1$, the ratio $U(vW)/U(W)\equiv v\bmod p^m$ gives
$$
            L_m(vQ_m)-L_m(Q_m)\equiv\ell(v)\pmod {p^h}.              \tag{8}
$$
No chosen $U(Q_m)$ occurs in the polynomial $L_m$ itself.

R46's congruences modulo $p^h$ hold at every deeper $m\ge h+1$, with their factors $(\epsilon_d/\pi)^m$. In fact reducing the primitive $v$ one step sends $[\pi]W'$ to $W$, and summing over that residue fiber gives the identity of Amice transforms
$$
 \sum_{[\pi]W'=W} f_d(W'+[\pi^{-m-1}]\iota(T))
       =\epsilon_d\pi f_d(W+[\pi^{-m}]\iota(T)).
$$
All outer weights are constant modulo $p^h$ on these fibers. The same argument applies to the pure $f_d$ sum. Use [R49, the proof following (6)](../../Astra-2Sha-a091f83b-20261203/results/R49-the-original-ordinary-weights-from-universal-extension-torsion.md) for the true lower moments. At the required precision $1,\ell(v)$ give zero in the pure sum, and the weight pairs $(1,1),(\ell,1),(1,\ell)$ give zero in the mixed sum. Thus $2J(\ell(v))$ may be replaced by $L_m(W)^2$, and the mixed pair by $L_m(W)D_{h,d}(W)$, by (7)–(8). This uses the original $I^2$ divisibility and retains each separate quadratic coefficient and its common normalization.

Multiply both resulting summands by $X_m(W)$ on the primitive line; this preserves their reductions since those summands are integral there. On a nonprimitive nonzero $W$ of order $p^s$, $s<m$, R49 gives $v_p(V_m(W))=m-s\ge1$. Hence $v_p(X_m(W))\ge M\ge3h$ for the study primes $p\ge5$. Also $f_d,\partial^jf_d$ are integral at all nonzero étale division points, as their reductions avoid the fixed poles. These estimates allow adding all nonprimitive nonzero $W$ after dividing the polynomial below by $q^2$. Including the factors and the original $d^{-1}$ from R46, the $d$ contribution to $C_h$ is therefore
$$
 \frac{p-1}{d\,q^2}\,(\epsilon_d/\pi)^m
 \sum_{0\ne W\in E[\pi^m]}\left\{
 (1-\epsilon_d/\pi)X_m(W)(X_m(W)-1)^2 f_d(W)
 +X_m(W)(X_m(W)-1)((A^{2r}-A^r)f_d)(W)\right\}\pmod{p^h}.           \tag{9}
$$
Each sum before division is an algebraic number in the field of the marked row: the kernel is summed in full and $U$ at its torsion lifts is algebraic equivariant. Formula (2) will also remove the level-dependent division functions in computing this field trace.

## Tame-residue limit

Fix $k,l$ while taking the limit in this step. Choose a sequence of exponents $m\to\infty$ on which $\pi^m\to 1$ in the selected $p$-adic embedding, $\epsilon_d^m=1$ and $[\pi^m]T=T$ on the whole fixed tame support. For example take increasing multiples of the orders on the tame points and modulo increasing $p$ powers. All bounds below are needed only for finitely many Taylor orders at a time. For $G=\partial^l f_d$ we prove
$$
       \lim_m\sum_{0\ne W\in E[\pi^m]} V_m(W)^k G(W)=S_{k,l,d}.
                                                                    \tag{10}
$$
Let $\psi_{\pi^m}$ be the Gaussian division function with divisor $\sum_{W\in E[\pi^m]}[W]-p^m[O]$. It exists since the kernel has odd order and zero Abel sum. Its invariant logarithmic derivative is the algebraic rational function
$$
             H_m(z)=\pi^m U([\pi^m]z)-p^m U(z).
$$
For instance use $U(z)=\zeta(z)-c\bar z$ in complex uniformization. The nonholomorphic terms cancel, the function is periodic and has exactly the residues of $\partial\log\psi_{\pi^m}$, and oddness of both fixes the additive constant. The formulas for the Laurent expansions transfer algebraically to the fixed local frames. At a nonzero point $W$ in its kernel set $s$ to be the invariant formal parameter centered at $W$. Then
$$
 H_m(W+s)= -V_m(W)+\pi^m\zeta(\pi^m s)
           +p^m \sum_{j\ge1}\partial^{j-1}x(W)s^j/j!.              \tag{11}
$$
At a fixed tame $T$ and at $O$ instead its series is $\pi^m B_T(\pi^m s)-p^m B_T(s)$ on the chosen subsequence and tends coefficientwise to $B_T(s)$. At a moving $W$, $V_m(W)$ is integral by R49, and $x$, $G$, and their finitely many derivatives stay uniformly integral: the reductions of nonzero étale $W$ avoid both $O$ and the tame divisors. The finitely many factorial denominators have bounded valuation independent of $m$. It follows that after extracting finitely many coefficients the nonconstant part in (11) approaches $\zeta(s)$ uniformly in $W$.

Apply the global residue theorem, coefficientwise in $u$, to
$$
                  e^{-uH_m}J(u,\partial)^{-1}G\,\omega/u .
$$
These coefficients are rational differentials with no poles outside the kernel and the original support. At each nonzero moving $W$, the residue of this differential agrees, up to an error tending uniformly to zero coefficientwise, with
$$
 e^{uV_m(W)}
     \operatorname{Res}_{s=0}
       e^{-u\zeta(s)}e^{sD}J(u,D)^{-1}\,\frac{ds}{u}\,G(W)
                  =e^{uV_m(W)}G(W).
$$
Only finitely many terms enter each coefficient: a factor from $u^n$ has polar order at most $n$ at such a simple pole. Summing the errors over the varying finite kernel preserves their uniform $p$-adic bound. At the fixed marks and $O$ the residues tend to those of (2), by the fixed expansions. This proves (10), including its factorial and sign. Taking the limit of the seven fixed-for-$h$ terms of (9) now yields (3)–(4). The $d$ contribution is in its original Frobenius sign line by the separate R46 comparison; integrality after division and the separate forced congruences follow there. The fixed array changes neither of the two input characters.

The array uses the actual Weierstrass and tame-mark expansions. The indices in (3) still grow with $p,h$. The finite residue identity and removal of the entire varying division kernel do not give a uniform upper bound for the valuations in (3).
