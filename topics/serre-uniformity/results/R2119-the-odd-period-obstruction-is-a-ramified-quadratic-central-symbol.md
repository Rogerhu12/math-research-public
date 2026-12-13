# The odd period obstruction is a ramified quadratic central symbol

Let $p>37$, $n=p-3$, $h=(p-1)/2$, $p^*=(-1)^h p$, $K=\overline{\mathbf F}_p$. Use the odd weight-$p-1$ period space $W_n^-$ and the functional of [the complementary period criterion](R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md),
$$
                    L(P)=\sum_{i\ {\rm odd}}\frac{[X^i Y^{n-i}]P}{(i+1)(i+2)} .
$$

Write $\lambda$ for the odd modular symbol attached to $P$. Specify the convention by letting $\lambda\{a,b\}$ be a functional on homogeneous polynomials $F(X,Y)$ of degree $n$, additive in the oriented path, with
$$
 \lambda\{\gamma a,\gamma b\}(F)=\lambda\{a,b\}(F|\gamma),
 \qquad F|\gamma(v)=F(\gamma v),\qquad \gamma\in\mathrm{SL}_2(\mathbf Z).
$$
The symbol changes sign under the simultaneous action of $\operatorname{diag}(-1,1)$ on paths and arguments. At $\{0,\infty\}$ put $r_i=\lambda\{0,\infty\}(X^iY^{n-i})$ and
$$
                     P(X,Y)=\sum_{i=0}^n(-1)^i\binom ni r_{n-i}X^iY^{n-i}.
$$
Equivalently apply $\lambda\{0,\infty\}$ in the variables $u,v$ to $(uY-vX)^n$. The usual modular symbol presentation identifies these data with $W_n^-$ since $n<p$ and the determinant pairing intertwines substitution with its dual on $\mathrm{SL}_2$. For completeness one assigns the base functional to the oriented edge $0\to\infty$ and transports it to every unimodular edge. The order-two relation accounts for reversal and the order-three relation for every Farey triangle, so the sum over a path between rational cusps is well defined by the Farey tessellation. The order-two relation gives $r_i=r_{n-i}$ for odd $i$. In particular
$$
                        2L(P)=\sum_{i\ {\rm odd}}r_i                \tag{1}
$$
by reduction of the binomial coefficients. Use the usual Hecke action of weight $n+2$, so that $T_m P$ is the polynomial of $T_m\lambda$.

**Theorem (proved).** Define the quadratic central symbol of conductor $p$ by
$$
     \mathcal D(\lambda)=
       \sum_{a=1}^{p-1}\left(\frac ap\right)
             \lambda\{a/p,\infty\}\big((pX-aY)^{h-1}Y^{h-1}\big).
$$
Then
$$
                  \boxed{\ \mathcal D(\lambda)=
                            2(-1)^{h-1} L(T_p P).\ }               \tag{2}
$$
In particular on every simultaneous prime-to-$p$ eigenvector the two tests $\mathcal D(\lambda)=0$ and $L(P)=0$ are equivalent.

In characteristic zero, for the odd part of the symbol defined by integrating $F(z,1)f(z)\,dz$ with a weight-$p-1$ cusp form $f$, the same $\mathcal D$ is
$$
       i^h p^{h-1}\frac{\Gamma(h)}{(2\pi)^h}
                   \tau(\chi_{p^*})L(f,\chi_{p^*},h).
$$
Indeed the character and the polynomial together change sign under reflection, so projection to the odd part leaves the sum unchanged. The formula follows by writing $z=a/p+it$ and applying the finite Gauss sum and the Mellin transform of the twist. Equation (2) is a congruence of integral modular symbols and does not assert integrality of an analytic period without normalization.

## 1. Lifting an odd functional on the finite projective line

Let $M$ be the space of $K$-valued functions on $\mathbf F_p^2$ vanishing at zero and satisfying $F(cv)=c^{-2}F(v)$ for $c\in\mathbf F_p^\times$. This space has dimension $p+1$ and admits substitution by all matrices over $\mathbf F_p$, including singular ones. Evaluation embeds the polynomials of degree $n$ as a subspace $M_n$ of dimension $p-2$. A basis for a complement consists of the three functions
$$
                  X^{p-1}Y^{p-3},\qquad
       Z=X^{p-2}Y^{p-2},\qquad X^{p-3}Y^{p-1}.
$$
Indeed restrict to $(x,1)$, then to $(1,0)$.

Let $\mu$ denote the base functional of $\lambda$. There is a unique odd extension $\widetilde\mu$ to $M$ satisfying the two Manin relations. Its value on $Z$ is
$$
                     \widetilde\mu(Z)=-\sum_{i\ {\rm odd}}r_i.       \tag{3}
