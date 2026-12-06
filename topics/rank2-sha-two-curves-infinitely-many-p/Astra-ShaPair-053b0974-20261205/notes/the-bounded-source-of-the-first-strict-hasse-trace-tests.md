# Which coefficients the first trace bounds see in the strict Hasse family

**Proved scope statement for the first trace bounds.** Neither the higher group-ring conditions nor the required infinitude is asserted here.

Keep the local notation of [R105](../results/R105-the-original-gaussian-group-matrix-at-the-second-division-level.md), put $m=p^2-1$, $q=p^2$, and fix $2\le r\le D$ independently of $p$. Take $p>4r+11$. For the original $g=\partial\log f$ put $g_0(X)=m^{-1}\sum_{\delta\in\Delta}g([\delta]X)$. On the strict Lubin--Tate disc, write $P\oplus Z$ for formal addition and put $G_j=t_1^j[Z^j]g_0(T_2\oplus Z)$ for $1\le j<q$.

The raw operator is $t_1^j e_{-j}[Z^j](\partial\log u)(T_2\oplus Z)$. The addition law is integral. Since $[\gamma]$ commutes with $\Delta$, its strict series is $\gamma Z+O(Z^q)$. Thus precomposition by $\gamma\in1+p\mathcal O$ acts on this operator exactly by $\gamma^{j+1}[\gamma]_H$. The tame scalar is $\omega$. The raw row is in $\mathfrak p_F^{j+1}$, since its possible $t_2$-exponents are $m-j$ modulo $m$ and $v_L(t_1)=q$. Applying the original maximal-minor expansion as in R105 gives
$$
            G_j\in(p,I_H)^{r-1}\mathfrak p_F^{j+1}.
$$
These are divided Hasse derivatives; for $j<q$ their flat-coordinate expression is $t_1^je_{-j}\partial^{j+1}\log f(T_2)/j!$. Their integrality comes from addition on the disc.

For each order-$p$ line $J\le H$, set $j=kp+c$ with $0\le c<p$, and $a_j=\lfloor(j+1+2(p-1))/p\rfloor=k+1+\mathbf1_{c>0}$. The trace ideal and the wild break of $F^J/K$ give
$$
        v_F(\operatorname{Tr}_{J}G_j)\ge b_j=p(a_j+r-1).             \tag{1}
$$
We determine the source dimension seen by the *nontrivial characters of the set of lines* in these lowest-valuation estimates. This statement concerns (1); it does not bound the full higher group-ring conditions on $G_j$.

Identify $J$ by the translates of $T_2$ by points of coordinates $\lambda a t_1$, $a\in\mu_{p-1}\cup\{0\}$. The $p+1$ different $\lambda^{p-1}$ constitute $\mu_{p+1}$. For the character $1\le e\le p$ Fourier summation of (1) over those lines kills the constant term and gives valuation at least $b_j$ for
$$
 (p-1)\sum_{\substack{i=(p-1)\ell>0\\\ell\equiv e\bmod p+1}}
  t_1^{j+i}[X^iZ^j]g_0(T_2\oplus (X\oplus Z)).                     \tag{2}
$$
This is just summation of the Taylor series over the *actual* order-$p$ points. Only the first index $i=(p-1)e$ can matter for (1). The next increases $i$ by $m$; all mixed coefficients are integral, and $v_F(t_1^{j+i+m})=(j+i+m)q/m>b_j$. Even the first term is already deep enough whenever $e>r+1$.

Write $n=j+(p-1)e$, with $e\le r+1$. For $n<q$ the term in (2) divided by $p-1$ is exactly $\binom nj G_n$, since $X\oplus Z=X+Z+O_{\deg\ge q}$. If $c\ge e$, there is a carry in the lowest digit. Multiplication by $p$ then supplies more than the extra valuation in (1). If $c<e$, the low digit of $n$ is $p-(e-c)$. If $q\le n<2q-1$, write the strict logarithm as $Z+\lambda_q Z^q+O(Z^{2q-1})$ with $v_p(\lambda_q)=-1$ (compare its composition with $-pZ+Z^q$). Here $i,j<q$, so the $X^q$ and $Z^q$ terms of the first nonlinear correction cannot enter. Coefficient comparison now gives exactly
$$
 \binom nj\{G_n-p\lambda_q(n-m)G_{n-m}\},
$$
where the same definition of $G_n$ is used beyond $m$ in this identity. There is at least one base-$p$ carry. The $G_n$ part, including the at-least-one-carry binomial factor, is automatically deep enough: its series is integral, has the factor $t_1^n$, and multiplication by $p$ adds $q$ to $v_F$. If $c\ge e$ there are two carries and the other part is also automatically deep enough. For $c<e$ its only possible further constraint is on $G_{n-m}$. Its low digit is $p-(e-c)+1$ unless $p\mid n-m$, in which case the extra scalar $n-m$ makes the constraint automatic.

For example $j=kp+1$, $e=2$, $n=(k+2)p-1<q$ give $v_F G_n\ge(k+r+1)p$, against the raw $n+1=(k+2)p$. Although the number of such $j$ grows with $p$, the entire set of nonautomatic tests just identified reads at most $(r+4)(r+1)$ residue-field coefficients of the same old analytic source. To see this, for $1\le n'<q$ write $s=t_2^m$ and expand
$$
 G_{n'}=(s-p)^{n'}\sum_{u\ge1}
    [X^{um-n'}Z^{n'}]g_0(X\oplus Z)\,s^u .
$$
The extra valuation called for in (1), after removing the known initial power $(s-p)^{n'}$ and any scalar, is less than $(r+3)p<q$. Thus only the reductions of coefficients with $u\le(r+3)p$ can matter. In characteristic $p$, choose a strict tame-linear coordinate $y$ with $dy$ equal to the invariant differential: the supersingular Cartier operator kills this differential, so termwise integration is possible, and projection to the first $\Delta$ character retains its differential. Its change from the strict coordinate begins in degree $q$. Consequently, for $n'<q$, the Hasse derivative in the shift is unchanged and the base parameter is replaced by a uniformizer with the same order filtration. In this coordinate $X\oplus Z=X+Z+C(X^p,Z^p)$, by differentiating in both arguments. Write the original tame projection as $\sum_{u'\ge0}a_{u'}y^{u'm}$. Its contribution to the displayed mixed coefficient requires $u'\le u$ and $(u'm\bmod p)\ge(n'\bmod p)$, since fewer than $p$ factors of $X+Z+C(X^p,Z^p)$ can supply at most as many copies of the linear $Z$ and all other powers of $Z$ are multiples of $p$. Every surviving low digit $n'\bmod p$ is at least $p-(r+1)$. Hence only $1\le u'\bmod p\le r+1$ among $u'\le(r+3)p$ are read. This proves the stated bound. The trivial line character and higher digits of the full group-ring congruences have not been used.