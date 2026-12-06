# R1219 — The constant coordinate of the actual elliptic trace through two digits

**Status: proved intermediate result.** Use the actual sources and maps of [R1205](R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md), [R1213](R1213-the-full-original-measure-on-the-complementary-weight-cm-theta-product.md), [R1214](R1214-a-single-coleman-residue-on-e289-for-the-original-whole-derivative.md) and [R1216](R1216-an-integral-coordinate-formula-for-the-original-single-puncture-residue.md). Write $E:y^2=x^3+B$, $B=289$, $\omega=dx/(2y)$, $F=\mathcal D_M f_E$, and $\phi^*\omega=cF\,dq/q$. At the good split prime $p=6h+1$, take $p>\deg\phi$ and omit the fixed exceptional primes of those results, including divisors of $6\cdot17L$, the selector denominators and the numerator and denominator of $c$. Use the actual roots $\alpha,\beta$ with $\alpha\beta=p$ and $v_p(\alpha)=0$. Set
$$
 D=G_H(0)G'_S(0),\quad A=12\alpha^3(\alpha^b-1),\quad
 \delta=\beta^m-1,\quad a=[\delta]\phi,\quad K=(\alpha^m-1)\deg\phi/c.
$$
Here $b,m$ have the meanings in R1213–R1214, $\theta=(\mathcal D_M\dot P)dq/q$, and $\Omega=a_*\theta$ on the one-puncture ordinary target $E^\circ=E\setminus\{O\}$. In its unique dagger coordinates
$$
 \Omega=\left(\sum_{n\ge0}a_nx^n+y\sum_{n\ge0}b_nx^n\right)\omega
$$
all coefficients lie in $\mathbf Z_p$ and
$$
 a_0\equiv ADK(1-\beta/\alpha)\pmod{p^2},\qquad
 a_1\in p\mathbf Z_p,\qquad a_n\in p^2\mathbf Z_p\quad(n\ge2),
 \qquad b_n\in p^2\mathbf Z_p\quad(n\ge0).                 \tag{1}
$$
In particular at either $T=(0,\pm17)$,
$$
 (\Omega/\omega)(T)\equiv a_0\equiv-\operatorname{res}_O(F_\eta\Omega)
 \pmod {p^2}.                                               \tag{2}
$$
The congruences control the actual coefficients of the finite trace. Horizontal nonvanishing of its leading term is open.

## 1. Integral trace

After tame depletion $\dot P=(U^b-1)Q_p$ in the notation of R1205. Its coefficient estimate (1), applied at both relevant $U$-indices, gives
$$
 a_n\bigl(\mathcal D_M\dot P-AD(1-\beta V)F\bigr)
   \in p^{v_p(n)+2}\mathbf Z_p .
$$
The excluded tame indices are zero in both series. This gives an integral congruence modulo $p^2$ on the formal ordinary locus, including cusps. Indeed this smooth tame curve with a nonempty finite supersingular set removed has an affine geometrically integral special fiber. A rigid differential on its formal-model generic fiber has a bounded denominator in the coherent differential module of the affine formal model. Scale a nonzero section by a power of $p$ to obtain an integral section with nonzero reduction. Its Taylor expansion in the completed local ring of a smooth cusp cannot vanish modulo $p$, since a regular section on an integral curve injects into this completed local ring after trivialization. This proves saturation of Fourier divisibility. A finite unramified extension for the marking does not change divisibility. The same argument gives integrality of $VF\,dq/q$ from its Fourier expansion.

After a fixed finite exclusion the nonconstant $\phi$ extends finitely and flatly between the good models. The elliptic isogeny $[\delta]$ is finite flat, including when $p$ divides its degree. The inverse image of the formal $E^\circ$ lies in the formal ordinary source since every supersingular point reduces under $a$ to $O$. The finite flat dualizing trace preserves integral differentials and their $p^r$-multiples, also at ramification. Put $W=a_*(VF\,dq/q)$. Using $[\delta]_*\omega=\bar\delta\omega$ and $\phi_*\phi^*\omega=(\deg\phi)\omega$ gives the congruence of actual differentials
$$
                 \Omega\equiv AD(K\omega-\beta W)\pmod{p^2}. \tag{3}
$$
The integral completed affine algebra of $E^\circ$ is $\mathbf Z_p\langle x\rangle\oplus y\mathbf Z_p\langle x\rangle$ by its monic equation in $y$. Thus the formal-model integrality and divisibility apply separately to every dagger coordinate.

## 2. Two poles and Cartier

