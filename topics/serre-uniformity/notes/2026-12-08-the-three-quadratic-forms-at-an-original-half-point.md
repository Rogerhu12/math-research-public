# Local signs and effective support bounds for a half of an original point

Write $P=p^h$ with $p>37$, let $u,v$ be unequal coprime positive $P$th powers prime to $6$, and let $H=\max(u,v)$. On $C:y^2=x^3-3S^2x+2S^2D$, where $S=u^2-v^2$ and $D=u^2+v^2$, distinguish $P_-=(-S,2uS)$ and $P_+=(S,2vS)$. The two endpoints can be interchanged in every assertion by exchanging the points. Define the full positive prime-power product
$$
 V_{-2}=\prod_{\substack{q^a\Vert v\\(-2/q)=1}}q^a.
$$
A rational half of $P_-$ requires
$$
       H\le9\sqrt3\,V_{-2}^{\,2},\qquad
       (3/q)=1\quad(q\mid u).                                      \tag{1}
$$
It also bounds both endpoints effectively in terms of any one of three sets of primes: the prime divisors of $u$, the prime divisors of $v$ at which $-2$ is a square, or the prime divisors of $v$ at which $6$ is a square. There is no bound on the number of primes in the other sets. An initially assigned finite superset suffices. These conclusions about divisibility of $P_-$ require only the indicated endpoint powers and coprimality.

## Three rational quadratic forms

Use the [rational tangent calculation](2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md). A half gives coprime integers $c,d$ and three forms
$$
 A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,\quad L=c^2-3d^2,\qquad v/u=|AB|/L^2.
$$
The forms are pairwise coprime outside $6$. Write $e=v_2(L), j=v_3(L)$, each zero or one, and $\delta=2^e3^j$. Then $u=(L/\delta)^2,\ v=|AB|/\delta^2$. More exactly, for positive pairwise coprime $X,Y,Z$ prime to $6$ there are signs in
$$
 A=2^e3^{2j}X^P,\qquad B=\pm2^eY^P,\qquad L=\pm2^e3^j Z^P.       \tag{2}
$$
Indeed if $2\mid L$ both $c,d$ are odd and $A,B$ have valuation one; if $3\mid L$ then $3\mid c$, $3\nmid B$ and $v_3(A)=2$ by $3\nmid v$. Outside $6$ use the valuations of $v$ and $u$; $P$ is odd, so $P\mid 2v_q(L)$ gives $P\mid v_q(L)$.

A prime $q\ge5$ dividing $A,B,L$, respectively, has $-2,6,3$ a nonzero square modulo $q$, respectively: use the three presentations $(c+d)^2+2d^2,(c-d)^2-6d^2,c^2-3d^2$. Thus $X^P\mid V_{-2}$. To prove the size assertion, put $x=c+d$, $z=\sqrt2d$. Then
$$
  A=x^2+z^2,\quad L=x^2-z^2-\sqrt2 xz,\quad B=x^2-z^2-2\sqrt2 xz .
$$
The two symmetric matrices have eigenvalues $\pm\sqrt{3/2}$ and $\pm\sqrt3$, respectively. It follows that $u\le(3/2)(A/\delta)^2$ and $v\le\sqrt3(A/\delta)^2$. Since $A/\delta=3^jX^P$, (1) follows.

In particular, if each prime of $v$ is inert in $\mathbf Q(\sqrt{-2})$, then $H<16$ is necessary for a half. With $u,v$ as here and $H>1$ this is impossible. If both endpoints have this property then neither point is twice a rational point. One can take arbitrarily many prime factors on both sides all congruent to $23\bmod24$. On these primes both $3$ and $6$ are squares; a single such pole does not give the older nonsplit-component test or the obstruction requiring both $6,-2$ to be nonsquares at that pole. For a fixed $p\equiv2\bmod3$ the congruence $q\equiv-1\bmod P$ can be imposed at the same time. Both endpoints may be chosen square and $v_2(S)\ge9$ by taking exponents divisible by $256P$. This realizes the divisibility obstruction on the parameter family. It imposes no conclusion on whether those curves had passed the other conditions for an exceptional image.

For the effective assertion, enlarge each selected set by $2,3$ and the infinite place, writing $T$ for the result and $\mathcal O_T$ for its ring of rational $T$-integers. The following identities follow from $A^2=3B^2-8BL+6L^2$:
$$
\begin{aligned}
 3(B/L)^2-8B/L+6&=(A/L)^2,\\
 6(L/B)^2-8L/B+3&=(A/B)^2,\\
 3-((3B-4L)/A)^2&=2(L/A)^2.
