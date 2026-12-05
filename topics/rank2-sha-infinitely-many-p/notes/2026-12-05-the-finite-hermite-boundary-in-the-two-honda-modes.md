# The finite Hermite boundary in the two Honda modes

Use $p=6h+1$, $e=p-1$, $\pi\bar\pi=p$, $z=17/y^2$, $t=-x/y$, and $g$ as in [the four-sample test](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). Write $\Phi=(1-z)^{-2/3}$, $\beta_j=(2/3)_j/j!$, $B_j=\beta_j/(6j+1)$, and $B=\sum_{j\ge0}B_jz^j$. From [the strict $p$-typical coordinate](2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md) take $X$, $Y=(1-z)^{1/3}X/t$ and $U=\bar\pi\,17^{-h}$, so $B=Y+(U/p)z^hY^p$ through degree $4h$. Let $\Psi=z^h+\pi A$ be the Eisenstein polynomial of the nonzero connected points modulo $\mu_6$, with $\deg A<h$. The first lift from [the two Hermite centres](2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md) gives $A\equiv17^h B_{<h}\bmod\pi$.

Put $C=g\Phi Y^2$, $B^\circ=B-B_hz^h$ and $u_0=\beta_h/\bar\pi$, a unit; $\beta_h\equiv\bar\pi17^{-h}\bmod\pi$. With the two genuine derivative traces $C_k^X=\sum_{P\in E[\pi]}D_\varpi^k(X^kg)(P)$ one has
$$
 9C_2^X+4C_3^X\equiv18\pi^3u_0^{-3}\mathcal T\pmod{\pi^5},\qquad
 \mathcal T=[z^{4h}]C\left(z^h+\pi17^h(4Y/3-3B^\circ)\right).
 \tag{1}
$$
This restores the full finite Hermite boundary before removing the first torsion layer.

## The analytic quotient through its first lift

Let $v_s$ denote the Gauss valuation on the disk $v_p(z)\ge s=1/(8h)$, after a finite scalar extension to realize the radius. All $\beta_j$ are $p$-integral since $\beta_j=(-1)^j\binom{-2/3}{j}$. The term $j=h$ is the unique minimum of $v_p(B_j)+js$, with value $-7/8$. Indeed $\beta_h$ is a unit, since the first possible numerator divisible by $p$ occurs at $j=4h+1$. For another $j$ with $v_p(6j+1)=1$ the index is at least $7h+1$. If $v_p(6j+1)=a\ge2$, then $j/h\ge(p^a-1)/(p-1)$, whose eighth part minus $a$ is positive for sufficiently large $p$. The terms with denominator a unit have nonnegative valuation. The series converges on this closed disk. It has Weierstrass degree $h$, and vanishes at all $h$ distinct $z(T)$ since $w=t(1-z)^{-1/3}B$ is the elliptic logarithm and $T\ne O$ is in the connected kernel. Hence
$$
 S=\pi B/\Psi
$$
is an analytic unit on the disk and $v_s(S)=0$: the numerator and the monic Eisenstein denominator both have Gauss valuation $1/8$. The inverse also has Gauss valuation zero. Therefore their rational $p$-adic coefficients through degree $7h$ are integral, as the lower bound $-7/8$ rounds to zero.

The equality $\Psi S=\pi B$ gives
$$
 S_r=\pi B_{h+r}-\pi\sum_{j<h} A_j S_{h+r-j}\qquad(r\ge0).
$$
For $0\le r\le6h$ every $S$ coefficient on the right is integral. Before degree $7h+1$, only $B_h$ can have a $p$ denominator. Thus $S_0\equiv u_0\bmod\pi$ and $S_r\equiv0\bmod\pi$ for $1\le r\le6h$. For $0\le r\le3h$ the sum on the right involves only positive indices at most $4h$, hence contributes zero modulo $\pi^2$. We obtain the finite lift
$$
 S\equiv u_0+\pi\sum_{r=1}^{3h}B_{h+r}z^r
 \pmod{(\pi^2,z^{3h+1})}.
 \tag{2}
$$
The constant $u_0$ reduces to $17^{-h}$: the coefficient of $t^{p-1}dt$ in the invariant differential supplies the Hasse invariant $\bar\pi\bmod\pi$, also equal to $17^h\binom{3h}{h}\equiv17^h\beta_h$ on this curve. Alternatively compare the constant of $(\pi B/\Psi)^{-1}$, namely $\Psi(0)/\pi=A(0)\equiv17^h$.

