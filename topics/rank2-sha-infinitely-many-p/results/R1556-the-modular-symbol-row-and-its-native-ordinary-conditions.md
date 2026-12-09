# R1556 — The modular-symbol row and its native ordinary conditions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-modular-symbol-polynomial-for-all-the-norm-twists-on-one-ordinary-weight-row.md)。以下保留全部证明正文。

# A modular-symbol polynomial for all the norm twists on one ordinary weight row

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $M=90$, $D=3M^2$. Retain the Néron differential, the period lattice $\Omega\mathcal O_K$, the unit $u_0$ making $u_0\Omega$ purely imaginary, and the arithmetic CM character $\psi((\alpha))=\eta(\alpha)\alpha$ of primitive conductor $(M)$. Fix a sufficiently large good split prime $p$ and a marking $p=\mathfrak p\bar{\mathfrak p}$. Write $\pi=\psi(\mathfrak p)$ and $\rho=\psi(\bar{\mathfrak p})=\bar\pi$, with $v_{\mathfrak p}(\pi)=1$. Use the same pair of algebraic embeddings into $\mathbf C$ and $\overline{\mathbf Q}_p$ throughout. Write $\omega(t)$ for the Teichmüller character on $\mathbf F_p^\times$, regarded as an algebraic character in these embeddings. Put $d_0=p-1$.

For each $m\ge0$ there is **one** normalized cusp newform
$$
 d=d_0p^m,\qquad f_m=\operatorname{AI}_{K/\mathbf Q}(\bar\psi^{\,d+1}),
       \qquad k=d+2,\qquad N(f_m)=D.
$$
We compare the primitive Dirichlet twists $f_m\otimes\omega^j$, all at the same study prime, by integrating $f_m$ itself on the $p-1$ paths from $t/p$ to the cusp at infinity. Define
$$
 C_d=\frac{(2\pi_{\mathbf R}/i)^{d+1}}{\delta(u_0\Omega)^{d+1}},\qquad
 H_a=C_d\sum_{t=1}^{p-1}\omega(t)^{-a}
           \int_{t/p}^{i\infty} f_m(z)(pz-t)^a\,dz\quad(0\le a\le d).
                                                               \tag{1}
$$
All these numbers are algebraic. For $a=jp^m$ write $H_j(m)=H_a$; in particular $j$ ranges through the $p$ integers $0,\ldots,p-1$ and the two endpoints have trivial character. We prove the following statements.

* Write $r_p=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. Every $j$ satisfies $v_{\mathfrak p} H_j(m)\ge(m+1)r_p$.
* If the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite, there are at least $p-2$ values of $j$ for which $v_{\mathfrak p} H_j(m)=2m+O_p(1)$ as $m\to\infty$. The central $j=(p-1)/2$ is always among them. The two possible exceptional indices, when present, are interchanged by $j\mapsto p-1-j$.
* If that group is infinite, every $j$ satisfies $v_{\mathfrak p} H_j(m)\ge4(m+1)$ for all $m$. Thus eventual growth $2m+O_p(1)$ for even one $j$, or a strict violation of the latter bound at any finite $m$, suffices for usual finiteness.
* At $m=0$ the $p$ individual tests combine in one homogeneous modular-symbol polynomial with an exact scaled Fricke symmetry. A second integral change of basis exhibits two low even coefficients and the vanishing of every odd coefficient.

The individual estimates and the count concern the full original conductor and the same curve. The global criterion still requires establishing growth on the finite side for infinitely many study primes.

## The ordinary measure for the primitive marking

We first record the scope of the ordinary input. The formula for the finite grid in (2) of [the two division directions and the common rational sequence](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md) continues to hold at all sufficiently large good split $p$. This statement uses the full old primitive orbit; individual old points need not be fixed.

Indeed $(\pi)=\mathfrak p$, $(\rho)=\bar{\mathfrak p}$ and $\psi((\pi))=\pi$, $\psi((\rho))=\rho$, giving $\eta(\pi)=\eta(\rho)=1$. For $\alpha$ prime to $M$, distribution of $Z=\zeta-\bar z/A_\Lambda$, followed by the substitution $d'=\alpha d\bmod M$, gives
$$
 \sum_{S\in E[\alpha]}G(z+S)
    =\alpha\,\eta(\alpha)\,G(\alpha z),\qquad
 G(z)=\frac16\sum_{d\bmod M}^{\times}\eta(d)^{-1}Z(z+d\Omega/M).
                                                               \tag{2}
$$
At $\pi,\rho$ this is exactly the parent identity used in the finite grid. All old marks are prime to $p$ and defined over unramified extensions locally. Their translates have good integral power series on the required ordinary disks: the poles reduce to points of primitive prime-to-$p$ order, disjoint from the $p$-primary reduction of these disks. Use the Igusa coordinate over the completed unramified ring $W$ as in that construction. In its Fourier evaluation with $\lambda=\pi^n\rho^l$, the identification of the sixfold old weights uses $\eta(d)=\eta(\alpha)\eta(\lambda)^{-1}$ when $\alpha\equiv d\lambda\bmod M$. Here $\eta(\lambda)=1$ exactly. These are the two uses of the old congruences in the finite calculation. In particular its two Gauss directions and their depths are unchanged. The prime-to-$p$ old markings may be permuted by unramified Frobenius. Multiplication by $\pi$ permutes the entire orbit with the same coefficient.

Denote by $\mathcal B$ the pushforward from the two unit groups to principal units. The determinant proof in the cited source, (4), gives $\mathcal B\in I^{r_p}$ in $W[[1+p\mathbf Z_p,1+p\mathbf Z_p]]$. Its finite idempotent is exact, its two Euler eigenvalues give no new rational local invariants, and the finite old inertia is unchanged. Neither its Selmer-complex argument nor Rubin's two-variable main conjecture requires splitting of all old torsion in the residue field. The degree-two reading on the anticyclotomic line follows from the mixed-height and usual-primary comparison for this same $E$, up to the unit changes of frame in the finite grid. More precisely, if the usual primary group is finite, the line obtained by evaluating the same principal power on the two grid variables has order exactly two. Under the inverse Artin marking in the second variable this is the anticyclotomic line. The Katz/height order comparison applies at good split primes with the indicated finite exceptions. Any more restrictive ray used to identify a separate Hamilton period does not enter here. See [the specified ordinary mixed height and Perrin-Riou's leading term](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). In the infinite case, parity for this original curve of algebraic rank two gives $r_p\ge4$.

