# R2447 — A first-derivative Fourier test at formal $r$-torsion with small Eisenstein coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-first-derivative-fourier-test-at-formal-r-torsion-with-small-eisenstein-coefficients.md)。以下保留全部证明正文。

# A first-derivative Fourier test at formal $r$-torsion with small Eisenstein coefficients

Keep the fixed curve $E:y^2=x^3+225$, the degree-$90$ unary theta section $C$, and the ordinary marking at a sufficiently large split prime $r$ of $K=\mathbf Q(\sqrt{-3})$. Write $\nu_C$ for its integral additive measure, $F(X)=\int_{\mathbf Z_r}(1+X)^x\,d\nu_C(x)$ for the Amice transform and $D=(1+X)d/dX$. Let $\lambda_r$ be the Weierstrass degree of the genuine ordinary quaternionic theta element on the native trivial branch.

Put $\xi=\zeta_r$, $\pi=\xi-1$, $e=r-1$. Let $\omega:\mathbf F_r^\times\to\mathbf Z_r^\times$ denote the Teichmüller character for the chosen split place $\mathfrak r$. For any fixed positive integer $k$ with $1\le k<e$, define
$$
         H_k=\sum_{a\in\mathbf F_r^\times}\omega(a)^k
                                  (D^kF)(\xi^a-1).
$$
Then, with $v_\pi(\pi)=1$,
$$
     \lambda_r=2 \quad\Longleftrightarrow\quad v_\pi H_k=2e-k;
       \qquad \lambda_r>2 \quad\Longrightarrow\quad v_\pi H_k\ge3e-k.
                                                                    \tag{1}
$$
In particular the derivative order in (1) can be fixed to one at every prime. There is an equivalent test whose coefficients lie in $K$ and have complex absolute value at most $r/\sqrt3$. Namely choose, for each $a$, any Eisenstein integer $c_a$ with
$$
                   c_a\equiv a^{rk}\pmod{\mathfrak r^2},
                                  \qquad |c_a|\le r/\sqrt3,
$$
and put $\widetilde H_{k,t}=\sum_a c_a(D^k F)(\xi^{at}-1)$ for $t\in\mathbf F_r^\times$. Then for every $t$,
$$
 \begin{array}{ll}
  v_\pi\widetilde H_{k,t}=2e-k &\text{if }\lambda_r=2,\\
  v_\pi\widetilde H_{k,t}\ge2e &\text{if }\lambda_r>2 .
 \end{array}                                                       \tag{2}
$$
The lifted coefficients can be taken to satisfy $c_{\epsilon a}=\epsilon^k c_a$ for $\epsilon\in\mu_6\subset\mathcal O_K^\times$. The Amice evaluations retain **their ordinary local marking**. Only the Fourier coefficients have been replaced by small algebraic integers.

## Exact digit and the required lift precision

For $x\in\mathbf Z_r$, orthogonality for the nontrivial tame character $\omega^k$ gives
$$
  \sum_{a\in\mathbf F_r^\times}\omega(a)^k\xi^{a x}=
    \begin{cases}
          \omega(\bar x)^{-k}G_k,&r\nmid x,\\
          0,& r\mid x,
    \end{cases}
       \qquad G_k=\sum_a\omega(a)^k\xi^a.
$$
Here exponentiation at a root of unity uses reduction of $x$ modulo $r$. Differentiation under the integral gives $D^kF=\int x^k(1+X)^x\,d\nu_C$. Hence with the actual unary Mellin transform $M_0$,
$$
                          H_k=G_k M_0((1+r)^k-1).                 \tag{3}
$$
The elementary Gauss digit is $v_\pi G_k=e-k$. Indeed expand $(1+\pi)^a$ with representatives $1\le a\le r-1$. For $j<e-k$ the coefficient $\sum_a\omega(a)^k\binom aj$ reduces modulo $r$ to a sum of powers of nonzero residues of degrees between $1$ and $e-1$, all zero. At $j=e-k$ it reduces to $-1/j!$. Terms whose coefficients are divisible by $r$ have valuation at least $e>e-k$, and all higher powers have larger valuation. This proves the digit.

The [paired genuine-period theorem](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md) gives $\lambda_r=2\lambda(M_0)$ and $M_0(0)=0$. As $r\nmid k$, the argument in (3) has valuation one for $v_r$. Its value under $M_0$ has valuation precisely one when $\lambda_r=2$, and at least two otherwise. This proves (1). All the values $D^kF(\xi^a-1)$ are integral in the unramified coefficient ring extended by $\xi$.

If $\widetilde a$ is an integer representative of $a$, then $\widetilde a^{\,r}\equiv\omega(a)\pmod{r^2}$ in the marked completion: the Teichmüller part is fixed on raising to the $r$-th power and the principal unit becomes one modulo $r^2$. Thus the stipulated residues really are $\omega(a)^k$ to two digits. The ideal $\mathfrak r^2$ is principal and its generator has complex absolute value $r$. The Eisenstein lattice has covering radius $1/\sqrt3$. Translating its scaled fundamental hexagon therefore gives the claimed representative in every class. Choose it on one representative of each free $\mu_6$ orbit and multiply by the indicated root of unity on that orbit; the congruence and bound persist. Changing any lift alters the weighted row by an element of valuation at least $2e$. Permuting $a\mapsto at$ in the exact sum gives $\omega(t)^{-k}H_k$, a unit multiple. Since $2e-k<2e<3e-k$, (2) follows.

Equivalently let $W$ be the unramified coefficient DVR and take the field norm from $\operatorname{Frac}(W)(\xi)$ to $\operatorname{Frac}(W)$ of $\widetilde H_{k,1}$. Its $r$-valuation is exactly $2e-k$ or at least $2e$, respectively, since the extension is totally ramified with residue degree one. This is a local norm of the marked evaluations. A global norm over the varying coefficient field of the exact Teichmüller character would involve the other embeddings of that character; they need not be principal-branch tests.

For $k=1$ the marked unit-ball value modulo $r^2$ has a particularly simple relation to the earlier growing-weight test. For a unit $x$,
$$
  \langle x\rangle=(x^{r-1})^{1/(r-1)}
     \equiv 1+\frac{x^{r-1}-1}{r-1}\pmod{r^2}.
$$
The mass of the unit ball is zero. Thus $H_1/G_1$ modulo $r^2$ equals $(r-1)^{-1}\int_{\mathbf Z_r^\times}x^{r-1}\,d\nu_C(x)$. In particular first weights and the first torsion Fourier row agree at precisely the digit tested in (1). It remains to show that this digit is nonzero at infinitely many different $r$.