# An integral cyclotomic quotient on the full tame Gaussian circle of order p

**已证明。** 在同一普通研究素与双惰辅助素上，若 $p\parallel q+1$，原高斯临界 Katz 测度 $F_{1,q}$ 在整个整群环上恰有一个一次因子，余因子是单位。这个一次因子也整除带原 $137$ 二次角色的 $F_{137,q}$。所得整商在每个非平凡角的中心取值，等于两条真正的 cyclotomic 导数之比，分母是单位。对任意 $p^a\parallel q+1$，各角参考测度的 cyclotomic Weierstrass 次数均恰为 $p^{a-1}$。这给出同一 Gaussian CM 型的横向读数，目标整商的首个非零角矩仍待证明。

Let $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{-7})$, and use the split ordinary study primes $p>137$ of the [full double-inert ray](R1082-a-split-ordinary-study-prime-and-the-complete-heegner-derivative-at-a-double-inert-ring-prime.md). In particular $p$ splits in both fields and $(137/p)=-1$. Let $q$ be a prime inert in both fields, prime to the fixed conductors, and write $p^a\parallel q+1$. The genuine selections imposing the reference Kummer conditions and prescribing the Gaussian study prime to split can be retained. The estimates below require only the stated local conditions on $q$. Put $G=C_{p^a}=\langle Z\rangle$ for the full Gaussian tame $p$-quotient at $q$, $N=\sum_{g\in G}g$, $R=R_0[G]$, where $R_0$ is the completed maximal unramified integer ring at $p$. The cyclotomic Galois group over $I$ has its arithmetic cyclotomic coordinate in $1+p\mathbf Z_p$. Send the generator with coordinate $1+p$ to $1+W$. This convention fixes the sign of the exponent in the formula below.

## The actual imprimitive Euler factor

For $D=1,137$ let $B_D(W)\in R_0[[W]]$ be the critical Gaussian Katz measure of the actual conductor $\mathfrak f_D$ of $E_D$. Keep the same CM frame at conductor $\mathfrak f_D(q)$ and project its measure to the product of $G$ and the cyclotomic group to get $F_{D,q}(Z,W)\in R[[W]]$. The fields with these two groups are disjoint, since the first is totally ramified at $q$ and the second unramified there. Use the critical measure $\mu_{\mathfrak p^*}(-;\psi_{D,\mathfrak p^*})$ in the notation of Agboola–Howard, with the twist of the group-like elements as in (2.4). This specifies both the embedding and the character. The maps take honest group-ring images of the measure. In particular the $G$-augmentation sums the entire circle with its original multiplicities. In the arithmetic Frobenius convention the exact norm relation is
$$
F_{D,q}(1,W)=E_q(W)B_D(W),\qquad
E_q(W)=1+q^{-1}(1+W)^{-b_q},\qquad
b_q=\frac{\log_p(q^2)}{\log_p(1+p)}.
\tag{1}
$$
Indeed the single Gaussian prime $(q)$ contributes the tame Euler element $1-[{\rm Fr}_{(q)}]^{-1}$ before twist. This follows either by deleting this Euler factor in Katz interpolation at finite cyclotomic characters with unchanged CM periods, or from the Robert-unit norm and the compatible semilocal reciprocity map. In the second argument one can use the fixed smoothing ideal $(11)$ throughout: its element has augmentation $-132$ at the closed point and is an integral unit, so cancels on both sides. The character on $(q)$ is $-q$ since the primary generator is $-q$; twisting by $137$ leaves this unchanged on a rational ideal, whose norm is $q^2$. The cyclotomic projection of the arithmetic Frobenius is $\langle q^2\rangle=q^2$. These two computations give (1). For the first argument, finite cyclotomic characters of arbitrarily high conductor determine a bounded measure: a nonzero one-variable integral series has only finitely many torsion zeros. [Agboola–Howard, Theorem 2.1.1, (2.1)–(2.4), and §§2.2–2.3](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf).

The base value $B_1(0)$ is a unit at all sufficiently large allowed $p$. In the ordinary CM Néron frame the two Euler factors give $(1-u^{-1})^2$, where $u$ is the ordinary root for $E_1$. They are units by nonanomaly. The ordinary CM period is a unit for the good-reduction Néron differential. The remaining algebraic central value is fixed and nonzero, up to the fixed tame frame. For example the level-$32$ newform $\eta(4z)^2\eta(8z)^2$ has positive Mellin integral on the positive imaginary axis. Its period-normalized value is algebraic by the critical CM special-value formula (equivalently by the cusp modular symbol). This excludes only fixed finitely many rational primes. Thus $B_1(W)$ is a unit of $R_0[[W]]$. The base value $B_{137}(0)$ vanishes, since $E_{137}$ has rank at least two and a nonzero complex central value would give rank zero by the CM rank-zero theorem. For nontrivial $\eta$ on $G$ the critical values $F_{1,q}(\eta,0)$ and $F_{137,q}(\eta,0)$ both vanish. Namely the native untwisted signs of these two curves are positive. At the inert conductor-one prime $q$, a primitive angle on the residue unit quotient has normalized Gauss sum $1$ (the trace-zero line is represented by $i$, on which its odd-order character is trivial). The unramified weight-two character has unitary value $-1$ on $q$, so the sign at $q$ reverses. Fixed rational inert ideals and pairs of conjugate split ideals in the tame conductor give trivial angular product, and the Gaussian prime over $2$ has projective class of order at most two. This proves the asserted sign for every nontrivial order in $G$. In the critical interpolation the $q$ factor is primitive for all these characters.