For integers $a,b\ge0$ put
$$
 M_p(a,b)=\int_{\mathbf Z_p^\times\times\mathbf Z_p^\times}
                  \langle x\rangle^a\langle y\rangle^b\,d\beta .
$$
This is the principal Katz evaluation, up to its fixed unit and fixed translations by units in the two variables. In particular a common divisor $p^m$ of $a,b$ gives $v_pM_p(a,b)\ge(m+1)r_p$. Write the degree-two part in the two weight variables, with $T_i=(1+p)^{s_i}-1$. If the usual primary group is finite, the function
$$
 Q(j)=\lim_{m\to\infty}p^{-2m}M_p(jp^m,(d_0-j)p^m)               \tag{3}
$$
is a polynomial in $j$ of degree at most two. Its coefficients are those of the quadratic homogeneous part in the variables $T_i$, times $\log_p(1+p)^2$. This limit follows term by term from the bounded integral group algebra and the vanishing of degrees zero and one. Multiplication of the measure by a group element does not change this leading term. The anticyclotomic reading gives $Q(d_0/2)\ne0$.

For use on both halves of the row, $Q(j)=Q(d_0-j)$. The scaled Fricke comparison for all positive ordinary weights in [the symmetric principal measure](../notes/2026-12-09-fricke-symmetry-and-two-noncentral-values-of-one-period-polynomial-for-the-original-ordinary-quadratic-coefficient.md) gives equality of the measure with its exchange of variables after one translation by a principal unit. At a general good split $p$, apply that comparison on the dense set where both exponents are positive multiples of $12(p-1)$. On that set the old multipliers in the two unit restrictions are both one by (2), and the two archimedean and finite-conductor signs are exactly those proved in the comparison. The two coherent unit markings can still contribute separate fixed units. In their quotient the common Igusa period cancels, leaving a rational $p$-adic unit, whose principal part gives the same translation argument. Equality extends by continuity, and translation acts trivially on the leading homogeneous form. In particular (3) has at most one exceptional pair; a possible double root on the middle line has already been excluded.

## One Dirichlet character on the norm and both local factors

The newform $f_m$ has real coefficients, trivial nebentype and weight $d+2$. Indeed $6\mid d$ and the finite factor of $\psi^{d+1}$ is the original primitive $\eta$. Its central sign equals $+1$. In the local root numbers compare to $\operatorname{AI}(\bar\psi)$: the quotient of the unitary Hecke characters is unramified at every finite place and the conductor times the different has generator $M\delta$. Its phase to power $\pm d$ is $i^{\pm d}$. The archimedean ratio is $i^d$. Their product is one also when $d\equiv6\bmod12$, since $d$ is even. The original sign is $+1$.

For the moment with $a+b=d$, the removal of the two Teichmüller parts gives first finite character $\nu=\omega^{-a}$ and second character $\omega^{-b}=\omega^a$. The inverse on the ideal side of the second marking changes the product of these two to the single character $\nu\circ N_{K/\mathbf Q}$. The infinity character is $\psi^{a+1}/\bar\psi^b$, with finite old factor $\eta^{d+1}$. Thus its inverse critical value is
$$
             L(f_m\otimes\bar\nu,a+1).
$$
This Dirichlet norm twist is trivial on all six global units even when its individual local factors have nontrivial values there. The finite character takes values in $\mu_{p-1}$ with its specified embedding.

First take $a\ge b$ and $\nu\ne1$. Both finite local characters have conductor one. Put $\tau(\nu)=\sum_{t=1}^{p-1}\nu(t)\exp(2\pi i t/p)$. In [Bannai–Kobayashi, Theorem 3.11](https://arxiv.org/pdf/math/0610163), stripping the connected character $\nu\circ N$ leaves the unramified value $\pi^{a+1}/\rho^b$ at $\mathfrak p$. Its actual multiplier is
$$
        \tau(\nu)\frac{\pi^{a+1}}{p\rho^b}.                        \tag{4}
$$
Using the coherent Weil root in place of the displayed additive root multiplies (4) by a value of $\nu$ at a unit. The rest of the interpolation formula, up to $p$-adic units from the ordinary period, original group translations and signs, is
$$
 a!\,(2\pi_{\mathbf R}/\sqrt3)^b
          (M/\Omega)^{d+1} L(f_m\otimes\bar\nu,a+1).                \tag{5}
$$
There are no unramified Euler deletions in this case. The hypothesis $a+1>b$ of the theorem holds on this half.

On the other hand, expansion on the vertical paths gives
$$
 H_a=C_d\,\frac{p^a i^{a+1}a!}{(2\pi_{\mathbf R})^{a+1}}\,
                \tau(\nu)L(f_m\otimes\bar\nu,a+1).                 \tag{6}
$$
For critical values outside the region of absolute Dirichlet convergence, first Mellin-transform the rapidly decreasing cusp integral in a variable $s$ and continue to $a+1$. The comparison of (4)–(6) has a common nonarchimedean scaling: $p^a/\bigl(\pi^{a+1}/(p\rho^b)\bigr)=\rho^{d+1}$, a unit, independent of $a$. The remaining explicit archimedean ratio after cancellation of the periods and $a!$ is a power of $\sqrt3/i$ times $1/(\delta u_0^{d+1} M^{d+1})$, also a unit at $p$. All Igusa periods and choices of coherent unit markings are units. Hence $H_a$ and $M_p(a,b)$ have the same $p$-adic valuation. Algebraicity of (6) with the specified complex normalization follows from the finite translate form of the Eisenstein–Kronecker expansion in the same theorem: express the critical value and its Gauss coefficient by summing its algebraic differential coefficients at the actual old and level-$p$ marked points. The Igusa unit belongs to the subsequent $p$-adic comparison and is unnecessary for the algebraicity assertion. Equivalently the same result follows from their algebraic theta transformation, Proposition 2.15, and the finite Fourier expression in the proof of Theorem 3.11.

For $\nu=1$, retain both of the original Euler factors in $M_p(a,b)$:
$$
 E(a,b)=(1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1}).
$$
In (6) the factor $\tau(\nu)L(f_m\otimes\bar\nu,a+1)$ is replaced by
$$
 \bigl[p(1-(1-\pi^{d+1}/p^{a+1})(1-\rho^{d+1}/p^{a+1}))-1\bigr]
                    L(f_m,a+1).
