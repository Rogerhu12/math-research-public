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


## 补证：One real quadratic geodesic and a fixed rank-zero normalization

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-single-real-quadratic-geodesic-and-a-rank-zero-normalization-for-the-native-ordinary-central-row.md)。以下保留全部证明正文。

# A single real quadratic geodesic and a rank-zero normalization for the native ordinary central row

Put $E_b:y^2=x^3+b$, $K=\mathbf Q(\sqrt{-3})$ and $F=\mathbf Q(\sqrt5)$. Write $\epsilon_c$ for the quadratic idele class character of $\mathbf Q(\sqrt c)$, and $\psi$ for the marked arithmetic CM character of $E_{225}$. For $6\mid n$, $n\ge0$, let $f_{2n}$ be the normalized newform induced by $\bar\psi^{\,2n+1}$, of weight $2n+2$ and conductor $D=24300$. We use its unitary automorphic representation $\pi_n$ and the classical normalization $s=n+1$ of its central value. The finite order of the original character on local units divides six. Its positive powers here preserve the primitive conductor. Complex conjugation of the inducing character gives the same modular form.

There are two fixed markings of the split-at-infinity quadratic torus $F^\times$. Both live in the indefinite quaternion algebra
$$
 B=(5,-3)_{\mathbf Q}
  =\mathbf Q\langle i,j\rangle/(i^2=5,\ j^2=-3,\ ji=-ij),
 \qquad F=\mathbf Q(i).
$$
Write $P_C$ for integration over $F^\times\mathbf A_{\mathbf Q}^\times\backslash\mathbf A_F^\times$ with character $\kappa_C=\epsilon_C\circ N_{F/\mathbf Q}$, for $C=-3,-2$. We will specify genuine test vectors $\phi_{n,C}$ in $\pi_n^B$. Both use the same lowest weight vector at infinity. Define their Hermitian readings by
$$
         h_C(n)=\frac{|P_C(\phi_{n,C})|^2}{\|\phi_{n,C}\|^2}.
$$
With simultaneous Haar conventions, the following cross-multiplied identity includes possible zero central values:
$$
 h_{-3}(n)\,L(f_{2n}\otimes\epsilon_{-2},n+1)
             L(f_{2n}\otimes\epsilon_{-10},n+1)
 =
 h_{-2}(n)\,L(f_{2n},n+1)
             L(f_{2n}\otimes\epsilon_5,n+1).                         \tag{1}
$$
In fact the two Hermitian readings are the respective central products times exactly the same positive constant for each weight. The norms in this definition are essential when test vectors have been realized using different finite old projectors.

For all sufficiently large split study primes $p$ with $a_p(E_{225})\ne-1$, put $n=(p-1)p^m$, $m\ge0$. The denominator $h_{-2}(n)$ is nonzero. The nonnegative real ratio
$\mathscr R_n=h_{-3}(n)/h_{-2}(n)$, allowing zero for the numerator, is rational and in the original $p$-adic embedding satisfies
$$
 v_p(\mathscr R_n)=v_p(A_{225}(n))\ \ge\
   2(m+1)+\log_p\#\Sha(E_{225}/\mathbf Q)[p^{m+1}].                 \tag{2}
$$
Here $A_{225}$ is the native anticyclotomic Katz measure, evaluated in principal weight, with the original differential and the actual CM conductor. We use $v_p(0)=+\infty$. Formula (2) places the usual primary bound on a ratio supported by one fixed closed real geodesic with two explicit finite projectors. It also holds on the inert-in-$F$ part of the ordinary study primes subject to the same trace exception. In this case a primitive integral vector never meets either root of the geodesic polynomial modulo $p$.

## The local signs select discriminant fifteen

The induction of $\kappa_C$ from $F$ is $\epsilon_C\oplus\epsilon_{5C}$. The representation $\pi_n$ has the self-twist $\epsilon_{-3}$. Thus the first product of local root numbers is that of $\pi_n$ and $\pi_n\otimes\epsilon_5$, and the second is that of $\pi_n\otimes\epsilon_{-2}$ and $\pi_n\otimes\epsilon_{-10}$. The Tunnell–Saito test for these local Rankin factors includes $\epsilon_{5,v}(-1)$; it is $+1$ at every place. The central character of $\pi_n$ is trivial.

At $2$ the character $\epsilon_5$ is unramified quadratic. The original conductor exponent is $2$ and the exponent after the $-2$ twist is $6$. Indeed $K_2$ is unramified quadratic, the original inducing character has nontrivial residual cubic part, and the norm-pullback of $\epsilon_{-2,2}$ has conductor three. The two inducing characters retain distinct conjugates after twisting. Both pairs of root numbers therefore multiply to $+1$, by the unramified twist formula. At $3$, the $-2$ twist is trivial, since $-2$ is a square in $\mathbf Q_3$. The conductor exponent of $\pi_{n,3}$ is $5$ and $\epsilon_{5,3}$ is unramified quadratic. Both signs are $-1$.