\end{aligned}
$$
Use the first equation for the support of $u$, the second for the indicated $6$-residue support, the third for the $-2$-residue support. In order these are $f(r)=b\,s^{2P}$ with
$$
 s=X/Z,\ X/Y,\ Z/X;\quad
 b=3^{2j},\ 3^{4j},\ 2\cdot3^{-2j},
$$
all in $\mathcal O_T$, with $b$ selected from a fixed finite set. Each quadratic $f$ has two simple roots. For $s\ne1$ the positive rational number $s$ is neither zero nor a root of unity. Bérczes, Evertse and Győry, Theorems 2.3 and 2.1, first bound $2P$, then the logarithmic heights of $r,s$ effectively in terms of $T$ and the fixed polynomials and coefficients. The hypotheses allow $s$ to be a nontrivial $T$-unit. Since the displayed numerator and denominator of $s$ are coprime positive integers, their values are bounded and (2) and the quadratic identity recover all three forms, up to the displayed finitely many signs and small factors. If $s=1$ those two coprime integers are both one, leaving bounded $A$ or bounded $A,L$; the positive definite bound then bounds $H$. In this last case $H>1$ bounds $P$ as well. [Primary paper, equations (2.3), (2.4), (2.7)](https://arxiv.org/pdf/1301.7168#page=4).

More explicitly, with $L_T$ the product of the rational finite primes in $T$, the displayed estimates give $P\ll L_T^{C}$ and $\log\log(3H)\ll L_T^{C}$ with absolute effective constants after increasing $C$. Indeed $|T|\log(2|T|)\ll\log(2L_T)$ from the product of distinct primes, and the number field, degrees and coefficient heights are fixed. Thus the effective conclusion controls the height of the other endpoint even when its support and all endpoint valuations are allowed to change.

## The residual prime and the choice of branch

Now impose the actual first-layer Tate congruence $q\equiv\chi_{-3}(q)\pmod p$ at every pole $q\mid uv$. Each of $X^P,Y^P,Z^P$ is congruent to $1$ or $-1$ modulo $p^{h+1}$. If the original representation gives the depth-$h$ Tate congruence modulo $P$, the modulus here is $p^{2h}$. Write $k=h+1$ in the first case, $k=2h$ in the second. The two cases use separate original hypotheses.

For $j=0$, substitution of (2) in $(A/L)^2=3(B/L)^2-8B/L+6$ forces $B/L\equiv1\bmod p^k$; the opposite choice gives $17$ instead of $1$. Since $B-L=-2d(c+d)$, either $p^k\mid d$ or $p^k\mid(c+d)$, and these possibilities are disjoint. The exact identities
$$
 \frac{AB}{L^2}-1=-\frac{8d^3(2c+3d)}{L^2},\qquad
 \frac{AB}{L^2}+1=\frac{2(c+d)^3(c-3d)}{L^2}
$$
now give $3\mid v_p(S)$ and $v_p(S)\ge3k$. Also $3\nmid L,AB$ and $A\equiv c(c-d)\pmod3$, so $d$ or $c+d$ is divisible by $3$. In the corresponding identity the remaining linear factor is a unit, giving $3\mid v_3(S)$. For $j=1$, the same substitution forces $3B/L\equiv-1\bmod p^k$; the other sign would give $11/3$ instead of $9$. Factoring $3B+L=2(2c+3d)(c-3d)$ shows that one of the two simple factors vanishes modulo $p^k$. They cannot both vanish because $p\nmid6$ and $(c,d)=1$. Thus a half with $v_p(S)<3k$ or $3\nmid v_3(S)$ must use precisely this second branch with $v_3(A)=2$. This branch remains a genuine possibility in the argument.

Each applicable obstruction can be inserted into the original two-point descent. For square endpoints, two excluded halves give distinct nonzero classes since the product class is nonzero by the separate rank-zero calculation of R2095. At $v_2(S)\ge8$ this gives two independent ordinary unramified quadratic extensions of the cubic two-division field. If the actual comparison field matches and $v_2(S)\ge9$, both classes belong to the genuine two-Selmer group of the comparison curve. In particular a comparison group of dimension at most one rules out matching in the all-$23\bmod24$ family, and the genuine nonmatched conductor bound of R2114 applies. These implications leave the arbitrary-support, large-conductor branch open in general.
