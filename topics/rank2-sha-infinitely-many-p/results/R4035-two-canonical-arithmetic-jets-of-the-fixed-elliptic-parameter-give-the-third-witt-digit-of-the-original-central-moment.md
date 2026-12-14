# R4035 — Two canonical arithmetic jets of the fixed elliptic parameter give the third Witt digit of the original central moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md)。以下保留全部证明正文。

# Two canonical arithmetic jets of the fixed elliptic parameter give the third Witt digit of the original central moment

Take $E:y^2=x^3+225$, $t=-x/y$, $\omega=dx/(2y)$ and the original untranslated rational function $G$ in its integral physical normalization. Write $\alpha=G\omega$, $z=\log_E(t)$ and $G(\exp_E z)=\sum g_n z^n$. Fix a sufficiently large ordinary split $p$, with connected lift of Frobenius $\Phi=[\pi]$, $h=\bar\pi=p/\pi$, and $e=p-1$. The residue of $h$ is a unit. On the formal disc of $O$ put
$$
 u_0=t,\qquad u_{i+1}=\frac{\Phi^*u_i-u_i^p}{\pi},\qquad x=u_1.
$$
All are rational functions on the fixed curve, with integral expansions at the mark and linear term $t$. Indeed their reductions are rational over $\mathbf F_p$ and $\Phi$ lifts its Frobenius. Define the following integral algebraic residues at the single marked point:
$$
          R_j=\operatorname{Res}_{O}\frac{u_2^j\alpha}{u_1^{p(j+1)}}
              \qquad (j=0,1,2,\ldots).                                \tag{1}
$$
The [native Artin–Hasse coefficient](../notes/2026-12-14-the-first-tame-quotient-has-an-exact-three-point-euler-kernel-and-one-artin-hasse-coefficient-gives-the-native-central-digit.md) and the genuine logarithmic moment satisfy
$$
 \begin{split}
 &R_0\equiv g_e\pmod {p^6},\qquad R_0\in p^2\mathcal O,\quad
                                      R_1\in p\mathcal O,\\
 &\frac{M_2}{p^2}\equiv -\frac2h\,\frac{R_0}{p^2}
     \equiv -\frac2h\left(\frac1h\,\frac{R_1}{p}
                                  -\frac1{h^2}R_2\right)\pmod p,\\
 &[w^{3e}]G(P(E_p(w)-1))\equiv \frac2h\,\frac{R_0}{p^2}\pmod p .
 \end{split}                                                           \tag{2}
$$
Thus the single digit can be computed on the original elliptic curve by a length-three coordinate Cartier extraction on $\alpha$, or by a carry at the next extraction together with one characteristic-$p$ residue. The input differential and $t$ are fixed. The divided-Frobenius coordinates retain the actual $\Phi$ at each study prime.

## Approximating the invariant coordinate to the required degree

In degrees at most $e$, both $z(t)$ and its inverse have $p$-integral coefficients: integrate the integral invariant differential through degree less than $p$ and then invert its unit-linear series. In those degrees $u_1$ agrees exactly with $\pi^{-1}t(\Phi P)$. In the $z$ parameter this last series is $\pi^{-1}t(\exp_E(\pi z))$. The equality of the $\mu_6$ characters of $t$ and $z$ implies that its first possible correction to $z$ is in degree seven, so
$$
             u_1(\exp_E z)\equiv z\pmod {p^6,z^p}.
$$
Inversion preserves this congruence through degree $e$. In the $x=u_1$ coordinate let $\alpha=A(x)\,dx$. Then $[x^e]A(x)\equiv g_e\pmod {p^6}$. In this last assertion a derivative of the unknown term of degree $p$ in $z(x)$ could enter degree $e$ of $dz/dx$, but it is multiplied by $G(O)=0$. Lower-degree terms are covered by the displayed congruence. Hence $R_0=[x^e]A(x)$ proves the first comparison. This $R_0$ is the value at zero of the integral coefficient operation $A(x)dx\mapsto\sum_{m\ge0}[x^{pm+p-1}]A(x)\,x^m dx$, expressed relative to $dx$. Its reduction is Cartier; the lift modulo $p^3$ specifies the coordinate.

