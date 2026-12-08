# R1332 — 惰素尖点系数与原 CM 的单次晶体 Frobenius

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-inert-cusp-scalar-and-the-original-cm-crystalline-frobenius.md)。以下保留全部证明正文。

# The inert cusp scalar and the absolute Frobenius on the original CM fibre

Continue with the [complete two-digit cusp and rational terms](../notes/2026-12-08-three-fixed-cusp-logarithms-and-the-two-digit-picard-fuchs-differential.md). At all sufficiently large $p\equiv2\bmod3$ let $c=-27/4$, let $w\in\mathbf Z_p^\times$ denote the unique cube root of $2$, and use the CM curve $E_1:y^2=x^3+1$ with $\omega=dx/(2y)$, $\eta=x\omega$. On crystalline cohomology in this specified algebraic de Rham basis define $C_p$ by $\Phi(\omega)=C_p\eta$. The absolute Frobenius here has the variance of pullback on differentials. The two CM characters are exchanged by $p$, so this coefficient belongs to $\mathbf Q_p$. We prove $C_p/p\in\mathbf Z_p^\times$ and
$$
          \gamma_p\equiv-\frac{p^2}{81w^4 C_p^2}\pmod{p^2}.             \tag{1}
$$
In particular the **one** required Morita gamma quotient is represented by an actual Frobenius matrix entry. A square of Frobenius on the full elliptic cohomology alone would give only $[-p]^*$.

## The two Fermat forms and the exponent carry

On $X^{12}+Y^{12}=1$ take $\eta_{r,s}=X^{r-1}Y^{s-12}\,dX$ for $r,s\in\{1,\ldots,11\}$ with $r+s\ne12$. These are $1/12$ of the beta differentials $t^{r/12-1}(1-t)^{s/12-1}dt$ with $t=X^{12}$. Write $\Phi(\eta_{1,7})=k\eta_{r,s}$ with $r\equiv p$, $s\equiv7p\bmod12$. Thus $(r,s)$ is $(5,11)$ or $(11,5)$; the other ordered pair is obtained by swapping. Interchanging the two Fermat coordinates takes each $\eta_{r,s}$ to $-\eta_{s,r}$, so the coefficient $k$ is the same in both orders. Put $a=r/12$, $b=s/12$, $\mathcal B=\Gamma_p(a)\Gamma_p(b)/\Gamma_p(4/3)$. With these normalizations,
$$
                     (k/p)^2=\mathcal B^{-2}.                             \tag{2}
$$