$$
This is the exact sum over nonzero additive classes modulo $p$. After the factor $p^a$ it is $\pi^{d+1}+\rho^{d+1}-p^a-p^b$. Its difference from $\rho^{d+1}E(a,b)$ is $(p-1)\pi^d/\rho$. Both expressions are units at the two endpoints. Indeed the rational point $(0,15)$ is a nonidentity point of order three by its horizontal flex. Thus $a_p(E)\equiv p+1\equiv2\bmod3$. For sufficiently large $p$, $a_p(E)\equiv1\bmod p$ would force $a_p(E)=1$ by Hasse, contradicting this congruence. Since $\rho\equiv a_p(E)\bmod\mathfrak p$, the factor $1-\rho^{-d-1}$ is a unit. At an interior index with $\nu=1$, $a,b>0$ and both expressions are directly units. The same equality of valuations holds in all these cases.

## The reflected half and the original Hessian

For $a+b=d$ let $c=\sqrt{\langle D\rangle}$ be the unique square root in $1+p\mathbf Z_p$. We fix its algebraic embedding by $c^2=D/\omega(D)$. The exact equality of the complex-normalized algebraic numbers is
$$
                         H_a=c^{\,b-a} H_b.                          \tag{7}
$$
For a nontrivial character $\xi=\omega^a$, the completed functional equation for the twist of the level-$D$ newform has conductor $Dp^2$ and sign $\epsilon(f_m)\xi(D)\tau(\xi)^2/p$. This is the primitive twist formula at a prime coprime to the level, with the positive additive root used in (6). It also follows by multiplying the two unramified local parameters of $f_m$ at $p$: their unitary product is one, leaving the two multiplicative Gauss factors and the conductor-$D$ phase $\xi(D)$. The real-coefficient contragredient twists by $\bar\xi$. On comparing (6) at $a,b$, the conductor powers cancel the quotient of $p^a,p^b$ and leave $D^{(b-a)/2}$. The factor $\tau(\bar\xi)\tau(\xi)=\xi(-1)p$ then leaves the exact factor $i^{-d}\omega(D)^a D^{(b-a)/2}$: here $i^{a-b}\xi(-1)=i^{-d}$. Finally $i^{-d}D^{d/2}=\langle D\rangle^{d/2}$, since $(D/p)=(3/p)=(-1/p)$ for a prime split in $K$. This proves (7). For trivial $\xi$ the already computed factor $\pi^{d+1}+\rho^{d+1}-p^a-p^b$ is symmetric, and the unramified Fricke equation gives the same identity. This proof uses no quotient by a possibly vanishing critical value. See [Atkin–Li, twists and pseudo-eigenvalues of $W$-operators](https://doi.org/10.1007/BF01390245).

Consequently $v_p H_j(m)=v_pM_p(jp^m,(d_0-j)p^m)$ on the right half. On the left it equals the valuation of that moment with the two arguments interchanged. These comparisons give the first and third assertions. If the group is finite, symmetry in (3) shows that $Q(j)\ne0$ gives $v_p H_j(m)=2m+v_pQ(j)$ for all sufficiently large $m$. A nonzero polynomial of degree at most two on the $p$ distinct rational integers $0,\ldots,p-1$ vanishes on at most two of them. This is the asserted count of actual norm twists with quadratic growth, with the two endpoints counted as separate critical values of the same trivial twist.

## The two low even sums on the first row

At $m=0$ set
$$
 \mathcal S(X,Y)=C_{d_0}\sum_{t=1}^{p-1}\int_{t/p}^{i\infty}
       f_0^{(p)}(z)\big(\omega(t)^{-1}(pz-t)X+Y\big)^{p-1}\,dz ,
$$
where $f_0^{(p)}=\operatorname{AI}(\bar\psi^p)$ is the weight-$p+1$ form in (1). Its coefficients are $\binom{p-1}a H_a$. They all belong to $p^{r_p}\overline{\mathbf Z}_p$. Equation (7) gives the polynomial identity $\mathcal S(X,Y)=\mathcal S(cY,X/c)$. Use the integral invertible substitution $X=U-V,\ Y=(U+V)/c$ and put
$$
 B_t(z)=\frac{c^{-1}+\omega(t)^{-1}(pz-t)}p,\qquad
 W_j=C_{d_0}\sum_{t=1}^{p-1}\int_{t/p}^{i\infty}
       f_0^{(p)}(z)B_t(z)^j(2c^{-1}-pB_t(z))^{p-1-j}\,dz .
$$
The constant and linear coefficients in $B_t$ are locally integral: $c^{-1}\equiv1\bmod p$ and $t/\omega(t)\equiv1\bmod p$. The actual coefficient of $U^j V^{p-1-j}$ is $\binom{p-1}j p^j W_j$. Reflection changes $V$ to $-V$, so $W_j=0$ for every odd $j$. In the infinite case we obtain in particular
$$
                        W_0\in p^4\overline{\mathbf Z}_p,\qquad
                        W_2\in p^2\overline{\mathbf Z}_p .           \tag{8}
$$
The first correction in $B_t$ contains a rational Fermat quotient since $\omega(t)\equiv t^p\bmod p^2$. It occurs in the complete weighted cusp sums above; isolating it from the other terms of the integrals would change (8). The change of basis supplies the valuation of the *sum* without assuming that the individual CM-normalized Manin integrals are integral. Recovering their common integral lattice across $p$, or giving an independent lower bound for one of the original values in (1), remains an additional global step.


## 补证：The integral modular-symbol measure and the two original Hessian entries

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-integral-modular-symbol-measure-and-two-hessian-entries-on-the-original-ordinary-row.md)。以下保留全部证明正文。

# The integral modular-symbol measure and two Hessian entries on the original ordinary row

Let $E:y^2=x^3+225$ with differential $dx/(2y)$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, $D=24300$, and let $p$ be a sufficiently large good split prime. Keep the primitive CM character $\psi$, $\pi=\psi(\mathfrak p)$, $\rho=\psi(\bar{\mathfrak p})$ and the CM normalization
$$
 C_d=(2\pi_{\mathbf R}/i)^{d+1}/(\delta(u_0\Omega)^{d+1})
$$
of [the original modular-symbol row](../notes/2026-12-09-a-modular-symbol-polynomial-for-all-the-norm-twists-on-one-ordinary-weight-row.md). For every $d\ge0$ divisible by $p-1$ put $f_d=\operatorname{AI}(\bar\psi^{d+1})$. The subscript in this note denotes the degree of the coefficient polynomial. Thus $f_0$ is the fixed weight-two form of $E$. Set $\alpha_d=\rho^{d+1}$ and $\beta_d=\pi^{d+1}$, and use
$$
              f_d^\alpha(z)=f_d(z)-\beta_d f_d(pz).
