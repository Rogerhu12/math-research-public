# R2076 — The shifted ordinary quotient as Abel logarithms of one actual family of CM divisors on a fixed Jacobian

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md)。以下保留全部证明正文。

# The shifted ordinary quotient as Abel logarithms of one actual family of CM divisors on a fixed Jacobian

Let $X$ be the fixed fine modular curve and $P_0$ its marked ordinary CM point on the strongly split ray of [the full Serre–Tate comparison](../notes/2026-12-11-the-entire-ordinary-quotient-on-the-serre-tate-disk-of-two-fixed-weight-two-forms-and-its-primitive-horizontal-cm-sums.md). Let $J=\operatorname{Jac}(X)$ and let $\omega_C,\omega_V$ be the regular differentials corresponding by Kodaira–Spencer to the actual two weight-two cusp forms $g_C,g_V$. These objects and the divisors used below are algebraic. At a fixed $p$ choose the same unramified Igusa frame as in that comparison. In its coordinate $t$, normalized by $t(P_0)=1$, the equality of differentials is exactly
$$
               \omega_S=g_S(P_t,\omega_{\rm Ig})\,dt/t,\qquad S=C,V .
$$
One common old rational scale for Kodaira–Spencer would cancel in all the displayed quotients.

Put $L=p-1$, $\ell(x)=\log(x^L)/\log(1+p)$ and write $\omega(x)$ for the Teichmüller character of the rational $p$-adic units. To avoid any sign ambiguity for the argument, set
$$
     U_-(T)=(1+T)(1+p)^{-1/L}-1,\qquad
     U_+(T)=(1+T)(1+p)^{1/L}-1 .
$$
These are inverse automorphisms of the bounded power series algebra since their constants are in $p\mathbf Z_p$. For $H_S$ of the full horizontal measure, define
$$
       L^J_S(T)=H_S(U_-(T))
         =\int_{\mathbf Z_p^\times}
              (1+T)^{\ell(x)}\frac{\omega(x)}{x}\,d\mu_S(x),          \tag{1}
$$
using $\omega(x)/x=(1+p)^{-\ell(x)/L}$. In particular $L^J_V$ is a unit. The original physical quotient, over the whole bounded disk, becomes
$$
       I_C(T)/I_V(T)=L^J_C(U_+(T))/L^J_V(U_+(T)).                   \tag{2}
$$

## Exact geometric interpolation

For a continuous wild weight character $\chi$ of finite order $p^b$ allow $b=0$ and the trivial character. Let
$$
       N=p^{b+1},\qquad
       \eta(a)=\omega(a)\chi(\ell(a))\quad(a\in(\mathbf Z/N)^\times).
$$
Then $\eta$ is primitive modulo $N$. At $b=0$ this uses the genuine nontrivial tame character $\omega$; for $b>0$ primitivity follows already on $1+p^b\mathbf Z_p$. For a primitive $N$th root $\zeta$ put
$$
     Z_{\eta,N}=
        \sum_{j\in(\mathbf Z/N)^\times}
           \eta(-j)^{-1}[\,P_{\zeta^j}-P_0\,]
           \quad\in J(\overline{\mathbf Q})\otimes_{\mathbf Z}
                                      \mathbf Z[\eta] .              \tag{3}
$$
The embeddings and the common old source of these conductor-$N$ points are as in the full Serre–Tate comparison. The local order condition $a\equiv b\bmod N$ on the two CM components gives precisely that conductor. Since the labels and levels are fixed, (3) is one and the same divisor class for the two differentials. Its character coefficients mean scalar multiplication in the tensor, which suffices for evaluating its logarithm.

The exact interpolation, in the common local embedding, is
$$
   L_S^J\big(\chi(1)-1\big)=
        \frac{\tau(\eta)}{N}\,
          \langle \log_J Z_{\eta,N},\omega_S\rangle,\qquad
        \tau(\eta)=\sum_{a\in(\mathbf Z/N)^\times}\eta(a)\zeta^a .    \tag{4}
$$
To prove it, take the abelian primitive based at $P_0$ in its residue disk:
$$
  J_S(t)=\langle\log_J[\,P_t-P_0\,],\omega_S\rangle
       =\int_{\mathbf Z_p} K_x(t)d\mu_S(x),\qquad
  K_x(t)=\begin{cases}(t^x-1)/x,&x\ne0,\\\log t,&x=0.\end{cases}    \tag{5}
$$
The formula follows by differentiating and checking the basepoint. It also gives the needed convergence at every torsion point of this disk. Indeed for $n\ge1$, the coefficient of $(t-1)^n$ in $K_x$ is $\binom{x-1}{n-1}/n$ for every $x\in\mathbf Z_p$, including zero. This expansion is uniformly convergent in $x$ on each closed subdisk of radius less than one. As a result (5) uses no exchange at the unit-circle boundary.

For any unit residue $a\bmod N$, Fourier averaging $\frac1N\sum_{j\bmod N}\zeta^{-aj}J_S(\zeta^j)$ in (5) selects exactly $\int_{a+N\mathbf Z_p}x^{-1}d\mu_S(x)$. At $x=0$ all kernel values are zero because $\log\zeta^j=0$; for $x\ne0$ the constant subtraction is killed by the nonzero $a$. Summing with the weight $\eta(a)$, Fourier orthogonality for the primitive character kills every nonunit $j$ and leaves precisely $\eta(-j)^{-1}\tau(\eta)$ at each unit $j$. This proves (4). It proves the result also at trivial **wild** character; that specialization still involves the nontrivial order-$p-1$ tame character and the conductor-$p$ CM divisor. The reference logarithm in (4) is nonzero at every finite character by the unit property of $L_V^J$.

## The exact first test and both valuations on one conductor-$p$ divisor