## The positive-direction Hermite quotients

We use the punctured-kernel finite part formula at $O$ from [the original coefficient kernel at the origin](2026-12-05-the-original-fourth-digit-as-one-origin-coefficient-kernel.md). With $R_2=z C/17$ and $R_3=-zgY^3/17$, take $d=(k+1)h$ and let $T_k$ be the degree-$<d$ remainder of $z^{d-1}R_k$ modulo $\Psi^{k+1}$. Write $Q_k$ for the integral distinguished quotient, so $T_k=z^{d-1}R_k-\Psi^{k+1}Q_k$. The finite part formula reads
$$
 C_2^X\equiv-34[z^{3h}]B^{-3}T_2,\qquad
 C_3^X\equiv102[z^{4h}]\Phi B^{-4}T_3\pmod{\pi^5}.
$$
Since both $R_k$ start in degree two, the $z^{d-1}R_k$ terms contribute zero. Thus the first expression is $34\pi^3[z^{3h}]S^{-3}Q_2$ and the second one is $-102\pi^4[z^{4h}]\Phi S^{-4}Q_3$. These are finite coefficient identities in the positive power series ring.

For $K=k+1$ the quotient calculation gives
$$
 Q_k\equiv R_k/z-K\pi[z^{\ge0}]\big(z^{-h}A R_k/z\big)\pmod{\pi^2}.
 \tag{3}
$$
The expressions are integral power series. To check (3), multiply its right side by $\Psi^K\equiv z^d+K\pi z^{d-h}A\bmod\pi^2$. The difference from $z^{d-1}R_k$ has degree $<d$ modulo $\pi^2$, as only the negative-degree truncation in (3) remains after cancellation. Uniqueness of the distinguished remainder and quotient (also over the ring modulo $\pi^2$) proves the formula; in particular $Q_3\equiv R_3/z\bmod\pi$.

Now (2) gives $S^{-3}\equiv u_0^{-3}(1-3\pi u_0^{-1}\sum_{r=1}^{3h}B_{h+r}z^r)$ in the needed precision. The nonconstant part produces the contribution from indices $>h$ of $B$ in $[z^{4h}]B C$. The second term of (3) produces the indices $<h$ because $A\equiv17^h B_{<h}$ and $[z^{3h}][z^{\ge0}](z^{-h}A C)=[z^{4h}]AC$. Since $u_0^{-1}\equiv17^h$, the combined correction is exactly $-3\pi17^h[z^{4h}]B^\circ C$. In the third derivative, $S^{-4}\equiv17^{4h}$ throughout degrees $\le4h$ by the first reduction above. Together this gives (1). No expansion of an unbounded negative Laurent tail against $B^{-3}$ or $B^{-4}$ is used.

## Comparison with the two modes

Put $q_0=\beta_h/U\equiv1\bmod\pi$. The full right factor of (1) and $B=Y+(U/p)z^hY^p$ give
$$
 \mathcal T=[z^{3h}]g\Phi Y^2(1+3q_0-3Y^p)
 -\frac{5\pi17^h}{3}[z^{4h}]g\Phi Y^3 .
$$
With $v=t(1-z)^{-1/3}$ one has $v^6=z/17$, $X=vY$, $dw=\Phi(z)dv$. A formal residue therefore gives
$$
 I_m=[X^{me}]g(w(X))\,dw/dX=17^{mh}[z^{mh}]g\Phi Y^{-me-1}.
$$
Because $Y(0)=1$ and $4h<p$, $Y^p\equiv1$ modulo $(p,z^{4h+1})$. In this finite ring lifted modulo $p^2$, one consequently has $1+3q_0-3Y^p\equiv (3q_0-2)(Y^p)^{-3}$. The full result is
$$
 \mathcal T\equiv17^{-3h}\left((3q_0-2)I_3-\frac{5\pi}{3}I_4\right)\pmod{\pi^2}.
$$
The factor $3q_0-2\equiv1\bmod\pi$ can be omitted from the **threshold**: for unit $I_3$ both expressions are units, and for $I_3\in\pi\mathbb Z_p$ their difference is in $\pi^2$. The independent proof via the four actual Mellin moments gives the same test.