## The cyclotomic coefficient at every depth

We have $v_p(b_q)=a-1$ since $q\equiv-1\bmod p$ and $v_p(\log_p(-q))=a$. Differentiating (1) gives the exact valuation
$$
v_p\big(F_{1,q}'(1,0)\big)=a-1,
$$
where the prime denotes the $W$ derivative. The contribution $-q^{-1}b_q B_1(0)$ has this valuation; the other contribution $(1+q^{-1})B_1'(0)$ is in $p^aR_0$.

Write $d=p^{a-1}$. At every finite angle $\eta$, including the trivial angle, the reduction of the entire specialized series $F_{1,q}(\eta,W)$ modulo the maximal ideal equals that of $E_q(W)B_1(W)$, since $\eta(Z)$ reduces to $1$. In characteristic $p$ the first nonzero term of $E_q$ occurs in degree $d$: write $-b_q=d t$ with $t\in\mathbf Z_p^\times$. Then $(1+W)^{-b_q}$ reduces to $(1+W^d)^t$ and $q^{-1}$ reduces to $-1$. The degree-$d$ coefficient of the product is therefore $-\bar t\,\overline{B_1(0)}\ne0$. This gives exact Weierstrass degree $d$ at each angle and $\mu=0$. For example, for $\eta$ of order $p^j$ and a cyclotomic character $\xi$ of order $p^k$ with $k>j+a-1$, $j\ge1$, the valuation of $F_{1,q}(\eta,\xi-1)$ is $d/\varphi(p^k)$, where $\xi-1$ denotes the value of $\xi$ on the chosen generator minus $1$. Every coefficient in degrees below $d$ lies in the maximal ideal of $R_0[\eta]$, and $d/\varphi(p^k)<1/\varphi(p^j)$. The degree-$d$ term strictly dominates all the other terms.

## Exact linear division at $p\parallel q+1$

Now take $a=1$. The derivative in $W$ at $W=0$ is a unit of $R$, since its augmentation is a unit. By the central character calculations and injectivity of all characteristic-zero evaluations of the torsion-free group ring,
$$
F_{1,q}(Z,0)=c_q N,\qquad c_q=\frac{(1+q^{-1})B_1(0)}{p}\in R_0^\times .
$$
Define
$$
W_*=(1+p)^{-1/2}-1,\qquad w_q=\frac{W_*}{p}\,N\in R .
$$
Here $v_p(W_*)=1$. The element $w_q$ is in the maximal ideal $(p,Z-1)$ and its powers converge to zero since $N^2=pN$. It evaluates to zero at every nontrivial angle and to $W_*$ at the trivial angle. Since $-q=\langle q\rangle$, $(1+W_*)^{-b_q}=-q$, exactly. Thus $E_q(W_*)=0$. Formula (1) and the critical zeros at the ramified angles give
$$
F_{1,q}(Z,w_q)=F_{137,q}(Z,w_q)=0
$$
by the same joint injectivity. Translation $W\mapsto W+w_q$ is a continuous automorphism on the complete power-series ring over $R$. Formal division now yields
$$
F_{1,q}(Z,W)=(W-w_q)U_q(Z,W),\qquad U_q\in R[[W]]^\times ,
$$
because reduction modulo the maximal ideal of $R$ has lowest degree exactly one. The same division applies to $F_{137,q}$. Therefore there exists a unique integral series $J_q\in R[[W]]$ such that
$$
F_{137,q}=F_{1,q}J_q .
$$
The generator $W-w_q$ is regular, as follows also from translation of the variable. This handles the norm component over the original nonsemisimple integer group ring without projecting by $N/p$. The coefficient $W_*/p$ in $w_q$ is integral before it multiplies $N$.

At every nontrivial angle,
$$
 F_{1,q}(\eta,W)=W U_q(\eta,W),\qquad
 J_q(\eta,0)=\frac{\partial_W F_{137,q}(\eta,0)}{\partial_W F_{1,q}(\eta,0)}.
$$
The denominator is a unit. At the augmentation, cancellation in (1) gives $J_q(1,W)=B_{137}(W)/B_1(W)$, including at $W_*$. In particular $J_q(Z,0)\in(Z-1)R$. This identifies the actual residual angular question after the common cyclotomic factor is removed. A nonzero first angular coefficient for $J_q(Z,0)$, or its comparison with the original $K$-type Heegner derivative, requires further input. The exact primitivity of the separate central factors for $7$ and $959$ on deeper rays does not supply that coefficient at $a=1$.