Normalize $v_p(p)=1$. At $b=0$ the standard Gauss sum in (4) satisfies
$$
             v_p\big(\tau(\omega)\big)=(p-2)/(p-1).                  \tag{6}
$$
For an elementary proof put $\lambda=\zeta_p-1$, $v_\lambda(p)=p-1$, and expand the finite sum in powers of $\lambda$. The coefficient in degree $m$ reduces modulo $p$ to $\sum_{a\in\mathbf F_p^\times} a\binom{a}{m}$. For $0\le m<p-2$ the polynomial has degree $m+1<p-1$ and no constant term, so its sum vanishes. At $m=p-2$ the leading $a^{p-1}/(p-2)!$ contributes $-1/(p-2)!$, a unit; the smaller powers again sum to zero. The initial zero reductions contribute only starting at $\lambda^{p-1}$. This proves (6), with the positive Gauss sign used in (4).

Let $T_*=U_-(0)$. Then $v_p(T_*)=1$ and $T_*/p\equiv-1/L\bmod p$. The exact ordinary scalar is $A_p=I_C'(0)$ in the physical normalization. Because $I_C(0)=H_C(0)=0$ and both references are units, the full quotient comparison yields
$$
           H_C'(0)=\frac{H_V(0)}{I_V(0)} A_p.
$$
Consequently the single algebraic conductor-$p$ divisor of (3) has
$$
 \begin{split}
       v_p\langle\log_J Z_{\omega,p},\omega_V\rangle
             &=1/(p-1),\\
       v_p\langle\log_J Z_{\omega,p},\omega_C\rangle
             &\ge1+1/(p-1),\\
       v_p\langle\log_J Z_{\omega,p},\omega_C\rangle
             &=1+1/(p-1)\quad\Longleftrightarrow\quad
                                                    A_p\in W^\times .
 \end{split}                                                        \tag{7}
$$
If $A_p$ is zero, or has positive valuation, the last left-hand quantity is at least $2+1/(p-1)$ with $+\infty$ allowed. More precisely, before forming the Gauss sum the first digit is
$$
  \frac{\tau(\omega)}{p^2}\,
       \langle\log_J Z_{\omega,p},\omega_C\rangle
       \equiv -\frac1L\,\frac{H_V(0)}{I_V(0)}A_p \pmod p .          \tag{8}
$$
These assertions follow by expanding $H_C(T_*)$ to degree one: its remaining terms have valuation at least two, since it belongs to the bounded integral algebra. For the equivalence in (7), the coefficient ring in the original normalization and the freely chosen Igusa-frame rescaling is unramified. Here the factor is the actual logarithm of the same divisor read by two fixed regular differentials on the same fixed Jacobian.

One can remove the character coefficient field in this finite first-digit test. For $j\in\mathbf F_p^\times$ take the integer $w_j\in[0,p^2)$ congruent to $\omega(-j)^{-1}$ modulo $p^2$ and set $Y_p=\sum_j w_j[P_{\zeta_p^j}-P_0]$ in $J(\overline{\mathbf Q})$. Formula (5) gives
$$
    v_p\langle\log_J[P_{\zeta_p^j}-P_0],\omega_S\rangle\ge 1/(p-1):
$$
each term of degree $n$ has valuation at least $n/(p-1)-v_p(n)\ge1/(p-1)$. The latter uses $n-1\ge(p-1)v_p(n)$. Thus replacing $Z_{\omega,p}$ by $Y_p$ changes either coordinate by an element of valuation at least $2+1/(p-1)$ and preserves (7)–(8) as first-digit tests. For the complete interpolation (4) the exact character weights remain necessary. No horizontal Archimedean estimate excluding this additional local divisibility for almost all $p$ is used here.

For the unit test alone even coefficients modulo $p$ suffice. The improvement uses the actual old form. On our ray, direct separation of $\pi$ and $\rho$ gives $U_p g_C=(\pi+\rho)g_C-pV_pg_C$ on the full $Q$-expansion. Every old coefficient and mark reduces over $\mathbf F_p$ on this ray. Thus the reduction of the regular differential $\omega_C$ is a Cartier eigenvector, by the $q$-expansion description of Cartier on logarithmic differentials. Its Cartier image vanishes at $P_0$, since $\omega_C$ itself vanishes to exact order six there. (The weight-two Mehler expansion gives the first coefficient from $u_6(C)\overline{u_7(D)}$.) In the differential expansion $\omega_C=\sum_{m\ge0} b_m(t-1)^m dt$ it follows that $p\mid b_{p-1}$, while $b_0,\ldots,b_5=0$ and $b_6$ is a unit after fixed exclusions. This conclusion is unchanged by an unramified base extension or compatible change of Serre–Tate coordinate. For $p>7$ sufficiently large, integration shows that for **each** unit $j\bmod p$
$$
       v_p\langle\log_J[P_{\zeta_p^j}-P_0],\omega_C\rangle
                                  =7/(p-1).                          \tag{9}
$$
Indeed the term of degree seven has exactly this valuation. Every degree $n>7$ has $n/(p-1)-v_p(n)>7/(p-1)$ except $n=p$, which has the additional factor $p$ just proved. We may therefore take $w_j$ in $[0,p)$ congruent to $(-j)^{-1}\bmod p$ in the integer point $Y_p$ above. The errors for $\omega_C$ now have valuation at least $1+7/(p-1)$, strictly above the leading test in (7). In particular $v_p\langle\log_J Y_p,\omega_C\rangle=1+1/(p-1)$ still certifies, and is equivalent to, the original unit derivative. These shorter weights preserve (8) upon reduction modulo the maximal ideal of the ramified local field; the $p^2$ representatives give the asserted full modulus $p$ there.