$$
The eigenvalue of $U_p$ is $\alpha_d$. We will obtain the integral measure on the path from zero to infinity in the specified CM normalization, simultaneously at all finite characters, and use it to evaluate all potential failures of fourth-power divisibility on the first row. Two comparisons keep the fixed weight-two curve visible. One of the resulting low sums reduces to weight-two symbols at rational cusps of denominator $p^2$. A linear combination with the other low sum reads the original anticyclotomic quadratic coefficient modulo $p$.

## The full measure on the path

Define its mass on the unit ball $t+p^n\mathbf Z_p$ by
$$
 \mu_d(t+p^n\mathbf Z_p)
      =C_d\,\alpha_d^{-n}\int_{t/p^n}^{i\infty}f_d^\alpha(z)\,dz
                \qquad(n\ge1,\ p\nmid t).                           \tag{1}
$$
These finite-level formulas are additive under subdivision by the $U_p$ eigenrelation. Let $\beta$ be the full Katz measure on the original old character in the two division coordinates, restricted to units in both slots, with the inverse ideal convention in the second slot as in [the original finite grid](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md). Its moment notation $\int x^d\eta(y/x)d\beta$ is well-defined on the quotient by the six global units for every finite Dirichlet character $\eta$: the ideal character from its finite part is $\bar\eta\circ N_{K/\mathbf Q}$ and $6\mid d$. Equivalently, use the Katz ray-class measure directly and the fixed old finite idempotent on these test functions. Coherent changes of the two unit bases multiply their coordinates by fixed units. For some fixed $g\in\mathbf Z_p^\times$ independent of $d$ and units $v_d\in W^\times$,
$$
             \mu_d=v_d\,(g y/x)_*(x^d\,\beta).                      \tag{2}
$$
Here $W$ is the completed unramified integer ring. In particular (1) is integral at every depth and all the $\mu_d$ are obtained on the same axis of the same two-variable measure. For $d=(p-1)p^m$,
$$
             \mu_d\equiv (v_d/v_0)\mu_0\pmod {p^{m+1}}              \tag{3}
$$
as measures on the whole unit group.

We prove (2) before making any assumption on the integral comparison of modular-symbol and CM periods. For primitive $\eta$ of conductor $P=p^n$ and positive additive Gauss sum $\tau(\eta)$, (1) evaluates as
$$
 C_d\,\alpha_d^{-n}\frac{i}{2\pi_{\mathbf R}}\,
                 \tau(\eta)L(f_d\otimes\bar\eta,1).
$$
In the removed term $f_d(pz)$ the cusp only depends on $t\bmod p^{n-1}$ and the primitive character sum along each fibre is zero. For $n=1$, the removed cusp is integral, giving the same conclusion. The conductor of the twist is $DP^2$ and its sign is $\bar\eta(D)\tau(\bar\eta)^2/P$, since $\epsilon(f_d)=1$. The completed Fricke equation and $\tau(\bar\eta)\tau(\eta)=\eta(-1)P$ therefore give the expression
$$
   \bar\eta(-D)\,
   \frac{C_d\,iD^{d/2}d!}{(2\pi_{\mathbf R})^{d+1}}\,
   \frac{\pi^{(d+1)n}}{p^n}\tau(\bar\eta)
                           L(f_d\otimes\eta,d+1).                    \tag{4}
$$
The equality $P^d/\alpha_d^n=\pi^{(d+1)n}/P$ pays both the varying weight and conductor. In Katz's interpolation of $x^d\eta(y/x)$ the connected Gauss sum is $\tau(\bar\eta)$ up to the character at a fixed unit determined by the additive root, and stripping $\bar\eta\circ N$ leaves $\pi^{d+1}$ at $\mathfrak p$. The complex coefficient is $d!(M/\Omega)^{d+1}$, with the corresponding fixed Igusa period to the exponent $d+1$. Comparing with (4) leaves a unit depending only on $d,p$ and the marked old frame, and a character value at one fixed unit. Indeed $i^{-d}D^{d/2}/M^{d+1}=\delta^d/M$; the further factors are $\delta^{-1}u_0^{-(d+1)}$, ordinary periods and unit changes of the coherent division coordinates. The quotient of additive roots in all conductors is one fixed element of $\mathbf Z_p^\times$. Thus the character factor, including $\bar\eta(-D)$, is $\eta(g)$ with the same $g$ for all $d$. The finite Fourier calculation on the original marked grid is valid for these tame as well as wild norm characters: summing the six generators of an ideal uses their product character, which is trivial on the six units. It does not require that $\eta$ itself be trivial there. The local marking and old unit permutability away from the full ray were checked in the preceding modular-symbol source. For the general interpolation and the weight-two elliptic modular-symbol comparison see [Bannai–Kobayashi, Theorem 3.11 and Proposition 3.12](https://arxiv.org/pdf/math/0610163).

At $\eta=1$, take the sum over the $p-1$ classes in (1). The exact amount after normalization by $C_d i L(f_d,1)/(2\pi_{\mathbf R})$ is
$$
          (1-\alpha_d^{-1})(1-\beta_d/p).
$$
Indeed for the unstabilized form the numerator before division by $\alpha_d$ is $\alpha_d+\beta_d-1-p^d$, and stabilizing subtracts $(p-1)\beta_d/p$. After reflection to $d+1$ this multiplier agrees with both unramified Katz Euler factors, including when $d=0$ and $L(f_0,1)=0$. This gives (2) for every character of each finite quotient, hence for its individual masses by Fourier inversion in characteristic zero. Integrality then follows from the right side. Finally $x^{(p-1)p^m}\equiv1\bmod p^{m+1}$ on all units, proving (3).

For a polynomial $F$ of degree at most $d$ one has the exact moment formula
$$
 \int_{t+p^n\mathbf Z_p} F(u)\,d\mu_d(u)=
 C_d\,\alpha_d^{-n}\int_{t/p^n}^{i\infty}
                     f_d^\alpha(z)F(t-p^nz)\,dz.                    \tag{5}
