# R13：原不变微分的整双 Frobenius 算子恒等式

**已证明（中间结论）。** 2026-12-03。算子恒等式与原对数微分的降阶均给完整证明；不从导数方程推断其原点积分常数非零。

Let $E:y^2=x^3-x,\ \omega=dx/(2y)$, $D=\omega^{-1}d$, and $p>3,\ p\equiv3\bmod4$. Work on the smooth integral model over $\mathbf Z_p$, permitting an unramified coefficient extension. All operators below act on regular functions on an open chart, or on the corresponding local or completed local rings. Regularity of the invariant derivation is intrinsic. Put $q=p^2,\ N=q-1$. The following integral operators are well-defined:
$
                    T=D^p/p,\qquad S=(T^p-D)/p .
$
In particular
$
                            D^q=p^p D+p^{p+1}S .                          \tag{1}
$

First $D^p=0$ on the supersingular special fiber. This is the vanishing Hasse invariant, or follows by applying the Cartier operator to $\omega$, whose Hasse coefficient on $y^2=x^3-x$ vanishes for $p\equiv3\bmod4$. Thus $T$ is integral. For its product rule use
$
 T(fg)=Tf\,g+f\,Tg+
              \sum_{i=1}^{p-1}\frac{\binom pi}{p}(D^if)(D^{p-i}g).
$
All coefficients are integral. In the tensor product the indicated operators in the two slots commute, including $T$ with $D$. Therefore the reduced coproduct of $T^p$ is primitive: on taking $p$th powers in characteristic $p$, every middle tensor vanishes because $D^p=0$. It follows that $T^p$ reduces to a derivation. All operations are translation invariant, including after base change to a chart of the group law, so this derivation is a scalar multiple of $D$.

To compute the scalar let $t=-x/y,\ w=L(t)=\int\omega$, of linear coefficient one. On the special fiber the $q$-Frobenius is $[-p]$; thus $[p](t)\equiv-t^q\bmod p$. If $X,Y\in t\mathbf Z_p[[t]]$ are congruent modulo $p$, then $L(X)-L(Y)\in p\mathbf Z_p[[t]]$. Indeed $L'(t)$ is integral and the Taylor differences of $t^k/k$ are integral multiples of $p$ by the binomial theorem applied to $Y+pZ$, since $\binom{k}{i}/k=\binom{k-1}{i-1}/i$ and $v_p(p^i/i)\ge1$. As $L$ is odd and $L([p]t)=pL(t)$, this proves
$
                         L(t)+p^{-1}L(t^q)\in\mathbf Z_p[[t]].
$
Thus $L$ is integral below degree $q$ and $[t^q]L(t)\equiv-1/p\bmod\mathbf Z_p$. Upon inversion its lower coefficients remain integral and $[w^q]t(w)\equiv1/p\bmod\mathbf Z_p$. Next $v_p(q!)=p+1$ and
$
                  q!/p^{p+1}\equiv
               ((p-1)!)^p\,(p-1)!\equiv1\bmod p .
$
The two factors are the $p$ complete blocks of nonmultiples of $p$ and the product of the remaining $p$ multiples after removing all their $p$-parts. Consequently $T^p t(O)=p^{-p}q![w^q]t(w)\equiv1 = Dt(O)$. This proves (1) globally.

For $1\le j<p$, the original normalized Fourier monomial now has the exact integral-operator expression with only one visible $p$ denominator
$
 p^{-pj}D^{Nj}
 =p^{-1}(D+pS)^{j-1}T^{p-1}D^{p-j}
 =\sum_{a=0}^{j-1}p^{a-1}\binom{j-1}{a}S^a U_a,
 \qquad U_a=T^{p-1}D^{p-1-a}.                                            \tag{2}
$
All operators on the right commute. The factors $1+p^{Nj-1}$ from the original primitive-unit projection must still be included in the actual polynomial reading. For fixed truncation degree and precision they contribute beyond that precision for sufficiently large $p$, since (2) gives valuation at least $-1$ on integral germs. Legendre's independent check gives $v_p((Nj)!)=j(p+1)-2$: the digits of $Nj$ in base $p$ are $j-1,p-1,p-j$.

There are two concrete rules for the reduced operators:
$
                  T(b^p)=-(Db)^p,\qquad S(b^q)=(Db)^q .                  \tag{3}
$
To see this without interpreting an ordinary power as a divided derivative, use an integral étale coordinate $z$. The top Hasse-derivative coefficients of $T$ and $S$ are respectively $(p-1)!(Dz)^p$ and $(q!/p^{p+1})(Dz)^q$. Lower coefficients in their local Hasse expansions are integral; this follows recursively by evaluation on $1,z,\ldots,z^n$, or on the powers of the translated coordinate. Reduction of every positive Hasse derivative of order less than $p$ on a $p$th power is zero, and likewise up to $q-1$ on a $q$th power. The order-zero terms vanish on constants. Wilson's formula and the preceding calculation give (3).

For the actual unaveraged $f=(d\log R_*)/\omega$, $\mathscr C(f\omega)=f\omega$ as a rational differential in characteristic $p$. Locally take $dz=\omega$, possible since $\mathscr C\omega=0$; then the Laurent-series rule for Cartier gives
$
 D^{p-1}f=-(\mathscr C(f\omega)/\omega)^p=-f^p.
$
Applying (3) gives $U_0f=f^q$. For $0\le a<p$ this also proves
$
                        D^a\big(S^a U_af\big)=(D^a f)^q .
$
These are rational-function identities. They give no value at $O$ for the integration constants of the last equations when $a>0$.

