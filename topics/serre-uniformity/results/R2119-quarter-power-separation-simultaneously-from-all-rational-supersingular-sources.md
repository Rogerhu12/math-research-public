# Separating short Hecke traces from all rational supersingular vertices at two larger scales

Let $\mathcal S$ be the set of geometric supersingular vertices in characteristic $p>37$ and $\mathcal S_0$ its subset of $\mathbf F_p$-rational vertices. For $x\in\mathcal S$, choose a representative $E_x$, over $\mathbf F_p$ when possible. Put $w_x=|\operatorname{Aut}(E_x)|/2$. For a prime $\ell\ne p$ write
$$
               T_\ell[x]=\sum_{L\subset E_x[\ell]}[j(E_x/L)] .
$$
A private endpoint of $(x,\ell)$ in a family is a vertex $z$ occurring in this sum with coefficient $w_x$, absent from the sums for every other pair in the family, and outside a specified forbidden set. In particular we require the lines giving that endpoint to form one free orbit of the automorphisms modulo signs.

**Theorem (proved, all rational vertices).** Fix $0<\epsilon<1/6$ and take $R=p^{1/4-\epsilon}$. For every $x\in\mathcal S_0$, all but $o(R/\log R)$ primes in $[R,2R]$ have a private endpoint for $(x,\ell)$, allowing every rational vertex and every prime in that interval as competitors, and forbidding all of $\mathcal S_0$. The error is uniform in $x$. The surviving prime sets can depend on $x$, and the whole collection of surviving pairs is simultaneous. For $R=p^{1/6-\epsilon}$ **every** prime in the interval works for **every** rational vertex. In both results a surviving pair in fact has $\gg\ell$ distinct private endpoints.

Use §§1–2 of [the bounded source proof](R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md) for the lattice facts and the collision notation. Continue its section numbering below. In particular $Q_R$ denotes the number of interval primes.

## 3. Rational sources and the anti-commuting lattice

Now fix $x\in\mathcal S_0$, let $E=E_x/\mathbf F_p$ and write $\pi_x$ for its Frobenius, with $\pi_x^2=-p$. For a morphism between $\mathbf F_p$-models write $\bar\alpha$ for its Frobenius conjugate. On endomorphisms this is conjugation by $\pi_x$. On all the Hom groups here it has square one, since all the model Frobenius squares are $-p$.

Consider the rank-two lattice
$$
    \Lambda^-_x=\{u\in\operatorname{End}(E):\pi_xu=-u\pi_x\}.
$$
It has covolume $\gg\sqrt p$. Its vectors are trace zero by conjugating. For two independent vectors their commutator is nonzero (the centralizer of a nonscalar is quadratic and its trace-zero space is one-dimensional). Its norm is divisible by $p$ by the commutative residue field of the maximal order at $p$. The norm of the commutator is four times the squared area of the parallelogram in the trace-zero quaternion space. This proves the claim. Fix a shortest vector $u_0$ and its rational line $D_x$. The number of lattice vectors outside $D_x$ of length at most $C R^2$ is
$$
                                \ll_C R^4/\sqrt p,                   \tag{2}
$$
by the two-dimensional version of the successive-minima argument in §1.

We will use the following observation about the shortest line. A nonscalar endomorphism $\beta$ in the field $K_x=\mathbf Q(u_0)$ whose restriction to $E[\ell]$ has rank one has kernel and image stable under the entire order $\operatorname{End}(E)\cap K_x$. There are at most two such lines for a fixed $\ell$. Indeed a generator of this quadratic order modulo scalars acts nonscalarly modulo $\ell$, by saturation of the intersection in $\operatorname{End}(E)$ and the fact that killing $E[\ell]$ is equivalent to divisibility by $\ell$ there. This argument includes primes dividing the conductor.

We also use a Frobenius alternative. Suppose $a:E\to E'/\mathbf F_p$ is a geometric prime-degree isogeny of degree $t$, with image of $E[t]$ stable under Frobenius on $E'$. Then $\widehat a$ and $\widehat{\bar a}$ have the same kernel, so $\overline{\ker a}=\nu\ker a$ for some automorphism $\nu$ of $E$. There are only $O(1)$ possibilities for $\ker a$ at each $t$, independently of $E'$. Indeed these lines are fixed by $\nu^{-1}\pi_x$, which has trace zero and norm $p$ since it is the Frobenius of a twist, or directly since any norm-$p$ element has trace divisible by $p$ and absolute trace $\le2\sqrt p$. This gives at most two fixed lines per $\nu$ when $t$ is odd and distinct from $p$.

## 4. Proof for all rational vertices

Consider a collision as in §2, now with $y$ any rational vertex. Use the same $\alpha$, discard the permitted coincidences, and put
$$
       n=\ell\ell',\qquad \beta=\widehat\alpha\bar\alpha,\qquad
       A=\operatorname{Tr}(\beta),\qquad \delta=2\beta-A.
