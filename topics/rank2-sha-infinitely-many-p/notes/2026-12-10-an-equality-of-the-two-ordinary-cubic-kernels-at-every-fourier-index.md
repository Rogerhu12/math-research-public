# An equality of the two ordinary cubic kernels at every Fourier index

Let $f=f_{144}$, $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\xi=\psi_{225}/\psi_{144}$ as in [the ordinary cubic diagonal](2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Keep its three-cycle study primes, geometric Artin convention and ordinary CM place $\mathfrak p$. Write $u=1+p$. In the CM family parameter $T=(1+S)/u-1$, weight one is $T=0$. Denote the two normalized cubic families at $1+T=A$ by $g_+(A),g_-(A)$, with tame ideal characters $\xi,\xi^{-1}$ respectively. Their coefficient of $q$ is one. We use the same branch of Hsieh's square-root weight character and the same generator of the congruence ideal of $f$ in both calculations. The product of the three fixed branch characters is unchanged: the two finite cubic characters are trivial on rational ideles, and at $p$ their refinements differ only by the two unramified roots.

## The conjugation of ideals inside the input subject to $p$-depletion

For $p\nmid m$ put $e(m)=\log_p(m)/\log_p u$. For an integral ideal $\mathfrak a$ prime to $\mathfrak p$, write
$$
 l(\mathfrak a)=-\ell(\sigma_{\mathfrak a}),
$$
where $\ell$ is Castella (3.1) and $\sigma_{\mathfrak a}$ is geometric Frobenius. Since $K$ has class number one, for $\mathfrak a=(a)$ this is $\log_p(a)/\log_p u$ in the marked embedding, with roots of unity killed. Indeed a principal idele represents the identity, and the uniformizer factors away from $\mathfrak p$ are identified by reciprocity with the inverse of the local $\mathfrak p$-unit part of the generator. The chosen map sends $\mathrm{rec}_{\mathfrak p}(u)$ to one. Thus, for ideals of norm $m$ prime to $p$, one has $l(\mathfrak a)+l(\overline{\mathfrak a})=e(m)$.

Write $a_m(G)$ for the $m$-th coefficient. The exact CM family formula (3.7) in [Castella, §3.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=12) now gives
$$
 a_m\big(g_-(A^{-1})\big)
       =A^{-e(m)}a_m\big(g_+(A)\big),\qquad p\nmid m.                \tag{1}
$$
Indeed the input in $g_-$ is the sum of $\xi^{-1}(\mathfrak a) A^{-l(\mathfrak a)}$. Replacing $\mathfrak a$ by $\bar{\mathfrak a}$ changes $\xi^{-1}$ to $\xi$. It preserves the prime-to-conductor condition since the tame conductor of $\xi$ is supported at the inert primes $2,5$ and all the ideals being summed are prime to $p$. Formula (1) holds also when there are no admissible ideals of norm $m$. Powers with exponent in $\mathbf Z_p$ are the ordinary integral binomial series in $A-1$.

Put $A=1+Z$. The two slices of Castella's centered weights $X=W_1,Y=W_2$ are as follows:
$$
 \begin{array}{c|cc}
       &1+T_1&1+T_2\\ \hline
 ++,\ (X,Y)=(Z,0)& A&A\\
 +-,\ (X,Y)=(0,Z)& A&A^{-1}.
 \end{array}
$$
The first family is literally the same $g_+(A)$ on both slices. Let $D_{++}(m)$ and $D_{+-}(m)$ be the two specializations of the complete coefficient multiplier in Hsieh's twisting operator immediately before Lemma 3.4 of §3.6. In his notation $H=g^\star\cdot (h^\star|[\Theta])$, these are the values of $\Theta(m)$ on the respective slices. On an integer $m$ prime to $p$ the ratio is
$$
                D_{++}(m)/D_{+-}(m)=A^{-e(m)}.                       \tag{2}
$$
To see this directly, a weight variable $S_i$ evaluates $[\langle m\rangle]$ at $(1+S_i)^{e(m)}$ in the definition of $\Theta$. Its exponent is $-1/2$ in each of the last two slots, while the first slot is fixed at $f$. Between the two slices the ratio of $1+S_2$ is $A^2$. All other factors of $D$, including its finite Teichmüller character, agree. Moreover $D_{+-}(m)$ is independent of $A$, since $(1+S_1)(1+S_2)=u^2$ on the mixed slice.

In [Hsieh, §3.6 and Definition 3.5](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf#page=29) the sum over the second Fourier index $m$ in (3.5) is subject to $p\nmid m$. Thus (1) and (2) give identical summands for every index, with the same first factor $V_{81}g_+(A)$. In particular
$$
                  H_{++}(Z,0)=H_{+-}(0,Z)                            \tag{3}
$$
as formal Fourier expansions. The subsequent operation in (3.8) is the same multiple of $U_{10}$ on both sides. Its multiplier depends only on the fixed first family and its weight, since $\Sigma_{f,0}^{(\mathrm{IIb})}$ is empty. The ordinary projector, the trace from tame level $24300$ to $243$, the $f$-idempotent and the congruence generator in Definition 3.5 also coincide. Consequently
$$
                \mathcal L_{++}(Z,0)=\mathcal L_{+-}(0,Z)             \tag{4}
$$
with these coherent Hsieh choices. This fixes the constant $b_p$ in [the transverse Beilinson–Kato line, (5)](2026-12-10-the-transverse-diagonal-class-on-the-fixed-beilinson-kato-line-of-the-coefficient-144-curve.md) to $+1$. Each of the local regulators still has the period belonging to its own refinement.

## Two coefficients after the actual $U_{10}$

For a fixed prime-to-$p$ integer $m$ put $c_p(m)=D_{+-}(m)$, the full multiplier on the second Fourier coefficient before multiplication. It is nonzero and independent of $Z$. In the normalization $\Theta(m)=\psi_{1,(p)}\omega^{-a-1}(m)\langle m\rangle_{I_1}^{1/2}\langle m\rangle_{I_2}^{-1/2}\langle m\rangle_{I_3}^{-1/2}$, the marked square root at the origin has $a=-1$: the three $p$-parts of the branch characters are $1,\omega^{-1},\omega^{-1}$, as their classical characters at weights $(2,1,1)$ have trivial $p$-part. The group-like factors have product one on this slice. Thus $c_p(m)=1$ for that normalization. Ignore only the single nonzero overall weight-two scalar multiplying $U_{10}$ in (3.8); it can be restored in both formulas below. For the coefficient of $q^n$ in $U_{10}H$, the input indices satisfy $81i+m=10n$. At $n=9$ and $n=13$ the only possibilities are respectively $(i,m)=(1,9),(1,49)$. Suppose $p>13$.

The prime above $3$ is ramified and the unique ideal of norm $9$ is $(3)$. Its cubic character is one. Since $a_1(g_+(A))=1$, the mixed input at $q^9$ is exactly $c_p(9)A^{-e(3)}$, giving
$$
            [q^9]\,\partial_Z U_{10}H\big|_{Z=0}
                =-c_p(9)\frac{\log_p 3}{\log_p(1+p)}\ne0.             \tag{5}
$$

At $7$ write $(7)=\mathfrak l\bar{\mathfrak l}$, $\mathfrak l=(\lambda)$. As $10\equiv3\bmod7$ is not a cube and $\mu_3\subset\mathbf F_7$, $\xi(\mathfrak l)$ is a primitive cube root. Put $t=\xi^{-1}(\mathfrak l)$. The three ideals of norm $49$ give
$$
 [q^{13}]\, U_{10}H
   = c_p(49)\big(t^2 A^{-2l(\mathfrak l)}
          + A^{-e(7)} + t^{-2} A^{-2l(\bar{\mathfrak l})}\big).
$$
At $Z=0$ this coefficient is zero. In its derivative the coefficients of $l(\mathfrak l)$ and $l(\bar{\mathfrak l})$ are opposite, since $2t^2+1=-(2t^{-2}+1)=\pm\delta$. In particular the exact derivative is
$$
 [q^{13}]\,\partial_Z U_{10}H\big|_{Z=0}
   =-c_p(49)(2t^2+1)
                   \frac{\log_p(\lambda/\bar\lambda)}{\log_p(1+p)}
          \ne0.                                                       \tag{6}
$$
The ratio is a $p$-adic unit and its two prime ideal valuations above $7$ are opposite and nonzero. A $p$-adic unit in the kernel of the logarithm in a finite extension is a root of unity, which excludes this ratio. This coefficient also survives depletion of indices divisible by $2,3,5,p$ for the indicated primes. The first coefficient in (5) is removed by $3$-depletion.

Equations (3) and (4) identify the two ordinary constructions at every index, including the common projections. Equations (5) and (6) identify nonzero coefficients before ordinary projection and tame trace. Deciding whether the fixed $f_{144}$ functional after those operations detects the derivative for infinitely many $p$ remains the nonvanishing condition in (6) of the transverse Beilinson–Kato calculation. The supersingular physical rows at inert study primes have a different local study-prime construction.