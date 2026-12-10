# The anticyclotomic derivative of a specified Robert system in the original prime-unit cup

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $p>7$ split in $K$, with $p\nmid s=91$. Write $\mathfrak p=(\pi)$, $\pi\bar\pi=p$, $v_0=\pi/\bar\pi$, and $d=v_p(\bar\pi^{p-1}-1)-1$ at $\mathfrak p$. Let $D_\infty/K$ be the anticyclotomic $\mathbf Z_p$-extension, $D_m$ its layer of degree $p^m$, $\gamma$ a topological generator, $t=\gamma-1$, and $\Lambda=\mathbf Z_p[[\gamma-1]]$. Choose the complex identification $E(\mathbf C)=\mathbf C/\Omega\mathcal O_K$ used for the elliptic units. Use additive notation after $p$-completion and put
$$
 a_m=N_{K(p^{m+1})/D_m}\theta_s(\Omega/p^{m+1}),\qquad
 \ell_\gamma(x)=\log_\gamma(\operatorname{rec}_{\mathfrak p}^{D_\infty}x),
 \qquad L=\ell_\gamma(\bar\pi).
$$
Here $K(p^n)$ is the ray class field at the ideal $(p^n)$, with both split primes present, and $\theta_s$ is the norm-normalized Robert function with divisor $s^2[0]-E[s]$. The local reciprocity map has the convention of Bullach and Hofer. We prove that the system $\mathbf a=(a_m)_m$ has an integral quotient by $t$ in actual norm-compatible $p$-units, with exact base value
$$
 \mathbf a=t\mathbf k,\qquad
 \mathbf k_0=-\frac{s^2-1}{6}L[v_0],\qquad v_p(L)=d.                 \tag{1}
$$
Thus the precise Robert system supplies a first factor for the original obstruction. Both the nonzero multiplier in (1) and its valuation are known for every such $p$.

## An integral derivative and its normalization

Set $\Sigma=\{\infty,\mathfrak p,\bar{\mathfrak p}\}$. The ray sequence and $h_K=1$ give independent pro-$p$ local unit coordinates $(1+p\mathbf Z_p)^2$ in the maximal abelian pro-$p$ extension unramified outside $p$. Each inertia group maps isomorphically onto the anticyclotomic direction. In particular $D_m\subset K(p^{m+1})$ and both primes are totally ramified. Global reciprocity of $v_0$, with $c(v_0)=v_0^{-1}$ and $c\gamma c^{-1}=\gamma^{-1}$, makes its two local symbols both equal and opposite. They are zero. Hence $\ell_\gamma(\pi)=\ell_\gamma(\bar\pi)=L$. The restriction of $\ell_\gamma$ to principal units at $\mathfrak p$ is an isomorphism to $\mathbf Z_p$, and $v_p(\log_p\bar\pi)=d+1$. This proves $v_p(L)=d$. Its finiteness follows from $|\bar\pi|=\sqrt p$ in $\mathbf C$.