$$
Then $\bar\beta=\widehat\beta$, $\delta\in\Lambda^-_x$, and
$$
           Q(\beta)=n^2,\qquad
               (2n-A)(2n+A)=Q(\delta),\qquad \|\delta\|\le2n.       \tag{3}
$$
In particular, **over all** possible rational targets $y$, the number of tuples $(\ell,\ell',\beta)$ with $\delta\notin D_x$ is
$$
                           \ll p^{o(1)} R^4/\sqrt p.               \tag{4}
$$
For a vector in (2) the two factors in (3) are positive integers. Their product admits at most $p^{o(1)}$ ordered factorizations, each fixing $n,A,\beta$ and at most two ordered prime pairs.

Here is the recovery of the bad source lines. It avoids any extra factor for the number of rational vertices.

* If $\ell\nmid\beta$, then $\widehat\beta=\widehat{\bar\alpha}\alpha$ restricts to a rank-one map on $E[\ell]$ and its kernel is the first line $\ker\phi$. For $\delta\in D_x$ this discards only the at most two quadratic-order-stable lines of §3 at that prime. Otherwise (4) applies.
* If $\ell\mid\beta$, the rank-one image of $\alpha$ on $E[\ell]$ is Frobenius-stable. Indeed the image of $\bar\alpha$ lies in the kernel of the dual $\widehat\alpha$ there, which equals the image of $\alpha$. Factor
$$
                   \alpha=b a,\qquad
       E\xrightarrow{a}E'\xrightarrow{b}E_y
$$
with $\deg a=\ell'$, $\deg b=\ell$, and $b$ defined over $\mathbf F_p$. To do this take the indicated stable image as kernel of the rational quotient $\widehat b:E_y\to E'$. Then $\widehat b\alpha$ kills $E[\ell]$ and dividing by $\ell$ gives $a$. In particular
$$
                           \beta/\ell=\widehat a\bar a.
$$
If $\ell'\nmid\beta/\ell$, the line $\ker a$ is recovered from the dual of $\beta/\ell$ modulo $\ell'$. If $\ell'\mid\beta/\ell$ the Frobenius alternative in §3 gives only $O(1)$ possibilities for $\ker a$, because the image of $a$ is then stable. In either case, if $\delta\in D_x$, the number of possible $\ker a$ is $O(1)$ for each $\ell'$, by the quadratic-order observation and the Frobenius alternative. Given $\ker a$, there are only boundedly many possibilities for a model $E'/\mathbf F_p$ and $a$ up to rational isomorphism, since a fixed geometric invariant has boundedly many twists and the automorphism group has bounded order. For $\ell\ne\ell'$ the first line is the inverse image under $a$ of the rational line $\ker b$, with at most two choices of that rational line. For $\ell=\ell'$ it is $\ker a$, since $\alpha$ was not divisible by $\ell$. This proves that the case outside $D_x$ costs $O(1)$ first lines per tuple in (4), while the case in $D_x$ costs $O(Q_R)$ per prime $\ell$.

To exclude endpoints which are themselves rational vertices, apply (3) directly to a map $a:E\to E'/\mathbf F_p$ of degree $\ell$ with $n=\ell$. For $\delta$ off the shortest line, the bound (2) at radius $O(R)$ is $O(R^2/\sqrt p)=o(1)$ at both scales. On the shortest line, the two alternatives according as $\ell\nmid\widehat a\bar a$ or $\ell\mid\widehat a\bar a$ again give only boundedly many first lines. Finally discard the $O(1)$ lines per prime with extra stabilizer.

We have discarded $O(Q_R+1)=o(R)$ lines per prime, and in addition at most (4) lines summed over the interval at this fixed $x$. At the first scale (4) is $o(RQ_R)$ and at the second it is $o(R)$. This proves the first assertion including both scales.

## 5. Composite indices and the projection modulo $p-1$ for all rational sources

The two-scale separation of the theorem above holds with one additional fixed prime $q$. More precisely, take either a single sufficiently large fixed $q$ or either of two such fixed primes. There is a choice of nonrational private endpoint $y_x$ for each rational vertex $x$ at $q$ alone, against all rational sources. Moreover $T_qT_\ell[x]$ has an endpoint outside $\mathcal S_0$ with coefficient $w_x$, absent from **all** terms
$$
     T_qT_{\ell'}[x'],\quad T_{\ell'}[x'],\quad T_q[x'],\quad [x']
                                                        \tag{6}
$$
for rational $x'$ and all primes $\ell'$ in the interval, except its own term. The same prime counts as in the theorem above hold. For two fixed tests take the intersection of the two good prime sets at each source.

First, the proof of §4 for the single prime $q$ has no off-line error for sufficiently large $p$ in terms of $q$, and the discarded lines number at most an absolute constant. This proves the assertion about $y_x$ for a fixed $q$ larger than that constant. Fix a quotient $\rho:E_x\to E_{y_x}$ giving this endpoint. Its line has trivial stabilizer modulo signs, and $E_{y_x}$ has no extra automorphisms because $y_x$ is nonrational.

Compare a path $\phi=\xi\rho$ of degree $q\ell$, with $\deg\xi=\ell$, to any competing path $\phi'$ in (6), after identifying their targets. We count possible first $\ell$-lines on $E_x$ by pulling back the $\ell$-line of $\xi$ under $\rho$. Form $\alpha=\widehat{\phi'}\phi$ as above.