$$
To see necessity, the even extra functions have value zero. Write $s=\widetilde\mu(Z)$, $S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $U=\left(\begin{smallmatrix}1&-1\\1&0\end{smallmatrix}\right)$. The $S$ relation holds for any $s$. Given that relation, the $U$ relation states
$$
      \widetilde\mu(F)=\widetilde\mu(F(X+Y,Y))
                                  +\widetilde\mu(F(X,X+Y)).
$$
On $Z$ this reads
$$
                 s=2s+2\sum_{1\le i\le p-4,\ i\ {\rm odd}}
                                      \binom{p-2}i r_i.
$$
Here $X^iY^{2p-4-i}$ and $X^iY^{p-3-i}$ agree as functions for these odd $i$. Thus $s=2\sum(i+1)r_i=-\sum r_i$ by symmetry in $i,n-i$.

To see sufficiency, the functional $F\mapsto\widetilde\mu(F|(1+U+U^2))$ is $U$-invariant and kills $M_n$. Its possible values as a functional belong to a one-dimensional line. Indeed the annihilator of $M_n$ identifies with the quadratic polynomials by
$$
             Q\longmapsto\left(F\longmapsto
                          \sum_{v\in\mathbf P^1(\mathbf F_p)}Q(v)F(v)\right).
$$
The product is well defined on projective points and summing the degree-$p-1$ monomials gives zero, including the term at infinity. Injectivity follows by evaluation, hence the identification by dimensions. The invariant quadratic line is spanned by $X^2-XY+Y^2$, whose functional takes value one on $Z$ by summing $x-1+x^{-1}$ over $\mathbf F_p^\times$. Consequently checking the relation on $Z$ suffices. This proves (3). Transport to all paths gives the unique odd symbol $\widetilde\lambda$ on $M$ extending $\lambda$.

## 2. The singular Hecke substitutions

The Hecke action at $p$ extends to symbols on $M$. In the usual left-coset formula take
$$
         g_\infty=\begin{pmatrix}p&0\\0&1\end{pmatrix},\qquad
         g_a=\begin{pmatrix}1&a\\0&p\end{pmatrix}
                                      \quad (0\le a<p).
$$
For a path $\delta$ sum $\widetilde\lambda(g\delta)(F|\operatorname{adj}g)$ over these matrices. This is again an odd equivariant symbol. In fact changing coset representatives cancels by equivariance, right multiplication by a unimodular matrix permutes the cosets and reflection conjugates this same set of cosets to itself. The adjugate substitution is integral and restricts on $M_n$ to the standard $T_p$ action, as also follows by change of variables in the period integral. Thus uniqueness gives $T_p\widetilde\lambda=\widetilde{T_p\lambda}$.

On $\{0,\infty\}$ with test $Z$, the $g_\infty$ term vanishes and the other substitutions give
$$
  Z(pX-aY,Y)=
       \begin{cases}-a^{-1}Y^n & a\ne0,\\0&a=0\end{cases}
$$
as functions. Applying (1) and (3) yields
$$
        \sum_{a=1}^{p-1}a^{-1}\lambda\{a/p,\infty\}(Y^n)=2L(T_p P).
$$
Finally $(a/p)(-a)^{h-1}=(-1)^{h-1}a^{-1}$ in $K$, which proves (2).

## 3. The eigenvector assertion

On the cusp space of weight $p-1$, $T_p$ is an integral combination at $p$ of $T_m$ for $1\le m\le t=\lfloor(p-1)/12\rfloor$. Indeed the first $t$ coefficients give integral coordinates by the triangular basis of monomials $\Delta^j E_4^a E_6^b$ with $1\le j\le t$ and $12j+4a+6b=p-1$. Express the $p$th coefficient in these coordinates and apply to a characteristic-zero eigenbasis. The relation transfers to the odd period space over characteristic zero and reduces to all of $W_n^-$ by the full integral lattice argument of the complementary period criterion, §2.

The operator $T_p$ acts invertibly there. It suffices by the same lattice comparison to see this on $S_{p-1}$ in characteristic $p$. This is also proved in [the full plus-space comparison, (7) and following](R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md). If $T_p F=0$ then $\Theta^{p-1}F=F$ on expansions. For a nonzero such $F$ follow the weights of its theta iterates, removing every Hasse factor after each step. The initial and final weights are $p-1$ by the expansion principle after equalizing with Hasse powers. Each step raises the weight $k$ by $p+1$ without removal when $p\nmid k$, by evaluation of $H\partial+k(\partial H)$ at supersingular points. The first step gives $2p$ and the second $3p+1-s(p-1)$ with $1\le s\le2$ since there is no cusp form of weight four. The next weight divisible by $p$ can occur only at step $p+1-s\ge p-1$, so no further removal is possible through step $p-1$, a contradiction. Hence a simultaneous good eigenvector is a $T_p$ eigenvector with nonzero eigenvalue. The equivalence follows from (2).