At $5$ the inducing extension $K_5$ is unramified quadratic. Its tame cubic character on $\mathbf F_{25}^\times/\mathbf F_5^\times$ becomes a character of order six after multiplication by the quadratic character through the norm. For either nontrivial residue character $\theta$, the Gauss sum for the trace additive character is $5\theta(\delta)$ with $\delta=\sqrt{-3}\bmod5$. Indeed the unique trace-zero line contributes $4\theta(\delta)$, the other lines each contribute minus their character value, and all line character values sum to zero. Using inverse characters just conjugates the calculation. The ratio of the two sums is $\epsilon_{5,5}(N\delta)=(3/5)=-1$. The unramified induction factor and the uniformizer factor agree; the added quadratic has value one on the rational uniformizer in $K_5$. The additional twist $\epsilon_{-2,5}$ is unramified and both rational conductor exponents are two, so it preserves this product. At infinity the two inducing twists in each product give the same discrete series and the product of root numbers is $+1$. The other finite places are unramified. This proves that both periods are distinguished precisely on the inner form of discriminant $15$. The displayed presentation of $B$ has this discriminant by the Hilbert symbols at $3,5$, and splits at infinity. A genus-period computation on the split quaternion algebra of the original modular curve would have two locally vanishing factors.

## The two old lines on the same torus

We realize the unramified spherical vector at all good places with $\mathcal O_{F,v}^\times$ preserving the chosen lattice. At $2,3,5$ choose the $\kappa_{C,v}^{-1}$ eigenspace for $F_v^\times/\mathbf Q_v^\times$, which is compact. Multiplicity one and the local signs give dimension one in all six cases. These spaces and test vectors may be fixed once across the weights. At a bad place the finite unit character in the unitary inducing data is unchanged. At the ramified place of $K$ take $\delta$ as uniformizer: the quotient of the two complex CM directions on this principal generator is $-1$, and the other old unit characters have exponent dividing six. At an inert bad place the uniformizer can be taken rational. Thus the weight variation at these uniformizers is trivial for $6\mid n$ as well. In more detail the local markings are as follows.

* At $2$, $F_2$ is unramified. The target character $\kappa_{-3,2}$ is trivial, since $\epsilon_{-3,2}$ is unramified and valuations of norms are even. The depth-zero cuspidal representation is compactly induced modulo center from the sign representation of $\mathrm{GL}_2(\mathbf F_2)$. At the vertex fixed by $\mathcal O_{F,2}^\times$, its line is trivial on the residual torus of order three. For the reference, $\kappa_{-2,2}$ has conductor three and is trivial on $\mathbf Q_2^\times$. The norm on each principal-unit graded piece in the unramified extension is induced by the surjective residue trace; in particular the conductor-three character stays nontrivial at the second principal-unit layer. The six vertices of distance two from the torus-fixed vertex form one torus orbit. Its stabilizer modulo center is the image of $1+4\mathcal O_{F,2}$, with the image of $1+8\mathcal O_{F,2}$ of index two. The latter fixes both outward children, while a representative of the other coset interchanges them and fixes the incoming edge. Its action on the translated sign line is $-1$. This is exactly the restriction of the reference character. Averaging a single such vertex line with $\kappa_{-2,2}$ gives its nonzero six-vertex projection, with squared norm $1/6$ for unit initial norm. The transitivity and stabilizers follow also by representing a ray vertex at distance $e$ by the order $\mathbf Z_2+2^e\mathcal O_{F,2}$.
* At $3$, the embedded unramified quadratic subfield in the division algebra has residue field $\mathbf F_9$. The target is the residual quadratic character on $\mathbf F_9^\times$ given by the norm to $\mathbf F_3^\times$. The reference is trivial. Both have value $+1$ at the scalar uniformizer. The exact old projectors are the probability integrals of these characters on $F_3^\times/\mathbf Q_3^\times$ against $\pi_{n,3}^B$. They are finite sums on the fixed smooth division-algebra type, select distinct one-dimensional lines, and make no choice of a split-at-three newvector.
* At $5$, $F_5$ is ramified. Both characters are trivial on units and send $\sqrt5$ to $-1$, since its norm is $-5$ and each rational character at $5$ is unramified quadratic. In the depth-zero division representation the two unramified-Cartan cubic lines are interchanged by a division uniformizer. The residual units of the ramified subfield are central. Since $(\sqrt5)^2=5$ is central, its negative eigenspace gives the common old line.

