# The central critical coefficient from half as many values of one CM period polynomial

Let $K=\mathbf Q(\delta)$ with $\delta=i\sqrt3$, $M=90$, and let $\psi$ be the primitive arithmetic character of $E:y^2=x^3+225$ over $K$. The fixed complex Néron lattice is $\Omega\mathcal O_K$, and $u_0\in\mu_6$ makes $u_0\Omega$ purely imaginary. Write $D=3M^2=24300$ and $\tau=2\pi_{\mathbf R}/\sqrt3$. For $a,b\ge0$ divisible by six with $a+b=2n$, $6\mid n$, put
$$
 J_{a,b}=\frac{a!\,M^{a-b+1}\tau^b}{\delta(u_0\Omega)^{2n+1}}
          L^{(90)}(\bar\psi^{2n+1},a+1),\qquad I_n=J_{n,n}. \tag{1}
$$
The integral [two-index table](2026-12-09-linear-size-full-rank-minors-of-the-integral-two-index-table-of-critical-values-of-the-coefficient-225-curve.md) establishes (1) for $a\ge b$. We will use the same critical form on the two sides of its functional equation. In particular the negative subscripts on a *position relative to center* below always mean actual positive critical arguments.

Let $p=\pi\rho$ be a good split prime on the full ray used in [the original two-direction Katz measure](2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), with $\pi,\rho=\bar\pi$ both one modulo $M^2$ and $\pi$ the connected place. For $a,b\ge0$ set
$$
 E(a,b)=(1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1}).
$$
For integers $k\ge1$, $n\ge kh>0$ such that $p-1$ divides $n,h$, let $e=1+v_p(h)$ and $E_j=E(n+jh,n-jh)$. Then
$$
 \binom{2k}{k}E_0 I_n\equiv
    2\sum_{j=1}^k(-1)^{j-1}\binom{2k}{k+j}M^{-jh}
       E_jJ_{n+jh,n-jh}\pmod {p^{2ke}}.                         \tag{2}
$$
The congruence is at the marked place of $K$, with $v_p(p)=1$. It includes $b=0$. The binomial multiplier is a unit if $p>2k$; otherwise its valuation is retained. Each of the $k$ values on the right belongs to the same original CM form of weight $2n+2$ at level $24300$ and is strictly to the right of its center.

### The conductor, Fricke sign, and the actual period polynomial

Let $f_n(z)=\sum_{\mathfrak a}\bar\psi(\mathfrak a)^{2n+1}\exp(2\pi_{\mathbf R}iN\mathfrak a\,z)$ where the sum is over ideals prime to $90$. Its coefficient at one is one. Conjugating ideals gives real Hecke coefficients. The CM theta construction gives the primitive eigenform of weight $2n+2$; its central character is trivial since on rational positive ideals the finite character is the quadratic character of $K$ to an odd power. The finite character on units at every bad prime is unchanged when it is raised to $2n+1\equiv1\bmod 12$. Thus its primitive conductor over $K$ is still $(M)$, and induction gives the displayed level $D$. In particular the superscript in (1) already describes the full primitive $L$-function.