$$
One justification is the usual ordinary modular-symbol construction. For the right side, subdivision with $U_p$ sends the local polynomial to its actual substitute $z\mapsto pz-b$ at the child $t+bp^n$, as required by the kernel $F(t-p^nz)$. At a deeper level $l$ replacing $F(t'-p^lz)$ by $F(t')$ introduces a multiple of $p^l$ in its polynomial coefficients. At each fixed $d,p$ all the symbol values on integral polynomials and arbitrary cusp divisors have a common denominator in each sign, after their usual algebraic Shimura period normalization. This follows from the finite Manin presentation and the action of $\mathrm{SL}_2(\mathbf Z)$ on integral polynomials, or from the ordinary construction of the measure. The same holds up to a fixed scalar in our frame. For $d\ge p-1$ the critical values in (4) at $d+1$ are nonzero by the absolutely converging Euler product, for either sign of $\eta$. Choosing one primitive $\eta$ of either parity compares the corresponding Shimura period to the CM period up to a nonzero algebraic number by (4) and algebraicity of its Katz value. At $d=0$ the two Néron periods are algebraic multiples of $\Omega$ by CM and the modular parametrization. Thus the error tends to zero after summing over all children; no bound for the denominator uniform in $d$ or $p$ is invoked. This proves (5) by Riemann sums. The gain of integrality uniform in the exact normalization came from (2).

## All even sums and the modulus on the first row

Now take $d=p-1$, $c=\sqrt{\langle D\rangle}\in1+p\mathbf Z_p$ with $\omega$ fixed, and let $W_j$ be the sums following (7) of the preceding source, $0\le j\le d$. Write $W_j^\alpha$ for the same integrals with $f_d^\alpha$. The $U^jV^{d-j}$ coefficient is $\binom dj p^j W_j$. In (5) take $n=1$ and sum the complete tame classes. This gives
$$
 W_j^\alpha=\alpha_d\int
       \left(\frac{c^{-1}-\langle u\rangle}{p}\right)^j
       (c^{-1}+\langle u\rangle)^{d-j}\,d\mu_d(u).                  \tag{6}
$$
Thus all $W_j^\alpha$ are integral. The sign in the numerator follows from $u=t-pz$ in (5).

To undo stabilization consider the original polynomial before changing to $U,V$. Subtracting the stabilized polynomial only leaves its pure $X^d$ and $Y^d$ coefficients. At the other degrees the character $\omega^{-a}$ sums to zero at the integral cusp obtained from $f_d(pz)$. The two endpoint differences are respectively
$$
 (p-1)(\beta_d/p)\,C_d\int_0^{i\infty} f_d(z)z^d dz,\qquad
 (p-1)(\beta_d/p)\,C_d\int_0^{i\infty} f_d(z)dz .
$$
The two integrals with $C_d$ are $p$-integral. For the upper one this follows from untwisted Katz interpolation with its two Euler factors, both units for $d=p-1$ at this $E$ as proved in the preceding source. Fricke symmetry gives the same conclusion for the lower one since $D$ is prime to $p$. Applying $X=U-V,\ Y=(U+V)/c$ to these endpoint powers and cancelling the common $\binom dj$ proves
$$
                         W_j-W_j^\alpha\in p^{d-j}W.                \tag{7}
$$
The comparisons are in the marked $p$-adic algebraic closure when necessary. Hence every original $W_j$ is integral. Every odd $W_j$ vanishes exactly by the Fricke symmetry of the unstabilized polynomial. It follows that **the whole first-row polynomial is zero modulo $p^4$ if and only if**
$$
                       W_0\equiv0\bmod p^4,\qquad
                       W_2\equiv0\bmod p^2.                          \tag{8}
$$
Indeed $\binom{p-1}j$ is a unit, the change of variables is invertible over the integral ring, and all even coefficients with $j\ge4$ automatically satisfy this bound. Infinite usual $\Sha[p^\infty]$ implies (8). This gives an exact reduction of the row criterion to two entries, including its formerly uncontrolled high coefficients.

## Which Hessian the two low sums measure

Write $X=\langle x\rangle$, $Y=\langle y\rangle$, $\gamma=1+p$, $L=\log_p\gamma$, $A=\log_pX/L$ and $B=\log_pY/L$. Define actual native Hessian readings
$$
 H_+=\int(A+B)^2\,d\beta,\qquad H_-=\int(A-B)^2\,d\beta. 
$$
The first is anticyclotomic in the original ideal convention and the second cyclotomic. Since the principal branch is in the square of its augmentation ideal, its mass and both first moments vanish identically. Put $U_p=\alpha_d v_d\in W^\times$ in the following two formulas; it is a scalar, not a Hecke operator. Substitution from (2) into (6), using $x^d=X^d$, gives the exact integral
$$
 \frac{W_j^\alpha}{U_p}=\int
     \left(\frac{c^{-1}X-\langle g\rangle Y}{p}\right)^j
     (c^{-1}X+\langle g\rangle Y)^{d-j}\,d\beta .                  \tag{9}
$$
Thus the same nonzero scalar normalizes both entries. The factors $c^{-1},\langle g\rangle$ shift $A,B$ only by constants in $\mathbf Z_p$. Those constants do not affect an integral of a homogeneous quadratic in the shifted variables, since all lower moments are zero. Expanding the $j=0$ integrand to order two gives
$$
 \frac{W_0}{2^d U_p p^2}\equiv
       \frac{(L/p)^2}{8}\bigl(d^2H_++dH_-\bigr)\pmod p,\qquad
 \frac{W_2}{2^{d-2}U_p}\equiv (L/p)^2H_-\pmod p .                 \tag{10}
$$
For example, with the shifted exponents denoted temporarily by $a,b$,
$(e^{La}+e^{Lb})^d/2^d=e^{dL(a+b)/2}\cosh(L(a-b)/2)^d$.
The expansion is uniform for all integral $a,b$ and $p>5$. In the second formula each divided difference in (9) reduces to $(L/p)(a-b)$. The small endpoint errors in (7) make no change to these residues. In particular the combination
$$
       \frac{W_0}{p^2}-\frac d2 W_2
           \equiv 2^d U_p\,\frac{d^2}{8}(L/p)^2\,H_+\pmod p          \tag{11}
$$
extracts the original anticyclotomic coefficient in a common unit frame. It is essential to keep the $dH_-$ contribution to the first expression. Nonzero reduction in (11), or in the second formula of (10), forces usual primary finiteness by the full two-variable Selmer bound. Conversely (11) is only the reduction of the anticyclotomic coefficient; a finite group can have a nonunit leading coefficient.

## A reduction to cusps of the fixed weight-two curve

For $r\in(\mathbf Z/p^2)^\times$ set $q_p(r)=(r^{p-1}-1)/p\bmod p$. Define the weight-two modular symbol
$$
        m_E(a/s)=C_0\int_{a/s}^{i\infty} f_0(z)\,dz .