Let $\mathrm{Ha}$ be the classical mod-$p$ Hasse invariant, normalized to have Tate expansion one. As a weight-two form on the ordinary special fiber, $\overline{VF}=\bar F^p/\mathrm{Ha}^2$ by the Fourier expansion principle, since $2p-2(p-1)=2$ and the coefficients of $F$ are rational. Hasse has simple zeros at the supersingular points and is nonzero at cusps, where $F$ is cuspidal. Hence this rational differential on the proper special fiber has poles of order at most two at the supersingular points. The pullback of $\mathcal O_E(2O)$ allows these double poles. The integral dualizing trace commutes with base change and with projection against this line bundle. Thus
$$
 \bar W=(u+vx)\omega,\qquad u,v\in\mathbf F_p,              \tag{4}
$$
since $1,x$ span $H^0(E,\mathcal O_E(2O))$.

The reduction of $a$ is separable because $p>\deg\phi$ and $\delta$ has unit differential. Cartier commutes with differential trace under this separable map. To check it, choose a separating target parameter $z$; it remains a $p$-basis on the source. Write the source differential as $\sum_{i=0}^{p-1}h_i^p z^i\,dz$ and use $\operatorname{Tr}(h_i^p)=\operatorname{Tr}(h_i)^p$ before extracting the $p-1$ term. The Fourier rule for Cartier gives $C(\overline{VF}\,dq/q)=\bar F\,dq/q$. Consequently $C(\bar W)=\bar K\omega$. On $E$ one computes from $y^{p-1}=(x^3+B)^{3h}$ that
$$
 C(\omega)=\binom{3h}{2h}B^h\omega=\bar\alpha\,\omega,
 \qquad C(x\omega)=0 .
$$
In both numerator polynomials the sole candidate exponent for extraction is $p-1=6h$. It is absent from $x(x^3+B)^{3h}$. Summing the quadratic character of $x^3+B$ over $\mathbf F_p$ shows that $a_p(E)$ is congruent to the coefficient of $x^{p-1}$ in $(x^3+B)^{3h}$, and the Weil polynomial gives $a_p(E)\equiv\alpha$. Equation (4) now gives $u=\bar K/\bar\alpha$. Insert this into (3), using $v_p(\beta)=1$, to get (1). Equation (2) follows either from R1214's exact residue or from the integrality of all the R1216 residue weights.

## 3. An unramified finite trace at a fixed torsion point

For an entirely étale sampling formula, enlarge $m$ once to be divisible also by the degree of a finite Galois field defining all geometric branch values of $\phi$. All the preceding statements hold for this choice of $a$. After omitting a fixed finite set of primes, the special branch locus is contained in the reductions of the characteristic-zero branch values: spread out the finite étale map over their complement. These reductions lie in $E(\mathbf F_{p^m})$, and $[\delta]=\mathrm{Frob}^m-1$ sends them all to $O$. Its derivative is a unit. Thus $a$ is finite étale above the formal $E^\circ$. At $T=(0,17)$,
$$
       (\Omega/\omega)(T)=\sum_{a(P)=T}(\theta/a^*\omega)(P). \tag{5}
$$
There are no ramification denominators. On the special fiber $Q=\phi(P)$ satisfies $\mathrm{Frob}^m Q=Q+T$. Since $3T=0$ and $T$ is rational, $Q\in E(\mathbf F_{p^{3m}})$. A Frobenius orbit above $Q$ has length at most $d=\deg\phi$, so all points in (5) lift uniquely in the unramified extension of degree $3m d!$.

There is also a finite-precision CM version of (5). On the formal inverse image of $E^\circ$, $a^*\omega$ is a basis of the differential module. Section 1 gives $\theta/a^*\omega\equiv AD/(\delta c)\pmod p$ as a function, since $v_p(\beta)=1$. An integral function constant modulo $p$ has the same value modulo $p^2$ on any two integral lifts of the same residue point: subtract the constant and divide by $p$. Thus each $P$ in (5) can, for the congruence (2), be replaced by the Serre–Tate canonical lift of its ordinary modular special-fiber point with the lifted prime-to-$p$ marking. This is a congruence of evaluations and does not assert that this canonical lift maps to $T$ in characteristic zero.

Finally $AK$ is a unit outside a density-zero subset of split primes. Put $e=\operatorname{lcm}(b,m)$, $t=a_p(E)$, $|t|\le 2\sqrt p$. For $t\ne\pm1$, any exceptional $p\le X$ divides one of the nonzero integers $t^e-1$, giving $O_e(\sqrt X\log X)$ possibilities. For $t=\pm1$, the split CM norm relation $4p=t^2+3s^2$ gives $O(\sqrt X)$ more. On every original positive-density split reservoir, outside this relative density-zero subset, a nonzero sample (5) modulo $p^2$ is equivalent to $v_p(D)\le1$. No infinitude of such nonzero samples is asserted.
