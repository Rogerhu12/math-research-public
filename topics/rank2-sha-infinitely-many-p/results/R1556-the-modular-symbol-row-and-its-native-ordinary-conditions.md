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