$$
For all sufficiently large $p$ its two signs have integral values on all cusp divisors by the fixed Néron periods and the finite Manin presentation for the fixed level $D$. Its arguments in the sums below are periodic modulo one. The leading cyclotomic reading has the entirely fixed-curve formula, up to a specified unit in the chosen frames,
$$
 W_2\equiv
   2^{d-2}\alpha_d(v_d/v_0)\rho^{-2}
          \sum_{r\in(\mathbf Z/p^2)^\times}
             \big(q_p(r)+q_p(D)/2\big)^2\,m_E(r/p^2)
                                                   \pmod p .         \tag{12}
$$
Indeed $\omega(t)\equiv t^p\bmod p^2$ so
$(c^{-1}-\langle r\rangle)/p\equiv q_p(r)+q_p(D)/2\bmod p$.
Use (3) inside (6) and use (1) for the actual $\mu_0$ mass at depth two. Before simplifying, that mass is
$\rho^{-2}\big(m_E(r/p^2)-\rho^{-1}m_E(r/p)\big)$. For fixed $r\bmod p$, $q_p(r+hp)=q_p(r)-h/r\bmod p$ ranges through $\mathbf F_p$. The sum of the squares of all elements in this field is zero for $p>3$, so the lower cusp term cancels. This proves (12). The constant shift can also be omitted from the full sum, since the pushforward $\mu_0$ has zero mass and first principal logarithmic moment. Formula (12) is a fixed-weight reading of $H_-$; replacing $H_+$ in (11) by the same one-variable cusp sum would discard one of the two physical division directions. The arithmetic of (11) across infinitely many split primes remains to be determined.


## 补证：The full ordinary Smith bound and two fixed weight-two input modules

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-smith-bound-on-a-whole-cm-weight-row-and-two-tests-on-fixed-weight-two-modules.md)。以下保留全部证明正文。

# The ordinary Smith bound on a whole CM weight row and two tests on fixed weight-two modules

Let $E=E_{225}$, where $E_b:y^2=x^3+b$, and use the two ordinary division directions, the integral Néron marking and the normalized values $H_j(m)$ of [the modular-symbol row](../notes/2026-12-09-a-modular-symbol-polynomial-for-all-the-norm-twists-on-one-ordinary-weight-row.md). Fix a sufficiently large good split prime $p$, put $d=p-1$, and keep the two entries $W_0,W_2$ of [the integral path measure](../notes/2026-12-09-the-integral-modular-symbol-measure-and-two-hessian-entries-on-the-original-ordinary-row.md). We prove
$$
 v_p H_j(m)\ \ge\ 2(m+1)+
                  \log_p\#\Sha(E/\mathbf Q)[p^{m+1}]
       \quad (m\ge0,\ 0\le j\le p-1).                                \tag{1}
$$
Both finite and divisible parts are counted at each finite exponent. We also calibrate the original positive-sign Hamilton comparison at every such $p$ to within a $p$-adic unit, using its complementary rank-zero marking on the same automorphic representation. Consequently there are two Fermat-quotient tests with **fixed weight-two input modules**. If the usual primary group is nonzero, the original modular-symbol functional and the original definite quaternionic functional both vanish on the explicitly given residue vectors (7) below. The tests control different entries of the ordinary Hessian.

## Integral control at the residual arithmetic point

Work with the actual finite CM component of the central Katz chart over $R=W[[T_1,T_2]]$ of the unramified coefficient ring at the marked prime. Use the compact Selmer complex of [the two-direction determinant](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), with the inverse principal-unit character on $T_{\bar{\mathfrak p}}E$. The condition at $\mathfrak p$ is zero and the condition at $\bar{\mathfrak p}$ is unrestricted. Its discrete Tate-dual arithmetic fibre has coefficient $E[\mathfrak p^\infty]$. We specify why the integral closed point $(p,T_1,T_2)$ gives the unmodified primary group.

First, $\rho=\psi(\bar{\mathfrak p})$ has $\rho\not\equiv1\bmod\mathfrak p$. Otherwise the integral trace $a_p(E)$ would be 1 by Hasse for sufficiently large $p$. The rational flex $(0,15)$ gives $3\mid\#E(\mathbf F_p)$ whereas $p\equiv1\bmod3$, contradicting $a_p(E)=1$. The compact residual étale line at the strict place therefore has no local invariants and its unramified first cohomology is zero. Its connected dual at the other marking has nontrivial tame inertia, and its Tate dual is étale with nontrivial residual Frobenius. Thus neither $H^0$ nor $H^2$ interferes at that place. More explicitly, for connected coefficient of exponent $p^a$ the local Euler characteristic gives order $p^a$ for $H^1$; the local $p$-adic formal points give a Kummer image of that order, with no anomalous reduction term. For the étale coefficient its Kummer image is zero, since the étale group of points on the reduction has no $p$-part. These statements also apply on the discrete side with the two local conditions exchanged by duality. At each fixed bad prime the old nontrivial inertia on this CM line has order prime to $p$ and remains nontrivial upon reduction for sufficiently large $p$. The usual unramified conditions at the other primes agree with the Kummer conditions. Fixed Tamagawa primes can be excluded. The residual global representations and their Tate duals have no invariants.