If $\ell\mid\alpha$ then the competing path has degree divisible by $\ell$, with $\ell'=\ell$. Write it as $\xi'\rho'$ where $\rho'$ has degree one or $q$. As $\rho,\rho'$ are invertible on $\ell$-torsion, $\widehat{\xi'}\xi$ is divisible by $\ell$. It is $\ell$ times an isomorphism between the targets of $\rho,\rho'$. By privacy of $y_x$ we must have $\deg\rho'=q$, $x'=x$, with the two $q$-kernels related by an automorphism of $E_x$. Since the only automorphisms of $E_{y_x}$ are the central signs, the two composite kernels are related by that same source automorphism. These coincidences are precisely the $w_x$ copies allowed, all distinct by the free action on the chosen $q$-line.

Otherwise repeat §4 with $n=\ell q^i t$, where $i=1,2$ and $t=1$ or $\ell'$. Equation (3) and the divisor bound give $O_q(p^{o(1)}R^4/\sqrt p)$ off-line tuples, including the bounded choices of $i,t$ for a fixed factorization. When $\ell\nmid\beta$ the same kernel argument works. When $\ell\mid\beta$, the same rational last factor of degree $\ell$ leaves a map $a$ of degree $q^i t$ with $\widehat a\bar a=\beta/\ell$. Here are the details bounding the remaining choices uniformly in the rational vertices.

* If $t=1$, the map $a$ has bounded degree. There are $O_q(1)$ choices up to the bounded choices of rational model of its target and isomorphism.
* If $t=\ell'$ and $\ell'\nmid\beta/\ell$, the $\ell'$-kernel of $a$ is recovered from the dual of $\beta/\ell$ modulo $\ell'$. On the shortest line it has only the bounded possibilities from the fixed quadratic order. The remaining $q$-part of the kernel has boundedly many choices.
* If $t=\ell'$ and $\ell'\mid\beta/\ell$, the image of $a$ modulo $\ell'$ is Frobenius-stable, since $a$ has degree exactly divisible by $\ell'$. Factor off a rational last $\ell'$-isogeny as before. Its source is the target of a map out of $E_x$ of bounded degree $q^i$, and it has only two possible rational $\ell'$-lines at most.

In all cases the first $\ell$-line is recovered from $a$ and the rational final factor of degree $\ell$ as in §4. In the shortest-line case the total number of discarded $\ell$-lines is $O_q(1+Q_R)$ for each $\ell$. This remains true even though the target of $a$ is only specified up to geometric isomorphism, by the bounded twist count. In the off-line case there are $O_q(1)$ discarded lines per tuple. This proves (6).

**Rational rank consequence (proved).** Let $P_i\in X_{\rm ns}^+(p)(\mathbf Q)$ have pairwise distinct rational reductions $x_i$, with no bound on the number $k$ of points. Use the two fixed primes $q,q'$ and the specialization test (1) of [the independent rational Hecke traces argument](R2119-independent-rational-hecke-traces-at-every-large-level.md). For each $i$ let $\mathcal P_i$ be the surviving prime set from (6) for both tests, withholding just one further good prime $t$ at $x_1$. Thus $|\mathcal P_i|\gg R/\log R$ uniformly, and at the second scale one can take the common interval with just $t$ deleted. Then the classes
$$
                P_i-P_1\ (i>1),\qquad (T_\ell-\ell-1)P_i
                            \ (\ell\in\mathcal P_i)                 \tag{7}
$$
are independent modulo torsion.

In fact, write a hypothetical torsion relation as
$$
              C=\sum_i b_iP_i+\sum_{i,\ell} a_{i\ell}
                         (T_\ell-\ell-1)P_i,\qquad\sum_i b_i=0.
$$
As in that argument, $q^h(T_q-q-1)C$ is principal for some $h$, and similarly with $q'$. Its formal trace on the withheld composite endpoint for $(x_1,t)$ is zero. On that for $(x_i,\ell)$ the coefficient is $q^h w_{x_i}a_{i\ell}$. Both vertices are nonspecial since they are nonrational. Applying the specialization test modulo $p-1$ for both fixed primes gives
$$
                           p-1\mid w_{x_i}a_{i\ell}.
$$
Multiply the principal test by six. All contributions involving any $a_{i\ell}$ now vanish coefficientwise modulo $p-1$. Compare the withheld composite endpoint to the private **single** $q$-endpoint $y_{x_i}$. Its remaining coefficient is $6q^h w_{x_i}b_i$, so both tests give $p-1\mid6w_{x_i}b_i$. All indices are squarefree throughout. Every coefficient is therefore divisible by $(p-1)/\gcd(p-1,36)>1$, contradicting primitivity. This proves (7) and gives the lower bound $\gg_\epsilon k p^{1/4-\epsilon}/\log p$ on the rational free rank for $k$ such points.
