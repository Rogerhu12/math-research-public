# Two derivative traces and two conductor sums for the original valuation test

Use $W=W_p$ and the notation of the positive-weight note; normalize $W=t+O(t^2)$. For any rational function $\widehat W$ with $\widehat W-W\in t^{4e+1}\mathbb Z_p[[t]]$, put $C_k=\sum_{P\in E[\pi]}D^k(\widehat W^kg)(P)$ for $k=2,3$, assuming its values are regular there. Then
$$
 v_{\mathfrak p}D^{p-2}S(O)<4\quad\Longleftrightarrow\quad v_{\mathfrak p}(9C_2+4C_3)<5.
$$

The positive-weight calculation also applies to $j=3$ for $p>7$. Put $Y_j=p^{-1}\sum_{P\ne O}W(P)^jD^jg(P)$. Then $Y_j=u_j\mathcal M(j)$ for $j=1,2,3$ with $u_j=b^j\tau_j W(T)^j/p$. The unramified units satisfy $u_j\equiv(-1)^{j+1}j!\bmod p$ by the leading Gauss coefficient $e/(e-j)!$, Wilson's theorem and $p/(\zeta_p-1)^e\equiv-1$.

For $0\le j\le k$ let $L_{k,j}=\binom{k}{j}D^{k-j}(W^k)/W^j$. This germ is integral since $W/t$ is an integral unit and $D$ preserves the integral ring and lowers order by at most one. As $W([u]Z)=uW(Z)$ for $u\in\mu_e$, the invariant differential gives $L_{k,j}([u]Z)=L_{k,j}(Z)$. Hence $L_{k,j}(T)$ is in $\mathbb Z_p$, constant across all nonzero kernel points, and reduces modulo $p$ to $\binom{k}{j}k!/j!$, its value at $O$. The contribution for $j=0$ vanishes by $\sum_{P\ne O} g(P)=0$ (the original additive norm and $g(O)=0$). The difference $(\widehat W^k-W^k)g$ is in $t^{4e+k+6}\mathbb Z_p[[t]]$. After $k$ derivatives it is in $t^{4e+6}\mathbb Z_p[[t]]$; its trace is rational locally and is therefore in $p^5\mathbb Z_p$. Both derivatives vanish at $O$. Leibniz's formula gives
$$
 \frac{C_k}{p}\equiv\sum_{j=1}^k L_{k,j}(T)u_j\mathcal M(j)\pmod{p^4}.
$$

Write $\alpha=p^2A_2/2$ and $\beta=p^3A_3/6$. For the original rank-two branch, $\mathcal M(j)\equiv j^2\alpha+j^3\beta\bmod p^4$ for $1\le j\le3$. If $v_p\mathcal M(1)\ge3$ all three moments have valuation at least three, so the unit residues give
$$
 \frac{C_k}{p k!}\equiv\sum_{j=1}^k(-1)^{j+1}\binom{k}{j}\mathcal M(j)\pmod{p^4}.
$$
At $k=2$ the right side is $-2\alpha-6\beta$ and at $k=3$ it is $6\beta$. Hence $(9C_2+4C_3)/p\equiv-36(\alpha-\beta)\bmod p^4$, with $\alpha-\beta\equiv\mathcal M(-1)$. If $v_p\mathcal M(1)=2$, the same substitutions modulo $p^3$ give that same right side to this precision, of valuation two. R1142 proves the threshold equivalence.

## Polar support at the original conductor

Let $D_0(z)$ be the squarefree reduced denominator of $g\in\mathbb Q(z)$ in $z=17/y^2$, of degree $d>2$. Its roots are the old conductor orbits, $D_0(0)D_0(1)\ne0$, and the quotient by $\mu_6$ is unramified there. Put $N=\lceil4h/d\rceil$ and take the polynomial $Q_p$ consisting of the terms of degrees less than $4h$ in $D_0^N P_p$, where $P_p$ is the complete four-block angular polynomial of the positive-weight note. In degrees $4h,\ldots,Nd-1$ use zero coefficients. Then
$$
 \widehat W=t\,Q_p(z)/D_0(z)^N
$$
has the required integral jet at every allowed prime (exclude the finitely many denominator primes of $D_0$ and of $D_0(0)^{-1}$). At the poles of $z$, the nonzero two-torsion, $\deg Q_p\le Nd-1$ yields $\widehat W=O(t/z)$, regular and zero since $t,z$ have pole orders one and two. At the points $x=0$, $z=1$ and $t=0$, so it is regular there as well. Its only poles are at the original conductor denominator and have order at most $N$. The rational functions $F_k=\widehat W^k g$ have maximum pole order $kN+1\le3N+1<p$ for large $p$ because $3N+1=2(p-1)/d+O(1)$.

For the normalized partial fractions of the fixed-support note, write $u_{B,j}(F)$ for the Abelian principal coefficient of $(z_{\rm Ab}-B)^{-j}$; here $B$ runs over original conductor points. They are integral at $\mathfrak p$ since the pole orders are below $p$. The isogeny trace of $D^kF$ at $O$ is $\sum_{B,j}\pi^{j+k}u_{B,j}(F)D^kZ_j(-\pi B)$ by the distribution relation. The constant column disappears under differentiation. The normalized derivatives are integral at the fixed prime-to-$p$ torsion values. As $D Z_j=-jZ_{j+1}$, modulo $\mathfrak p^5$ one obtains precisely
$$
 9C_2+4C_3\equiv18\pi^3\sum_Bu_{B,1}(F_2)Z_3(-\pi B)
 +\pi^4\left(54\sum_Bu_{B,2}(F_2)Z_4(-\pi B)
     -24\sum_Bu_{B,1}(F_3)Z_4(-\pi B)\right).
$$
Only the original finite conductor action is needed to freeze the arguments $-\pi B$ on a ray. The coefficients of $\widehat W$ still involve $p$, including the three higher angular blocks. Fixed polar support and the two displayed scalar sums do not supply a favorable horizontal height estimate.

## Sources

- [Two positive weights and the four blocks of the positive tame coordinate](2026-12-05-positive-mellin-weights-and-four-tame-blocks.md), for the positive Fourier projection, the unit residues and the full angular polynomial.
- [Fixed polar support for one window of original Hecke traces](2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md), for the normalized poles and the isogeny distribution.
- [R1139, One fixed rational elliptic unit has the original CLS derivative](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), for the original function, its conductor divisor and its symmetry.
- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for the original unit Mellin branch and rank-two cancellation.