The global root number is the root number of $f_0$, namely $+1$. For the local check unitarize the characters. The ratio of the character at exponent $2n+1$ to the one at exponent one is unramified at finite places. In the quotient of local epsilon factors the Gauss sums on units cancel; the remaining finite product is the value of the unramified ratio on the product of the conductor and different, or its inverse for the reciprocal local convention. This ideal has generator $M\delta$. On a principal ideal the unramified ratio is the phase of its generator to power $2n$ or $-2n$, which is well-defined since $6\mid 2n$. The phase of $M\delta$ is $i$, so the finite ratio is one. The archimedean ratio is $i^{2n}=1$ as well. This uses the original conductor, including the full exponents at $2,3,5$; the sign of $f_0$ also follows from its known central order two. For the local epsilon formulas see [Watkins, §5.3](https://www.numdam.org/item/PMB_2011____119_0/).

For the normalized completion $(\sqrt D/(2\pi_{\mathbf R}))^s\Gamma(s)L(f_n,s)$, the two critical points $a+1,b+1$ are exchanged without a sign. Inserting their gamma factors in (1) gives
$$
 J_{b,a}=M^{b-a}J_{a,b}.                                           \tag{3}
$$
In particular the entire set of coefficients in (1) belongs to $\mathbf Z[1/30]$. The full power of $M$ in (3) matters when the Hodge indices are varied.

The ordinary period polynomial based at the cusps $0$ and $i\infty$ gives a direct independent meaning to this row. Define
$$
 R_n(X)=\int_{0}^{i\infty}f_n(z)(z-X)^{2n}\,dz,\qquad
 C_n=\frac{(2\pi_{\mathbf R}M)^{2n+1}i^{-2n-1}}{\delta(u_0\Omega)^{2n+1}}.
$$
Then for the $b$ in (1),
$$
 J_{2n-b,b}= C_n\left(\frac{\delta}{3M^2}\right)^b
                \frac{[X^b]R_n(X)}{\binom{2n}{b}}.                 \tag{4}
$$
Indeed the coefficient of $X^b$ is $(-1)^b\binom{2n}{b}i^{a+1}a!L(f_n,a+1)/(2\pi_{\mathbf R})^{a+1}$ by the Mellin integral. One may start the Mellin identity in the absolutely convergent half-plane and continue it using exponential decay at both cusps. Since $b$ is even and $a=2n-b$, (4) follows. Formula (4) divides out the archimedean binomial coefficient exactly; no claim that it is a $p$-unit is needed.

### The two sides in the same measure

Let $\mathcal M(a,b)=\int x^a y^b\,d\mathcal B$ for the genuine two-principal-unit measure in the preceding reference, with the same orientation and actual $648$ old marks. The separated unit scalings $c_1,c_2$ are each $\Omega_p$ times a unit in $\mathbf Z_p^\times$. For both exponents divisible by $p-1$ the physical interpolation is
$$
 \mathcal M(a,b)=c_0 c_1^a c_2^b E(a,b)J_{a,b}.                    \tag{5}
$$
We justify the reflected critical range in this formula. In [Bannai–Kobayashi](https://arxiv.org/pdf/math/0610163), Theorem 3.11 itself is stated only for type $(k,-l)$ with $k>l\ge0$. For the reflected exponents use their generating-function identity, Theorem 1.17, which holds for every first Taylor exponent $a\ge0$ and every second exponent $b\ge0$. Its derivative is $(-1)^{a+b}a! A_\Lambda^{-b}e^*_{b,a+1}(A,0)$ at the old point $A$, after removing the indicated Laurent pole. By Definition 1.5 this number uses the Eisenstein–Kronecker series of fixed index $a+b+1$ evaluated at $s=a+1$. Summing the full original marks identifies that series with the primitive $L$-series in (1). To see the identification on either side of center, sum $\overline{l+A}^{\,a+b+1}|l+A|^{-2s}$ first for $\Re(s)$ large, substitute $l+A=(\Omega/M)\psi(\mathfrak a)$, and then continue in $s$ at the fixed index. This also proves the claim for $a=0$ or $b=0$; the primitive Hecke character gives no pole. The pole independent of the old mark is removed in the original primitive normalization; it also cancels under the two actual unit restrictions.

More explicitly the four-term restriction identity is an identity of analytic theta germs before taking coefficients (their Proposition 3.5, or the displayed computation in the proof of their Theorem 3.7). At the original markings the two single averages scale the full derivative by $\pi^{a+b+1}/p^{b+1}$ and $\pi^{a+b+1}/p^{a+1}$ respectively; the double average scales it by their product. These are $\pi^a/\rho^{b+1}$ and $\pi^b/\rho^{a+1}$. They use genuine prime-power old marks and the same two coordinate scales for both orders of differentiation. All these operations are identities before Taylor expansion. Thus the derivative calculation leading to (5) extends to all the indicated exponents and to the endpoints, with exactly the constants already fixed on the right half. Only (3) uses the complex functional equation.

Put $\eta=c_2/(M c_1)\in\mathbf Z_p^\times$. By (3), (5) and the symmetry of $E$,
$$
 \mathcal M(b,a)=\eta^{a-b}\mathcal M(a,b).                         \tag{6}
$$
In fact the principal-unit measure translated by $\langle\eta\rangle$ in the first coordinate is fixed by interchanging its coordinates. Equality of its power moments follows from (6) for all nonnegative $a,b$ divisible by $p-1$: the full ray implies $p-1$ is divisible by $12$, hence $(a+b)/2$ is divisible by $6$. Such pairs are dense in the two integral $p$-adic weights. Two-variable Amice uniqueness proves equality of the measures, for example by applying one-variable power-series uniqueness twice, using moments at weights tending to zero. This is an identity after a specified translation. The quadratic homogeneous term in additive weight coordinates of the original principal measure is therefore a linear combination of $(a+b)^2$ and $(a-b)^2$. Indeed the known zero of order at least two makes multiplication by the analytic unit from translation preserve the initial quadratic. 

For the fixed form at $2n+2$ integrate against $x^ny^n\,d\mathcal B$, and put $T=(\eta x/y)^h$. This is in $1+p^e\mathbf Z_p$ everywhere on the unit support. Division by the common unit $c_0(c_1c_2)^n$ gives, at every integer $|j|\le k$, exactly
$$
 U_j=M^{-jh}E_jJ_{n+jh,n-jh}=U_{-j}.
$$
The integral of $T^{-k}(T-1)^{2k}$ is in $p^{2ke}$ after the same division. Expanding it and pairing opposite indices proves (2). Nothing is divided by $p$ in the central difference. More generally for each integer $l\ge2$ and $n\ge lh$,
$$
 (l^2-1) U_0\equiv l^2 U_1-U_l\pmod {p^{4e}}.                    \tag{7}
$$
The Laurent polynomial $T^l+T^{-l}-2-l^2(T+T^{-1}-2)$ is divisible by $(T-1)^4$ in $\mathbf Z[T,T^{-1}]$. This follows either by expanding at one or by the recurrence in $T+T^{-1}$. Integrating and pairing the two equal readings proves (7), since $2$ is a unit. This version permits two widely separated critical arguments of the same form.

For instance if $n=2h$ and $l=2$ then
$$
 3E(2h,2h)I_{2h}\equiv4M^{-h}E(3h,h)J_{3h,h}
                   -M^{-2h}E(4h,0)J_{4h,0}\pmod {p^{4e}}.          \tag{8}
$$
The pure holomorphic endpoint $J_{4h,0}$ is a derivative in the invariant elliptic parameter at the original finite orbit. Its residual Euler factor $1-\rho^{-(4h+1)}$ must be kept. It is a unit here: modulo $\pi$ one has $\rho^{4h}=1$ and $\rho\equiv a_p(E)$; if $a_p(E)\equiv1\bmod p$ the Hasse bound for the covered large $p$ forces $a_p(E)=1$, whereas the full ray gives $a_p(E)=\pi+\rho\equiv2\bmod M^2$.

### A rational two-value test and its complex generating function

With $n=3h$, $l=2$ there is no weight-zero endpoint. Since $h\ge4e$ on the stated ray, all three Euler products are one modulo $p^{4e}$. For all positive $6\mid h$ define the fixed rational $S$-integer
$$
 C(h)=4M^h J_{4h,2h}-J_{5h,h}.
$$
Both terms have absolutely convergent ideal series for the same character $\bar\psi^{6h+1}$. Equations (2) and (7) give, whenever $p-1\mid h$,
$$
                   C(h)\equiv3M^{2h} I_{3h}\pmod {p^{4e}}.         \tag{9}
$$
Thus $v_p C(h)<4e$ suffices for finiteness of the entire usual $p$-primary group of $E/\mathbf Q$. For a test equivalent to finiteness, fix this $p$, let $h_j=(p-1)^2p^j$, and use the actual quadratic comparison of the cited Katz measure. The limit
$$
 \lim_{j\to\infty} C(h_j)/h_j^2
        =27\lim_{j\to\infty} I_{3h_j}/(3h_j)^2                    \tag{10}
$$
is nonzero if and only if the entire usual $p$-primary group is finite. Indeed $M^{2h_j}\to1$ and $4e-2v_p(h_j)\to\infty$. The diagonal comparison from the two-direction measure applies also with the constant weight multiplier $3$, by Taylor expansion of the same analytic branch and the same unit-period convergence. The implication when the group is infinite uses its corank contribution to the actual Selmer Fitting ideal. Nonvanishing on the finite side uses the original nondegenerate anticyclotomic mixed height.

One can see precisely what this arithmetic test does on the complex side. Define nonzero fixed complex constants
$$
 d_0=\frac{M}{\delta u_0\Omega},\qquad
 d_1=\frac{M^4\tau}{(u_0\Omega)^6},\qquad t_0=\frac{\tau}{M}.
$$
For $h=6k>0$ let $\alpha=\psi(\mathfrak a)$ range over all original ideals prime to $90$. Direct substitution in (1) gives
$$
 \frac{C(h)}{d_0d_1^h(5h)!}
 =-\sum_\alpha \frac{1}{\alpha}\left(\frac{\bar\alpha}{\alpha^5}\right)^h
   +4\,\frac{(4h)!}{(5h)!}\,t_0^h
       \sum_\alpha\frac{1}{\alpha}\left(\frac{\bar\alpha^2}{\alpha^4}\right)^h .
                                                                    \tag{11}
$$
The two ideal sums include the unit ideal and tend to one. The factorial ratio in the second term decays faster than any geometric progression. In particular $C(h)$ is nonzero for every sufficiently large $6\mid h$.

More strongly, the fixed rational power series $\sum_{k\ge1} C(6k) Z^k/(30k)!$ is meromorphic on the whole complex plane. After replacing $Z$ by $Z/d_1^6$ and dividing by $d_0$, its poles are all the distinct simple poles of
$$
 -\sum_{\alpha}\frac1\alpha\,\frac{z_\alpha Z}{1-z_\alpha Z},
 \qquad z_\alpha=(\bar\alpha/\alpha^5)^6.                          \tag{12}
$$
Indeed $\sum_\alpha |\alpha|^{-1}|z_\alpha|<\infty$, giving locally uniform convergence off these poles. Equality of two $z_\alpha$ first forces equal norms; the ratio $\beta/\alpha$ then lies on the unit circle in $K$ and its $36$th power is one. Thus it is a unit of $K$ and represents the same ideal. The second term in (11) has an entire generating function by the factorial ratio and the uniform bound on the absolutely convergent ideal sums. Hence none of the poles cancels. This gives a fixed rational series of infinite Hankel rank by the elementary linear-recurrence criterion for rational generating functions. In particular (9) constrains the coefficients of an explicit nonrational series. The divisibilities in (9) concern $C(h)$ before its factorial is removed. The set of $p$ on which (10) is nonzero remains to be determined.