Choose any nonzero vector in each selected line. The spherical Hermitian integral at a good place has normalized factor one. At each of the three old places the matrix coefficient divided by the norm of the chosen vector is precisely the inverse character along the torus. Its toric integral is the entire compact quotient volume. The remaining normalization of this local factor is common: all four standard local $L$-factors are one there, since the rational representations and their indicated twists are supercuspidal. The adjoint, quadratic-extension and zeta terms are the same. At infinity the two real characters are both $\operatorname{sgn}\circ N_{F_\infty/\mathbf R}$. For the positive diagonal torus the normalized discrete-series lowest-vector matrix coefficient in coordinates adapted to its axis is $(2\sqrt t/(1+t))^{2n+2}$. On the negative component the two discrete-series summands are interchanged and the diagonal Hermitian coefficient is zero. The local archimedean integral is nonzero; its positive-component part in measure $dt/t$ is $4^{n+1}\mathrm B(n+1,n+1)$ for both tests. We may use this same real conjugating matrix for both markings.

Apply the general pure-tensor Waldspurger formula in [Cai–Shu–Tian, §2, equation (2.1)](https://arxiv.org/pdf/1408.1733#page=13). The local calculations show that every normalized factor is the same for the two readings. Both use the same adjoint $L$-value and the same global measures. Artin factorization then proves (1) and the assertion about its common positive multiplier. No assumption of coprime conductor between the toric character and the original newform has been made.

## One geodesic with two finite projections

The positive torus in $B_\infty^\times/\mathbf R^\times$ has as its axis the two real embeddings of $F$; in a real splitting its fixed quadratic form can be taken to be its norm form up to a constant. The narrow class group of $F$ is trivial: the Minkowski bound is less than two and $\varepsilon=(1+\sqrt5)/2$ is a norm-negative unit. At every finite place, multiplication by $\kappa_{C,v}$ makes the toric integrand invariant under $\mathcal O_{F,v}^\times$. At the good places this uses just the unit part of the spherical lattice, not an assertion of invariance under a noncompact torus. Narrow principality allows every finite torus idele to be moved by a totally positive element of $F^\times$ to such units. The positive archimedean segment is closed by the totally positive unit $\varepsilon^2$. A norm-negative unit accounts for the other component with the same full character compensation at the finite places.

In a common sufficiently small compact open level fixing both finite vectors one can use the same fixed power of $\varepsilon^2$ as a geometric stabilizer. Passing to the resulting finite cover repeats each segment by the same fixed multiplicity. After the indicated finite projections each period is read on this single closed real geodesic. For example if $Q$ is the binary quadratic form attached to the fixed embedding in a real splitting, the holomorphic reading is the integral of the projected holomorphic form times $Q(z,1)^n\,dz$ between $z_0$ and the image of $z_0$ under that unit, up to the common archimedean normalization. This follows by changing variable from the positive torus coordinate to its action on $z_0$ on the axis. The calculation is [Popa, §6.1, equations (6.1.5)–(6.1.8)](https://imar.ro/~apopa/spval.pdf). We use this real change of coordinates only; the finite projectors here were determined separately for the ramified conductors. As the weight varies it is the automorphic form and the power of $Q$ that vary. The quadratic field, embedding, finite level, segment and both old projectors are fixed.

## The archimedean calibration and the ordinary valuation

In weight two the four curves, in target and reference order, are
$$
       (E_{225},E_{28125}),\qquad(E_{-1800},E_{-225000}).
$$
These are the twists of the original curve with multipliers $1,5,-2,-10$ on its quadratic-twist parameter; the Mordell coefficients are $225$ times the cubes of these multipliers. The self-twist by $\epsilon_{-3}$ accounts for the first torus marking. The original curve has central zero; the three other central values are nonzero. For the last, [Cremona 388800z1, LMFDB 388800.z1](https://www.lmfdb.org/EllipticCurve/Q/388800/z/1) has trivial rational torsion, Tamagawa product two, and exact analytic order of Sha one in rank zero. Thus $L(E_{-225000},1)/\Omega_{\mathrm{real}}=2$. The [published reliability statement](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q) specifies exact modular-symbol computation of this rank-zero quotient in the conductor range up to $500000$. This uses the analytic invariant and does not assume the BSD prediction for the actual group. The other two nonzero centers occur respectively in the [old Hamilton comparison](../notes/2026-12-09-a-doubly-cm-weight-one-factor-in-the-hamilton-table-and-its-four-ordinary-branches.md) and the [three original projective periods](../notes/2026-12-08-three-ordinary-projective-periods-and-the-two-ternary-neighbours-of-the-reference-pairs.md). In particular $h_{-3}(0)=0$ and $h_{-2}(0)>0$.

The CM characters of all four curves are quadratic twists $\psi_b=\psi\cdot\epsilon_c\circ N_{K/\mathbf Q}$. Their odd powers $\bar\psi_b^{\,2n+1}$ therefore give exactly the primitive twists occurring in (1). In each case classical evaluation at $n+1$ is evaluation at $1$ of $\bar\psi_b(\bar\psi_b/\psi_b)^n$. Their algebraic central values use the same gamma factor $n!$, and the periods have the same powers because the infinity types agree. In the quotient of four values all gamma and transcendental period factors cancel up to algebraic scalars: the fixed quadratic-twist isomorphisms between the four elliptic curves identify the Néron lattices up to fixed algebraic multiples, with at most fixed rational differential indices. Their powers are units above all sufficiently large $p$. Fixed primitive conductor scale factors behave the same way, and the old local Euler factors are already one. This proves algebraicity of the complex ratio whenever defined, independently of any choice of a period for a Jacquet–Langlands transfer.

There is a rational calibration using only four fixed sets of modular paths on the original split modular curve. The self-twist by $\epsilon_{-3}$ identifies the two reference automorphic twists with the **even** Dirichlet twists $\epsilon_6,\epsilon_{30}$, of primitive conductors $24$ and $120$. Write $\xi_M$ for the primitive even quadratic characters of conductors $M=5,24,120$, with positive fundamental discriminants $5,24,120$, and let $\xi_1=1$. Set
$$
 S_M(n)=\sum_{a\bmod M}\xi_M(a)
        \int_{a/M}^{i\infty} f_{2n}(z)(Mz-a)^n\,dz .
$$
For $M=1$ use the path from zero. Translating by $a/M$ leaves the polynomial $M^n z^n$. The resulting Mellin integral, with the Gauss sum taken with positive exponential, is
$$
 S_M(n)=M^n \tau(\xi_M)\,
        \frac{i^{n+1}n!}{(2\pi)^{n+1}}\,
                          L(f_{2n}\otimes\xi_M,n+1).
$$
This is the classical integral identity after continuation from absolute convergence, or directly the Mellin integral of the finite primitive additive combination. No primitive factor was removed: at every prime dividing the twist or original level the automorphic twist remains supercuspidal with standard Euler factor one. At $3$, where the character $\epsilon_6$ or $\epsilon_{30}$ is ramified, the use of the $\epsilon_{-3}$ self-twist is particularly important. The Gauss sums are $\sqrt M$ with this convention, including $\tau(\xi_1)=1$. Hence, when the reference is nonzero, (1) is equivalently
$$
             \mathscr R_n=24^{\,2n+1}
                    \frac{S_1(n)S_5(n)}{S_{24}(n)S_{120}(n)} .       \tag{3}
$$
All four weighted cuspidal symbols have rational coefficients in the same sign of the same rational Hecke eigenform. In fact complex conjugation on the underlying paths sends $a$ to $-a$ and gives the same orientation and polynomial sign for each of the four even characters. The one-dimensional signed rational eigensymbol line gives a common nonzero modular-symbol period, making their four values rational multiples of that period. Equivalently one may apply the same-sign critical-value rationality for a rational newform and even twists to the displayed Mellin identity. This proves rationality and positivity of the nonzero ratio. The four sets of path endpoints have denominators at most $120$ for every weight and study prime.

For the local comparison at a good split $p$, use a common ordinary formal parameter after extension of the unramified coefficient field. The four curves are isomorphic there by the prime-to-$p$ quadratic-twist scales, units on the differential. Ordinary periods for the four integral parameters have unit ratios. Their common powers cancel with the same factorials and powers of the archimedean markings. In Katz's interpolation at the central anticyclotomic weight $n$, both local Euler multipliers are units here. At the bottom the unit root is $\epsilon_c(p)\rho$, with $\rho$ the ordinary root of $E_{225}$. Modulo $p$ a unit Euler multiplier can fail only if this unit root is $1$; for the integral principal weights $n$ under consideration the residual character is unchanged. More explicitly, writing $\pi_b=\epsilon_c(p)\pi$ and $\rho_b=\epsilon_c(p)\rho$ for the connected and ordinary CM generators, the complete central multiplier is $(1-\pi_b^n/\rho_b^{n+1})^2$. At positive $n$ the nonconstant term has valuation $n$; at $n=0$ the factor is $(1-\rho_b^{-1})^2$. The condition $a_p(E_{225})\ne\pm1$ removes either sign, since $\rho\equiv a_p(E_{225})\pmod p$ and the Hasse bound applies. The positive sign is impossible for all sufficiently large split $p$ by the rational point of order three. Thus excluding the stated negative sign suffices. Among $p\le x$ at most $O(\sqrt x)$ split CM primes have trace $-1$, by $4p=1+3b^2$. In particular the conditions allow positive-density sets of ordinary primes of either splitting behavior in $F$.

For each of the three rank-zero references, Katz mass in its native Néron marking is a unit outside the fixed finite exceptions and the indicated trace exception, by its nonzero algebraic bottom value and the two bottom Euler factors. Every integral principal specialization stays a unit. For the target the corresponding Katz specialization is $A_{225}(n)$. Consequently (1) gives the first equality of (2), with no unspecified weight-dependent valuation. In the [integral Smith bound on the original component](../notes/2026-12-09-the-ordinary-smith-bound-on-a-whole-cm-weight-row-and-two-tests-on-fixed-weight-two-modules.md), both principal parameters at exponents $n,n$ lie in $p^{m+1}W$. Applying its column-divisibility argument with $a=m+1$ gives (2). This argument uses the full usual Kummer group at the arithmetic fiber. The two identical exponents here double the total weight used for the first row of that note.

When the usual primary group is finite the original anticyclotomic measure has exact order two, hence $v_p(\mathscr R_{(p-1)p^m})=2m+O_p(1)$ for all large $m$. When the usual group is infinite the same readings have valuation at least $4(m+1)$, because the usual divisible corank is even and positive. At $m=0$, valuation at most three already forces trivial usual primary group. These are consequences of the exact original comparison and of (2). See the [mixed-height and ordinary derivative comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md).

Finally at an ordinary study prime inert in $F$ the integral lattice for the embedded unramified quadratic torus may be identified with $\mathcal O_{F,p}$; its associated polynomial is a unit multiple of the norm in an integral basis. Consequently on every primitive column the norm is a unit and
$$
             N_{F_p/\mathbf Q_p}(v)^{(p-1)p^m}
                         \equiv1\pmod {p^{m+1}}.
$$
At a split study prime the two isotropic lines have to be retained. This assertion concerns the polynomial on columns; it does not compare different-weight automorphic eigenforms. In particular it does not force a nonzero first weight derivative of the fixed geodesic functional. The determination of the two finite projections and their calibrated central ratio leaves the infinitude of study primes with finite usual primary group open.

## 补证：Three real quadratic cycles and rational signed roots of the same central values

完整补证原稿见 [来源笔记](../notes/2026-12-09-three-real-quadratic-cycle-pairs-and-rational-signed-roots-for-the-same-four-primitive-central-values.md)。以下保留全部证明正文。

# Three real quadratic cycle pairs and rational signed roots for the same four primitive central values

Let $\Pi_n$ be the unitary representation of the original weight $2n+2$ newform $f_{2n}=\operatorname{AI}_{\mathbf Q(\sqrt{-3})}\bar\psi_{225}^{\,2n+1}$, $n\ge0$, $6\mid n$. For $a=1,5,6,30$ put $L_a=L(f_{2n}\otimes\epsilon_a,n+1)$ with primitive local factors, and let $S_M$ be the integral on the fixed paths of denominator $M$ in [the discriminant-fifteen comparison](../notes/2026-12-09-a-single-real-quadratic-geodesic-and-a-rank-zero-normalization-for-the-native-ordinary-central-row.md), (3). The primitive conductors $M_a$ are $1,5,24,120$ respectively. In the original CM markings these are precisely the four curves with coefficients $225,28125,-1800,-225000$. This follows from the self-twist by $\epsilon_{-3}$ at every weight.

There are three indefinite Shimura-curve realizations using these same four values. For $D=5,6,30$ put $F_D=\mathbf Q(\sqrt D)$. Their Hermitian and signed readings give
$$
\begin{array}{c|c|c|c|c}
 D &\operatorname{disc}(B_D)&\mathscr R_D&
 c_D&\text{fixed-path expression for }\mathscr R_D\\ \hline
 5 &15&L_1L_5/(L_6L_{30}) &24&
       24^{2n+1} S_1S_5/(S_{24}S_{120})\\
 6 &6&L_1L_6/(L_5L_{30})&5&
       5^{2n+1} S_1S_{24}/(S_5S_{120})\\
 30&10&L_1L_{30}/(L_5L_6)&1&
       S_1S_{120}/(S_5S_{24}).
\end{array}                                                        \tag{1}
$$
The constant in the path column is $c_D^{2n+1}$; it comes from the four Gauss sums and the four fixed powers of the cusp denominators. The identities are understood in cross-multiplied form when a reference vanishes. The reference factors are nonzero in weight two, and at every weight $n=(p-1)p^m$ on the ordinary study primes specified below.

There exist fixed $\lambda_D\in\mathbf Q_{>0}$ and canonically oriented rational readings $r_D(n)$ after a choice of one fixed finite Hecke operator for each $D$, such that
$$
                         r_D(n)^2=\lambda_D\,\mathscr R_D.           \tag{2}
$$
These readings are ratios of two rational cycle functionals on the same signed rational Hecke line of the corresponding fixed Shimura curve. In particular the square classes in (1) are independent of the weight wherever the readings are nonzero. The variation in the Hecke eigenform remains present. The argument constructs the signed coordinate without choosing an independent algebraic square root separately at each prime.

## Local signs and the fixed torus types

For the target marking on every $F_D$ take $\kappa_0=\epsilon_{-3}\circ N_{F_D/\mathbf Q}$. The reference marking is $\epsilon_{-2}\circ N_{F_5/\mathbf Q}$ for $D=5$, and $\epsilon_{-15}\circ N_{F_D/\mathbf Q}$ for $D=6,30$. They have common character $\operatorname{sgn}(N)$ at infinity. Induction over $\mathbf Q$ produces the two products in the appropriate row of (1). At $3$ the root numbers for the twists $1,5,6,30$, after division by the root number of $\Pi_n$, are $(+,-,+,-)$. Indeed $\epsilon_6$ is $\epsilon_{-2}$ up to the CM self-twist, $-2$ is a square at $3$, and $\epsilon_5$ is unramified quadratic with rational conductor exponent $5$ for $\Pi_{n,3}$. At $5$ the same four ratios are $(+,-,+,-)$. Here $6$ is a square, and the change by $\epsilon_5$ on the unramified quadratic inducing field is the tame Gauss quotient $\epsilon_{5,5}(N\sqrt{-3})=-1$ computed in the preceding comparison.

Tunnell–Saito uses the product of the two local root numbers times $\epsilon_{D,v}(-1)$. The correction at $3$ is $+,-,-$ in discriminant-parameter order $5,6,30$; at $5$ it is $+$ for all three. Both target and reference therefore have signs at $(3,5)$ respectively $(-,-),(-,+),(+,-)$. The real sign is positive and all good signs are positive. All four individual global root numbers are positive in these weights. This holds at weight two by the three certified rank-zero centers and the original exact even analytic order, and it persists since every old local representation in unitary normalization stays fixed for $6\mid n$ and the archimedean sign $(-1)^{n+1}$ stays the same. Equivalently at the bad rational uniformizers the change in the unitary CM quotient is trivial, as checked in the preceding note. The product formula now determines the remaining signs at $2$ as $+,-,-$. This proves the middle column of (1) for both characters in each row. Every ramified place of $B_D$ is nonsplit in $F_D$, giving a rational embedding of the indicated real quadratic field.

At $2,3,5$ whenever $F_{D,v}$ is a field, its multiplicative group is compact modulo rational scalars. The actual local projection on the Jacquet–Langlands model is normalized Haar integration of the inverse desired eigencharacter on this quotient. The sign computation and multiplicity one give a line, at split and division places of the quaternion algebra alike. The explicit $2$-adic six-vertex line and the $3$- and $5$-adic markings for $D=5$ were given in the preceding note. These are fixed old projections for all the weights. On a selected unit vector the unnormalized local Hermitian toric integral is the quotient volume, independent of the character.

The one old place where the quadratic *torus* splits is $D=6,\ v=5$. Here $B_6$ is split as well. Use its split diagonal torus and the Kirillov model of the original supercuspidal $\Pi_{n,5}$ with a fixed additive character of conductor $\mathbf Z_5$. Write $\theta$ for the local torus character in the coordinate $x=t_1/t_2$. In this model take the vector
$$
                  u_\theta(x)=\mathbf1_{\mathbf Z_5^\times}(x)
                                              \theta(x)^{-1}.
$$
The normalized diagonal matrix coefficient is $\theta(t)^{-1}$ on units and zero off units, by disjoint supports and the Kirillov inner product $d^\times x$. Its local integral is $\operatorname{vol}(\mathbf Z_5^\times)$ for both characters, including the ramified reference. This shell-line choice admits an explicit rational finite Hecke projector. The average of $n(b)=\left(\begin{smallmatrix}1&b\\0&1\end{smallmatrix}\right)$ over $b\in\mathbf Z_5$, minus its average over $b\in5^{-1}\mathbf Z_5$, multiplies a Kirillov vector by $\mathbf1_{v(x)=0}$. Follow this by the $\theta^{-1}$-line projector on the compact diagonal units. The two averages commute in the indicated difference. Their combined image is exactly the displayed line and they are rational correspondences on sufficiently deep level since $\theta$ has values $\pm1$. Averaging an entire split torus to produce a vector would not yield this construction.

All standard $L$-factors at old places are one for the four supercuspidal twists. At good places take the original spherical vector and integral torus embedding. At infinity the same real sign and the same lowest weight vector adapted to the axis give the same positive archimedean normalized local integral for each of the two markings. Applying [Waldspurger's general bilinear formula, §2, equation (2.1)](https://arxiv.org/pdf/1408.1733#page=13) therefore gives $\mathscr R_D$ as the ratio of the two Hermitian periods divided by their respective Petersson norms, directly for each $D$. For $D=6$ the common local volume at the split old place is the unit-shell volume just calculated. There is no comparison of Petersson norms between different inner forms in this step. The even-character cusp formulas follow from $S_{M_a}=M_a^{n+1/2}i^{n+1}n!L_a/(2\pi)^{n+1}$ and the four exact positive fundamental discriminants.

## Rational cycles and their orientation

Use one sufficiently small common finite level on the indefinite curve of $B_D$ fixing the two finite test vectors; outside the old primes retain the spherical conditions, allowing an auxiliary neat cover followed by the original projector. At compact old tori choose open subgroups invariant under conjugation by their compact images modulo center. This can be done by taking the core inside a compact open subgroup containing the required stabilizers or by intersecting the finitely many conjugates of a sufficiently small open subgroup. At the split old place the unipotent and diagonal unit averages just used are treated as finite Hecke operators between finite levels. Compression back to the common level fixes the two specified lines.

The rational coefficient system of weight $2n$ and trivial central action can be formed from the trace-zero quaternion space $B_D^0$. Take harmonic symmetric tensors of degree $n$ with respect to its reduced-norm quadratic form; these form the rational inner-form realization of $\operatorname{Sym}^{2n}\det^{-n}$. This follows over a splitting field by the three-dimensional adjoint representation and the trace-free symmetric-power decomposition. In particular a split rational two-dimensional standard module for $B_D^\times$ is not required. The harmonic part of $(\sqrt D)^{\otimes n}$ is a nonzero rational parallel vector on the fixed geodesic. Its highest component is nonzero since a power of a linear form is not divisible by the nondegenerate quadratic form in three variables. This is the same norm-form line that gives $Q(z,1)^n$ in the holomorphic evaluation, with a common scalar for both characters.

Each of the two adelic toric cycles is a rational combination of closed oriented real geodesics with this coefficient vector, up to a common nonzero scalar for both readings in the same field and weight. Indeed the finite torus units act through their specified finite quadratic characters in both cases. At the split old place only unit invariance is needed for the finite class decomposition. Represent the finite ideles by narrow ideal classes and unit translates on the common finite cover. The remaining positive real quotient is a circle, with the integral on it represented by an oriented segment for an appropriate power of a fixed totally positive unit. Finite stabilizer multiplicities and character weights are rational. To use the same cover one can subdivide both cycles with the same subgroup of the finite units; the geometric multiplicities then compensate the choice of segment. The change from Haar on the real axis to the holomorphic differential times $Q^n$ depends on the chosen embedding and weight, and is common to both markings. For $D=5$ the narrow class number is one. The other two fields may be kept as full finite class sums.

Both rational homology functionals have the **same complex-conjugation sign**. In the adelic description use the upper and lower half-planes. On the real axis in diagonal coordinates, $z_0=iy$ is taken to $\bar z_0$ by the torus component $(-1,1)$. This component commutes with the positive real one-parameter group, so it preserves the orientation of its parameter and the coefficient vector fixed by conjugation by the torus. On the full torus cycle the change of variable by this infinite component multiplies its character by $-1$ for both markings. There is no requirement that a norm-negative global unit exist: if the two components lie on different narrow-class segments they both belong to the adelic sum. The rational Betti realization $\operatorname{Sym}^{2n}\det^{-n}$ can be used on both components; an algebraic Tate orientation convention contributes the same sign, and $n$ is even. Finite rational Hecke operators commute with this Betti involution.

On the rational cohomology of the compact Shimura curve isolate the eigensystem of $f_{2n}$ away from the level. These Hecke traces are rational, up to the rational determinant normalization of this coefficient system. Jacquet–Langlands, multiplicity one, and the Eichler–Shimura decomposition then identify the complex isotypical component with the finite invariant vectors times the two archimedean cohomology lines. Complex conjugation interchanges the holomorphic and antiholomorphic lines. After one of the above rational old projectors, the finite invariant space is one-dimensional by construction, so either Betti sign gives a one-dimensional rational eigenspace. Equivalently take the simultaneous kernels of the rational Hecke eigen-equations and of the rational projector and involution equations before complexification. This also explains why possible fields of definition of individual matrix models at $3$ do not introduce a different coefficient field at each weight. A general reference for quaternionic Eichler–Shimura cohomology and its Hecke action is [Greenberg–Voight, Computing systems of Hecke eigenvalues associated to Hilbert modular forms, §§2–3](https://arxiv.org/abs/0904.3908).

## A fixed rational transfer between the two old lines

Call the reference projector $P_R$ and the target projector $P_T$, with spherical conditions already imposed. Choose a product of local translates $g$ at the old places with
$$
                         A=P_T R(g)P_R\ne0
$$
on the original local types. Such a translate exists: the translates of any nonzero vector span the irreducible local representation, and a nonzero line projector cannot annihilate their whole span. Choose the translates once; the local representations, both projectors and all the relevant invariant lattices are fixed in these weights. At any place where the lines agree use the identity. Normalized finite averages and rational Hecke translation make $A$ and its adjoint $A^*=P_R R(g^{-1})P_T$ rational correspondences, inserting level idempotents if necessary. The compact toric and split-shell projections were chosen self-adjoint.

On the reference line $A^*A$ acts by a positive scalar $\lambda_D$. This scalar is independent of $n$ by the local description; it is the product of the fixed squared overlap coefficients. The scalar is rational: apply the same operator in weight two to the one-dimensional signed rational projected eigenspace just constructed. It is nonzero there since the chosen local overlap is nonzero. No assertion that a complex vector of norm one is integral at every finite place is needed. For $D=5$ one can take the dyadic translate that takes one of the reference sphere vertices to the center. In the unit reference vector each of the six vertices has amplitude of absolute value $1/\sqrt6$; the center projection selects precisely that vertex. Its local squared coefficient in $\lambda_5$ is $1/6$ and the common local factor at $5$ is one.

Take a holomorphic form with the reference finite vector and apply $A$ for the target vector. Their Petersson norms are in the ratio $\lambda_D$. Pulling the target cycle back by $A^*$ and comparing it with the reference cycle on the common signed rational eigenspace now defines $r_D(n)\in\mathbf Q$ whenever the reference period is nonzero. Concretely their two rational linear functionals on a rational line are proportional by a rational number, and their holomorphic readings give that same proportionality. The comparison of the real integral with these rational cycles has the same scalar on both sides. This proves (2), including zero for a vanishing target. A different fixed translate may change $\lambda_D$ and the signed readings, but their Hermitian quotient remains the one in (1).

Two different geometric readings therefore also recover a single complex central ratio to the first power up to its real orientation. For example
$$
       (r_5(n)r_6(n))^2=\lambda_5\lambda_6(L_1/L_{30})^2,
       \qquad
       L_1/L_{30}=120^{n+1/2}S_1/S_{120}.
$$
These statements give absolute-value identities without assuming coherent choices of signs as the weight varies. The original quadratic character and all of its three fixed comparisons have stayed in the same set throughout.

## Ordinary divisibility of each signed coordinate

At every sufficiently large split prime of $\mathbf Q(\sqrt{-3})$ with $a_p(E_{225})\ne-1$, discard also the finitely many prime divisors of the three rational overlap scalars. For $n=(p-1)p^m$ the three curves attached to $L_5,L_6,L_{30}$ have unit ordinary central Katz readings by the exact rank-zero calibrations of the preceding note. The factorial, period and Euler comparison made there applies unchanged to each permutation of those factors. Thus the three denominators are nonzero and
$$
  2v_p(r_D(n))=v_p(A_{225}(n))\ \ge\
       2(m+1)+\log_p\#\Sha(E_{225}/\mathbf Q)[p^{m+1}]
        \qquad(D=5,6,30).                                           \tag{3}
$$
In particular the valuation of a nonzero signed coordinate is exactly half the native one. A value of valuation $m+1$ gives trivial usual primary group, and for fixed $p$ eventual growth $m+O_p(1)$ is equivalent to finiteness of that group. The proof uses the original determinant and ordinary mixed-height result; it uses no conjectural leading coefficient.

At these study primes the three splitting signs of $F_5,F_6,F_{30}$ have product $+1$. At an inert one the norm polynomial is nonzero on every primitive column modulo $p$, and at a split one it has two residual zero lines. Consequently a prime with two inert markings supplies two full primitive-column norm tests and a third with its two actual zero lines, all calibrated to the same ordinary valuation (3). The three signed readings still share the original $A_{225}$ as their common unknown. The sign and transfer comparison does not force any one of them to have its smallest possible valuation for infinitely many primes.