The perfect free representative of the compact complex commutes with derived specialization. At the closed residual point its extreme groups in degrees zero and three vanish by these invariant calculations and duality; its Euler characteristic is zero as in the cited determinant proof. Splitting unit entries over the local ring $R$ therefore gives a square matrix $D(T_1,T_2)$ in degrees one and two. Its determinant generates the Katz ideal of the original principal component up to a unit of $R$. In detail the comparison of the degree-two module with the one-sided class-field Iwasawa module at every height-one prime is unchanged by using this integral presentation. The coinduced invariant corrections at the two-dimensional decomposition group have codimension at least two even in the integral ring: they have finite rank over the coefficient integer ring, with any finite torsion giving still higher codimension. The old inertia correction vanishes on this component. Rubin's integral two-variable main conjecture identifies the height-one divisor, including the prime $(p)$, with the Katz divisor. The two-term presentation has torsion cokernel by this comparison and its characteristic ideal is its determinant ideal. The ring is regular factorial, so equality of the principal divisors is equality up to an integral unit. See [Rubin's main conjecture in the two-variable integral normalization, Bleher et al., Theorem 3.3.1](https://www.math.ucla.edu/~sharifi/publ/ChernIwasawa.pdf), and [the ordinary Selmer-complex construction and base change](https://arxiv.org/pdf/2006.02264).

At $T_1=T_2=0$, global Poitou–Tate duality identifies the cokernel with the dual of the discrete ordinary Selmer group in the designated CM component, tensored with $W$. The extended degree-one discrete conditions contribute no local invariant term, by the same residual calculations and passage up the $p$-power torsion. Restriction from $\mathbf Q$ followed by projection to the first CM factor over $K$ identifies the discrete Selmer group integrally with the usual $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$: the quadratic extension has degree two invertible at $p$, complex conjugation interchanges the factors, and the local Kummer conditions have just been identified on the two sides. In particular the resulting equality of lengths is
$$
 \operatorname{length}_W\bigl(\operatorname{coker}D(0,0)/p^a\bigr)
                   =2a+\log_p\#\Sha(E/\mathbf Q)[p^a].              \tag{2}
$$
Here rank two contributes $2a$ by Kummer; the usual finite-exponent sequence is exact since $E(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p$ is divisible.

Specialization at the two exponents $jp^m$ and $(d-j)p^m$ has $T_i\in p^{m+1}W$. Set $a=m+1$. With the same row and column operations giving Smith form at the origin, the specialized matrix agrees with this Smith form modulo $p^a$. Its column with original elementary divisor $p^b$ is divisible by $p^{\min(a,b)}$, using $b=\infty$ for a zero column. This proves (1) for the Katz unit moment. The conductor-$p$ Gauss sum, both unramified endpoint factors and twisted Fricke reflection in the modular-symbol row identify the attained valuations with those of $H_j(m)$, also on the reflected half with its exchanged exponents. In particular any $H_j(0)$ of valuation at most three proves $\Sha(E/\mathbf Q)[p^\infty]=0$. A nonzero usual primary group has $p$-rank at least two: its divisible corank has even parity for this rank-two curve and the finite quotient has a nondegenerate alternating Cassels–Tate pairing.

## Calibrating the Hamilton comparison on the same representation

We denote the anticyclotomic Katz specializations by $A_b$ for $E_b$. All use primitive Néron and ordinary-unit frames. The [original split Hamilton identity](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md), (8), has
$$
         \Theta_f^2=c_p[u]\,A_{225}\,(\iota A_{400}) .                \tag{3}
$$
Here $\iota$ inverts the finite character, $[u]$ is a group-like unit, and $\Theta_f$ is the ordinary tree measure of the fixed class function $f=a+\delta w$ of $\pi_{300}=\operatorname{AI}_K\psi_{300}$, normalized on the full right old toric character $\Omega^{-1}$. The mass $\Theta_f(1)=0$. We show $c_p\in W^\times$ up to the fixed finite exceptional primes and compatible algebraic unit extensions for the marking.

Use $\tau=\epsilon_5\circ N_{K/\mathbf Q}$ and $\Lambda=\Omega\tau$. The [complementary toric period inside the marked old compact subgroup](../notes/2026-12-09-a-doubly-cm-weight-one-factor-in-the-hamilton-table-and-its-four-ordinary-branches.md) provides a fixed algebraic old vector with character $\Lambda^{-1}$ and root value $h(1)\ne0$. More explicitly take the finite old torus projection of a translate at which that toric period is nonzero. It has fixed denominators and remains spherical at all good places. Its original $2$-type is preserved, and at $3$ the opposite uniformizer value is accompanied by the required $5$-type. Both twists $\psi_{300}\Lambda^{\pm1}$ have nonzero central value, being the characters of $E_{28125}$ and $E_{50000}$. They are the twists of the two original curves by the same quadratic character $\epsilon_5$.

Apply the bilinear primitive-character comparison underlying (3) to $h$ and its conjugate instead of first imposing any normalizer relation on $h$. Its sides are $\Theta_h(\xi)\Theta_{\bar h}(\xi^{-1})$ and $c'_p[u'](\xi)A_{28125}(\xi)A_{50000}(\xi^{-1})$. We detail the comparison of $c_p$ and $c'_p$, since a quantity varying with $p$ and merely nonzero would not suffice here.

* At every sufficiently deep primitive $\xi$ the normalized spherical Whittaker and Hermitian factors at $p$ use the same representation $\pi_{300}$ and the same spherical vector. The torus characters at $p$ differ only by an unramified character. In the split Mellin integral only the shell of valuation $-n$ contributes at conductor $p^n$. Its uniformizer value is cancelled by its inverse from the dual shell. The two normalized Gauss integrals give $p^n/\varphi(p^n)^2$ for both markings, and the two unit-counting sums cancel the denominators. The remaining normalizing spherical norm, adjoint value, Haar and zeta factors are identical, and the primitive ramified local base-change Euler factors are all one. In the product of the two Katz epsilon factors the unit roots satisfy $\alpha_{28125}\alpha_{50000}=\alpha_{225}\alpha_{400}=\alpha_{300}^2$, where $\alpha_b=\psi_b(\bar{\mathfrak p})$. Thus no new power of $p$, unit root or conductor remains in the ratio of comparison constants.
* Away from $2,3,5,p$ the spherical normalizations have value one. At the fixed old places the Hermitian pairings for the two actual old vectors, including their fixed global norms, give a nonzero fixed algebraic ratio, with probability Haar measures or the same fixed rational Haar normalization. This can also be seen by the finite sums on the compact old torus quotient and the fixed finite definite class set. The $p$-power anticyclotomic character is trivial on these compact units, on rational uniformizers at the inert old places and on the ramified uniformizer $\delta$, since $\delta^2$ is rational and the character has odd order. Fixed old primitive Euler choices therefore also give only nonzero fixed algebraic factors. The archimedean vector and representation are unchanged.
* The two pairs of complex Néron periods differ by fixed algebraic factors: the curves in each pair are isomorphic over $\mathbf Q(\sqrt5)$ by the explicit quadratic twist. At good $p$ away from 5 the pullback of the Néron differential under these isomorphisms is a unit. The ordinary period changes are units as well. Together with the common weight, this accounts for all period ratios in the bilinear comparison. Any change of Gauss basis or toric origin that depends on the character is absorbed in the stated group-like translation and has augmentation one.

Consequently the quotient $c_p/c'_p$ is a $p$-unit for all the split primes under consideration, without requiring the two toric lines at the old places to coincide. This argument compares the primitive interpolation factors of the two actual measures. Bounded finite-character uniqueness extends each bilinear identity to the augmentation, as in (3).

For $h$ the two axial neighbors have values $\theta h(1),\theta^{-1}h(1)$ for the value $\theta$ of the marked torus character on the good uniformizer, since the generator can be transferred by rational left invariance to the old line. With $\alpha=\alpha_{300}$, the complete ordinary parent subtraction gives
$$
 \Theta_h(1)=h(1)\alpha^{-1}
       \bigl(\alpha+p/\alpha-\theta-\theta^{-1}-(p-1)/\alpha\bigr)
      =h(1)(1-\theta/\alpha)(1-\theta^{-1}/\alpha).
$$
For the conjugate vector the two $\theta$'s are exchanged and the same ordinary root is used. The unordered pair $\{\alpha\theta,\alpha\theta^{-1}\}$ is $\{\alpha_{28125},\alpha_{50000}\}$. Thus the product of the two displayed mass factors has precisely the squared Euler multipliers in $A_{28125}(1)A_{50000}(1)$. They are nonzero since an actual Frobenius root has complex absolute value $\sqrt p$. Cancelling them in characteristic zero, the remaining ratio defining $c'_p$ is the fixed nonzero $h(1)\bar h(1)$ divided by the two fixed nonzero algebraic central values in Néron frames, times ordinary units. This is a $p$-unit away from a fixed finite set even when an individual Euler factor has positive valuation. This proves the assertion about (3). For the original $A_{400}(1)$ the Euler factor is itself a unit at all sufficiently large split primes by the rational three-torsion point $(0,20)$ and the nonzero central value of $E_{400}$. The same holds for its value at every integral principal weight.

## The fourth-power criterion and the two fixed modules

Let $X,Y$ denote the principal units on the original two-coordinate grid, and use the constants $v_d,g$ of the preceding integral modular-symbol comparison. Put $c=\sqrt{\langle D\rangle}$ and $n=d/2$. For $P=c^{-1}X$, $Q=\langle g\rangle Y$ one has
$$
  (P+Q)^d-\frac d2(P-Q)^2(P+Q)^{d-2}
                   \equiv 2^d(PQ)^{d/2}\pmod {p^4}.                \tag{4}
$$
Indeed write $\lambda=\tfrac12\log(P/Q)\in pW$. After division by $2^d(PQ)^{d/2}$ the left side is $\cosh(\lambda)^d-\tfrac d2\sinh(\lambda)^2\cosh(\lambda)^{d-2}$. Its constant is one and its quadratic term cancels. Fourth and higher terms lie in $p^4$ for $p>5$, also directly by the integral binomial expansion about equal principal units. Using (6),(7),(9) of the preceding integral modular-symbol comparison, the endpoint correction to $W_0-(d/2)p^2W_2$ is in $p^dW$. Therefore
$$
  W_0-(d/2)p^2W_2\equiv
       2^d\alpha_d v_d(c^{-1}\langle g\rangle)^n
                   \int(XY)^n\,d\beta\pmod {p^4}.                  \tag{5}
$$
The measure on $XY$ agrees with $A_{225}$ in the designated anticyclotomic direction up to a unit scalar and a principal translation. Upon evaluating at $n$, (3) and $A_{400}(-n)\in W^\times$ identify the last expression with a unit times $\Theta_f(n)^2$. If an inverse generator is used on the anticyclotomic line, replace $n$ by $-n$ throughout this valuation test. All those evaluations remain on the simultaneous trivial tame branch, also when $p\equiv7\bmod12$.

Take $\gamma=1+p$, and let $b_1$ be the coefficient of $\gamma-1$ in $\Theta_f$. Since $\Theta_f$ has zero mass and $n=(p-1)/2$ is a $p$-unit, its principal-weight value is congruent to $np\,b_1\bmod p^2$. Hence the left side of (5) has valuation either exactly two or at least four, with valuation two exactly when $b_1$ is a unit. By the exact two-entry criterion of the preceding note, the full modular-symbol polynomial of degree $p-1$ vanishes modulo $p^4$ if and only if
$$
                   W_2\in p^2W\quad\text{and}\quad b_1\in pW.      \tag{6}
$$
In particular (6) always holds if $\Sha(E/\mathbf Q)[p^\infty]\ne0$, by (1) and the symmetric first-row coefficient bounds.

Here $b_1$ modulo $p$ uses the original **integer-valued** Hamilton table $w$. For $r\in(\mathbf Z/p^2)^\times$ write $q_p(r)=(r^{p-1}-1)/p\bmod p$. Let $v_{2,r}$ be the terminal vertex of the depth-two ball with slope $r\bmod p^2$ in the torus coordinate of (3). The two fixed-module evaluations are
$$
 \begin{split}
 T_p&=\sum_{r\in(\mathbf Z/p^2)^\times} q_p(r)\, w(v_{2,r}),\\
 U_p&=\sum_{r\in(\mathbf Z/p^2)^\times} q_p(r)^2\,m_E^+(r/p^2)
                     \qquad\text{in the residue field}.             \tag{7}
 \end{split}
$$
The second functional is the fixed weight-two Néron modular symbol, projected onto its symmetric sign. The even weight $q_p$ under $r\mapsto-r$ means that the projected and the complete numerical sums agree. A fixed integer can clear its Manin denominators and its period may be changed by a fixed algebraic unit away from finitely many primes. Thus up to such normalization the second test is on the integral relative homology of $X_0(24300)$, and the first is on the integral group spanned by the fixed good-spherical definite double classes of $\pi_{300}$. Only their input vectors vary with $p$.

Indeed $\log_\gamma\langle r\rangle\equiv -q_p(r)\bmod p$. The finite toric mass of the terminal ball is $\alpha^{-2}(f(v_{2,r})-\alpha^{-1}f(v_{1,r}))$. At a fixed parent the $p$ values of $q_p(r)$ run through $\mathbf F_p$, so its term cancels. The original $b$-normalizer gives the first logarithmic coefficient for $f$ equal to $\delta$ times that for $w$, since the mass of $f$ is zero, as in (4) of the split Hamilton proof. Thus $b_1\equiv-\delta\alpha^{-2} T_p\bmod p$. On the modular-curve side (12) of the preceding integral path comparison gives $W_2\equiv(\text{unit})U_p\bmod p$. Its fixed constant translation in $q_p(r)$ drops out by the zero mass and first logarithmic moment.

We have proved that nonvanishing of **either** evaluation in (7) forces $\Sha(E/\mathbf Q)[p^\infty]=0$. If both vanish, the remaining digit of the first-row test is $W_2/p\bmod p$ in (6). The two fixed modules in (7) arise from different actual automorphic representations. No linear dependence of their Fermat-weighted input vectors, and no infinitude of primes violating their simultaneous vanishing, is assumed here.