For the Iwasawa-theoretic Mazur–Rubin–Sano formula take the trivial ground extension $K/K$, the tower $D_\infty$, $S_0=\{\infty\}$, $T_{\rm aux}=\varnothing$, $V=\{\infty\}$, $V'=\{\infty,\mathfrak p\}$. Thus $r=e=1$. The completed units are torsion-free because all layer degrees over $K$ are powers of $p$ and $[K(\mu_p):K]=p-1$. Corollary 5.9 of Bullach and Hofer applies also to this tower with both split primes ramified. Proposition 3.13 gives an integral quotient of the compatible Rubin–Stark element $\boldsymbol\epsilon^V$ by $t$ and computes the quotient at the base as $-\operatorname{Rec}_{\mathfrak p}(\epsilon^{V'}_{K/K,\Sigma})/t$. The expression on the right reads the coefficient of $t$ in $I/I^2$. [Bullach and Hofer, §§2.1, 3.1, Proposition 3.13 and Corollary 5.9](https://ems.press/content/serial-article-files/28566).

For completeness the rank-one exterior bidual here agrees with the actual inverse limit $U=\varprojlim_m\mathcal O_{D_m}[1/p]^\times\otimes\mathbf Z_p$, where units are completed before taking limits. Indeed the perfect Kummer cohomology complex over $\Lambda$ has a minimal free model $\Lambda^2\to\Lambda$ in degrees one and two. Modulo $(p,t)$ the $S$-unit exact sequence gives $h^0=0,h^1=2$, and the $S$-integer Brauer sequence gives $h^2=1$. Perfectness and derived base change are the standard compact Galois cohomology construction over the tower. The row is nonzero. Its Bockstein at $t=0$ over $\mathbf Q_p$ pairs $[p]$ with the defining anticyclotomic character. The invariant at $\mathfrak p$ is $\pm\ell_\gamma(p)=\pm2L\ne0$ by local reciprocity. This Bockstein follows directly by lifting the integral Kummer cocycle and expanding the inverse universal character modulo $t^2$. Dividing both entries of the row by their greatest common divisor exhibits its kernel as a free $\Lambda$-module of rank one since $\Lambda$ is factorial. Shapiro and compactness identify that kernel with $U$. In particular $t$ acts injectively on $U$.

In the order $(\bar{\mathfrak p},\infty,\mathfrak p)$ of the marked places the two columns of the negative Dirichlet logarithm on $\pi,\bar\pi$ are
$$
 \log p\,(w_{\mathfrak p}-w_\infty),\qquad
 \log p\,(w_{\bar{\mathfrak p}}-w_\infty).
$$
Their wedge is $+(\log p)^2(w_\infty-w_{\bar{\mathfrak p}})\wedge(w_{\mathfrak p}-w_{\bar{\mathfrak p}})$. The quadratic coefficient of the ground $L$-function $(1-p^{-z})^2\zeta_K(z)$ at zero is $-(\log p)^2/6$ by the analytic class number formula. Definition 2.1 of the cited paper therefore gives $\epsilon^{V'}_{K/K,\Sigma}=-[\pi]\wedge[\bar\pi]/6$. Contraction sends $x\wedge y$ to $\ell_\gamma(x)y-\ell_\gamma(y)x$. The minus sign from $(-1)^{re}$ in Proposition 3.13 gives the base quotient $-L[v_0]/6$.

It remains to identify the first factor with the indicated Robert marks, including its sign. The values $a_m$ are global units since their conductor contains the two distinct primes of $K$ above $p$. They are norm compatible by Robert distribution at increasing $p$-power conductor. For a nontrivial character $\chi$ of $\operatorname{Gal}(D_m/K)$, complex conjugation exchanges $\chi$ and $\chi^{-1}$ and preserves its $L$-function. The negative Dirichlet regulator at the chosen complex place gives
$$
 -2\sum_g\chi(g)\log|g a_m|=(s^2-1)L'_{K,\Sigma}(\chi,0).          \tag{2}
$$
Indeed insert the lattice $\mathcal O_K$ and the mark $1/p^{m+1}$. The derivative at zero of $\sum_{b\in\mathcal O_K}|z+b|^{-2w}$ has singularity $-2\log|z|$ at the origin. Its $s^2$ multiple minus its translate by multiplication of the argument by $s$ agrees with $-2\log|\theta_s(\Omega z)|$ up to a constant, by their equal divisors and Laplacians. The $\chi$-sum kills the constant. Summing over prime-to-$p$ residues modulo the six global units now counts each integral ideal once, with factor $p^{2(m+1)w}$. Replacing a residue by its $s$ multiple contributes the Artin symbol of the rational ideal $(s)$, trivial in this anticyclotomic tower. The lattice scale has zero contribution to the derivative because $L_{K,\Sigma}(\chi,0)=0$. At smaller exact conductor the same computation uses the two already omitted $p$-factors. This proves (2) with the ordinary complex modulus. See also [the original marked Robert logarithm calculation](2026-12-10-the-stickelberger-multiplier-of-the-marked-elliptic-units-and-its-fixed-cyclotomic-regulator.md) and [Kato, §§15.3–15.5](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137).

At the trivial character the rank-one Rubin–Stark element vanishes since the ground order is two. The norm of $a_m$ to $K$ is a global unit and vanishes after completion. At all other characters the finite-prime coordinates in the regulator vanish for both elements, since each prime above $p$ is fixed by the layer group. Definition 2.1 and (2) identify $\mathbf a=(s^2-1)\boldsymbol\epsilon^V$ in the full unit lattice by injectivity of the Dirichlet regulator modulo torsion. This gives (1); multiplication by $t$ in the free module also gives uniqueness of this unit quotient.

The $p$-only conductor in this calculation matters. The unweighted norm to $D_m$ of the full conductor-$90p^{m+1}$ marked Robert product is zero in the completed unit group. Each of $2,3,5$ gives one prime of $K$ fixed by conjugation. Its Frobenius in the pro-$p$ anticyclotomic tower is trivial. Thus the imprimitive factors $1-(N\mathfrak l)^{-w}$ for these three primes give zero through the first derivative in the analogue of (2). At the trivial character the norm to $K$ again vanishes. This distinction applies to the unweighted first factor only.

## A cup of two marked unit systems

Return to $S=\{w:w\mid30p\}\cup\{\infty\}$. Set $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $\bar T=W(1)$. Use the fixed inverse elliptic class $\eta_K\in H^1(G_{K,S},W)$ with its original integral smoothing and index normalization, keeping its actual multiple if an index is present. The obstruction has coefficient $\bar T$ and is $C_p=[v_0]\cup\eta_K$. Shapiro and projection formula give
$$
 \mathbf A=\mathbf a\cup\eta_K=t\mathbf B,\qquad
 \mathbf B=\mathbf k\cup\eta_K\in H^2(G_{K,S},\Lambda^\sharp\otimes\bar T),
 \qquad \operatorname{aug}\mathbf B=-\frac{s^2-1}{6}L C_p.          \tag{3}
$$
The inverse universal action is used on $\Lambda^\sharp$. This specifies the division in (3) through the unique unit quotient in (1); the degree-two module can have augmentation torsion.

At depth $m$ let $n=m+1$, $L_n=K(E[p^n])$, and $w_n$ be the compatible basis of $W(-1)\bmod p^n$. Write $u_n$ for the original product of $\theta_s$ on $A_n+\Omega/p^n$, with all 648 old $A_n$ taken in $E[90]$ and transported by the inverse of $[p^n]$ there. Write $b\eta_{K,n}=\operatorname{Cor}_{L_n/K}([u_n]\otimes w_n)$ for the actual normalization, with brackets denoting Kummer classes. Since $D_m\subset L_n$, Mackey and projection formula yield the concrete mixed symbol
$$
 b\,\mathbf A_{m,n}=
 \operatorname{Cor}_{L_n/D_m}
 \sum_{\sigma\in\operatorname{Gal}(D_m/K)}
       \{a_m,\widetilde\sigma u_n\}\otimes\widetilde\sigma w_n.     \tag{4}
$$
Here $\widetilde\sigma$ is any lift to $\operatorname{Gal}(L_n/K)$, and the symbol is the ordered cup of the two Kummer classes. The corestriction removes the choice of lift. In the common field $L_n K(E[90])$, expand the first factor into its ray conjugates and the second into the old orbit. Each pair is an evaluation of two Siegel units at a single full-level $90p^n$ elliptic marking, using their two respective torsion vectors. No linear independence of those vectors is required. The coefficient of the symbol is $\mu_{p^n}^{\otimes2}\otimes W(-1)=\bar T\bmod p^n$. Equations (3) and (4) identify a specified derivative in the original obstruction coefficient. They leave the kernel of that obstruction on the full strict Selmer group to be bounded.