Here are the details of the crystalline comparison. Use [Baldassarri, (2.2.7), (3.3.3), (3.5.1), (3.6.1)](https://ems.press/content/serial-article-files/39586?nt=1). For $pa'-a,pb'-b$ integral, the absolute Frobenius scalar in the indicated forms is $p/B_{\rm crys}$, where
$$
 B_{\rm crys}=\frac{\gamma(a,a')\gamma(b,b')}{\gamma(a+b,a'+b')}.
$$
Take $a'=1/12,b'=7/12$ and their successive Frobenius images $a,b$ in $(0,1)$. For such fractional arguments $\gamma(u,v)=\varpi^{pv-u}\Gamma_p(u)$ as in (3.5.1), with the same Dwork parameter $\varpi$. For the denominator the *target* sum is $4/3$, the source sum $2/3$. One must first compare the first arguments $1/3$ and $4/3$. The horizontal base-change diagram in §3.3 multiplies by $x$ on moving a target exponent from $u+1$ to $u$. Its action on $[dx/x]_u$ is $u/\varpi$ by (3.3.3). Since Frobenius acts by $p/\gamma(u,v)$, this gives
$$
             \gamma(4/3,2/3)=\frac{1}{3\varpi}\gamma(1/3,2/3).
$$
All three fractional pairs now have digits between zero and $p-1$. The numerator exponents of $\varpi$ sum to $(2p-4)/3$, and the unshifted denominator exponent is $(2p-1)/3$. The extra factor $3\varpi$ cancels precisely the missing power. Thus $B_{\rm crys}=3\Gamma_p(a)\Gamma_p(b)/\Gamma_p(1/3)=-\mathcal B$ in this convention, giving (2). Any choice of Dwork parameter disappears in the ratio. This computation keeps the individual semilinear transport rather than multiplying the complementary transports from the two embeddings.

## A map to the actual elliptic fibre

Take an unramified $\lambda$ with $\lambda^2=w$ and $\lambda^6=2$, so $\lambda^{12}=4$ and $\Phi(\lambda)^2=w$. On the Fermat curve put
$$
       U=\lambda XY,\quad d_1=Y^6,\quad d_2=X^6,\quad
       x=U^{-2},\quad y=(d_1+d_2)U^{-3}.
$$
Since $d_1^2+d_2^2=1$ and $2d_1d_2=U^6$, the pair $(x,y)$ gives a nonconstant map $\pi$ to $E_1$. It extends to the proper smooth curves. Its formulas and its finite degree are prime-to-$p$ data after excluding finitely many primes. In particular de Rham pullback is injective, either by the trace identity or directly from its nonzero differential. The following identities hold for the indicated classes:
$$
 \eta_{1,7}-\eta_{7,1}=-\lambda^{-1}\pi^*\omega,\qquad
 \eta_{5,11}-\eta_{11,5}=-\tfrac12\lambda^{-5}\pi^*\eta.              \tag{3}
$$
For the first equality multiply the beta differential $dt/(12t(1-t))$ by $XY(d_1-d_2)$ and use $U^{12}=4t(1-t)$, $1-2t=(d_1-d_2)(d_1+d_2)$. For the second equality use $(XY)^5(d_1-d_2)$ instead. This gives $-\lambda^{-5}\pi^*(x^{-2}\omega)$, and $d(y/x)=(x-2x^{-2})\omega$ gives the stated cohomology class. All identities are over the same unramified coefficient field.

Apply absolute Frobenius to (3). Functoriality of crystalline pullback, including the action on $\lambda$, gives
$$
              C_p=\pm\frac{k\,\Phi(\lambda)}{2\lambda^5},\qquad
              C_p^2=k^2/(4w^4).
$$
The sign is the sign of the permutation which orders $(r,s)$ as $(5,11)$. Squaring discards only this sign, with no loss of any Gauss unit. As $\mathcal B$ is a unit, $C_p/p$ is a unit by (2). The original cusp calculation gave $\gamma_p\equiv-9\mathcal B^2/(4c^2)$; since $c=-27/4$ substitution proves (1). For the quadratic twist $B=E_{-8}$ over $\mathbf Q_p$, take $\ell^2=-2$: the isomorphism from $E_1$ scales the two differential classes by $\ell^{-1}$ and $\ell$. Therefore the corresponding matrix coefficient on $B$ has square $C_p^2/4$. This twist factor matters even though the square of the *ordinary* unit eigenvalue is the same on the two curves.

## The projective factor on the $p$-isogeny

Use the two copies of the maximal deformation disk with Frobenius-transported old marking. The horizontal basis giving the normalized period map $\tau=B(t)/A(t)$ on this disk has values
$$
                 e_1=\omega,\qquad e_2=\eta/6
$$
at $t=0$. Indeed the exact Gauss–Manin matrix gives $\nabla_{\partial_t}\omega(0)=\eta/6$, and the solutions $A,B$ have initial data $(1,0)$ and $(0,1)$. The Hodge line written in these horizontal sections has coordinates $(1,\tau)$. Since $\Phi^2=[-p]^*$ on the rational $E_1$ at these inert primes, the pullback of the special-fibre isogeny sends $e_1$ to $6C_p e_2$ and $e_2$ to $-p e_1/(6C_p)$. In particular the ratio on the source of a line with target ratio $\tau_t$ is $-36C_p^2/(p\tau_t)$. By the [Gross–Hopkins projective period comparison used for the first shell](R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md), one has
$$
    \tau_s\tau_t=\kappa_0,\qquad
    \kappa_0=-36C_p^2/p,\qquad
    \kappa_0\gamma_p\equiv p\,w^2/9\pmod{p^3}.                          \tag{4}
$$
Here $4/w^4=w^2$ since $w^3=2$. This specifies the frame for (4). If a further return of an old marking rescales either projective coordinate by a CM tangent, the product must also be rescaled by the product of those tangents. The formula does not normalize an unrelated predecessor coordinate at a nonmaximal CM point.

For an independent normalization check the map from the degree-six Fermat curve $X^6+Y^6=1$ to $E_1$ given by $x=-X^2$, $y=Y^3$ identifies $\omega$ with $-\eta_{2,3}$ and $\eta$ with $\eta_{4,3}$. The same one-unit shift at exponent $1/6$ gives
$$
              (C_p/p)^2=
            \left(\frac{\Gamma_p(7/6)}
            {\Gamma_p(2/3)\Gamma_p(1/2)}\right)^2 .
$$
At $p=17$ and $23$ this gives $(C_p/p)^2=219\bmod289$ and $101\bmod529$, respectively. These can be verified with Morita's integer products at representatives of the rational arguments modulo $p^2$: changing that representative by $p^2$ preserves the product modulo $p^2$ by the length-$p$ block identity. The original independent cusp formula gives $\gamma_p=219\bmod289$ and $134\bmod529$. With $w=195\bmod289$ and $384\bmod529$ the two values of $\kappa_0\gamma_p/p$ are $179\bmod289$ and $514\bmod529$, as in (4).

The preceding identity specifies a single Frobenius factor in the actual first shell. Scaling the supersingular rational part and the nested logarithm in the full residue is still necessary before taking the marked Heegner coefficient. The common multiplier alone does not decide the usual primary finiteness criterion.