## The true Frobenius trace gives the two corrections

The genuine distribution relation is $\operatorname{Tr}_{\Phi}G=\pi G$. It follows also from the native additive unit deletion $G^\times=G-h^{-1}\Phi^*G$ by summing over the first connected kernel. Since $\Phi^*\omega=\pi\omega$, it gives $\Phi_*\alpha=\alpha$. Its value at $O$ is exactly zero. In the integral $x$ coordinate the target parameter pulls back to
$$
                   f(x)=x^p+\pi u_2(x).
$$
Take a Gauss radius $p^{-1/(p-1)}<r<1$ in this formal coordinate. As $u_2$ is integral with zero constant, $|\pi u_2(x)/x^p|_r<1$. The meromorphic differential $\alpha/f$ has its inner poles at precisely the full connected first kernel (including $O$); $\alpha$ is holomorphic throughout this disc. Its boundary residue is the sum of these local residues, equivalently $(\Phi_*\alpha/dx)(O)=0$, since the characteristic-zero map is unramified. Expanding $1/f$ in the convergent Laurent series on this circle therefore gives
$$
                        0=\sum_{j\ge0}(-\pi)^j R_j.                    \tag{3}
$$
For each $j$ its Laurent coefficient is the ordinary algebraic residue at zero in (1); there are no other zeros of the coordinate $x$ in the formal disc. Integrality follows by taking $[x^{p(j+1)-1}](u_2^j A)$. Keeping $j=0,1,2$ gives $R_0\equiv\pi R_1-\pi^2R_2\bmod p^3$.

## The physical scale

For the physical isomorphism $P(T)$ let $z(P(T))=\Omega\log(1+T)$. Modulo $p$ the linear coefficient $\bar\Omega$ obeys $\bar\Omega^p=\bar\Omega\,\bar h^{-1}$. Indeed $\Phi$ is geometric Frobenius in the algebraic $t$ coordinate; in $T$ it is exponent $\pi=p/h$. Comparing the coefficient of $T^p$ gives the assertion. In particular $\Omega^e\equiv h^{-1}\bmod p$. The true positive moment at weight $e$ is
$$
        \int u^e\,d\mu_G^\times=e!\,\Omega^e(1-h^{-1}\pi^e)\, g_e.
$$
On units $u^e=\exp(e\log\langle u\rangle)$, and $M_0=M_1=0$. The right side is congruent to $e^2M_2/2\bmod p^3$; all higher terms have valuation at least three since $\log\langle u\rangle\in p\mathbf Z_p$ and $p$ is sufficiently large. This shows $g_e\in p^2\mathcal O$. Equations (3), Wilson's congruence and the residue of $\Omega^e$ give all of (2), including the original cubic-index coefficient by the first tame quotient formula.

The parameter dependence at this precision is explicit. For a strict integral change $x'=x+p^2f(x)$ with $f(0)=0$, the coefficient $R_0(x')=\operatorname{Res}(\alpha/(x')^p)$ equals $R_0(x)$ modulo $p^3$, by the binomial expansion of $(1+p^2f/x)^{-p}$. A change $x'=x+pf(x)$ gives instead
$
 R_0(x')-R_0(x)\equiv-p^2\operatorname{Res}_O\frac{\alpha f(x)}{x^{p+1}}
                                      \pmod {p^3}.
$
These formulas retain the same $\alpha$. If one were to change the input from $G\,dx$ to $G\,dx'$ simultaneously, its numerator would also vary. In particular the latter operation on a function coefficient need not enjoy the same $p^2$-change invariance. On the other hand, **every** integral $\mu_6$-equivariant algebraic uniformizer with linear coefficient one relative to $z$ gives the same $R_0\bmod p^6$ by the low-degree comparison above. Thus the actual canonical-lift construction is independent of which such old parameter was selected to start it.

The geometric trace on the fixed differential returns $\alpha$ identically. Its marked value is zero to all precisions. The surviving information in (2) is the discrepancy between that trace and the specified coordinate extraction, including a genuine $p^2$ carry. Consequently ordinary Cartier, or the Frobenius action on the unmarked cohomology class alone, does not supply this digit by the calculation above.
