# A fixed two-torsion and three-torsion differential on the rank-two curve at every base-two non-Wieferich prime of good reduction

Let $b=37$, $E_b:y^2=x^3+b^3$, $E_0:y_0^2=x_0^3+1$, and use $\eta_b=dx/(2y)$ and $\eta_0=dx_0/(2y_0)$. The curve $E_b$ is the rank-two curve 49284.e4. For instance its two independent rational points are $(407,8214)$ and $(11,228)$; see the [conductor table](https://www.lmfdb.org/EllipticCurve/Q/49284/) and the [original conductor calculation for the two rank-two twists](2026-12-07-the-ordinary-katz-square-and-full-selmer-bound-for-both-rank-two-lines-at-thirty-seven.md).

Take the following single rational function on $E_b$:
$$
 U_b=\frac{x^2-bx+4b^2}{x(x-2b)}.
$$
It has poles only at six-torsion points. Write $\mathcal D U(P)=U([4]P)-2U([2]P)+U(P)$, and let $p>7$, $p\ne37$. For an inert $p$ in $K=\mathbb Q(\sqrt{-3})$ set $Q=p^2$, $\pi=-p$. For a split $p$ set $Q=p$ and choose the CM integer $\pi$ acting as the Frobenius of the reduction of $E_b$ with $v_p(\pi)=1$. Use the strict Lubin–Tate coordinate $Y$ with tangent normalized by $\eta_b$ in which $[\pi]Y=\pi Y+Y^Q$. Such a coordinate is the strict comparison with the Lubin–Tate series of $\pi$: on a parameter over the residue field $[\pi]$ reduces to $Y^Q$, and its linear coefficient is $\pi$. In the inert case $\operatorname{Frob}_p^2=[-p]$. Write $d=p-1$, $M=Q-1$, $q_p(2)=(2^{p-1}-1)/p$, $\chi=(37/p)$, and $a_p^0=p+1-\#E_0(\mathbb F_p)$. Then the complete single coefficient on that fixed rank-two curve satisfies
$$
 [Y^{d+2M}](\mathcal D U_b)=
 \begin{cases}
 2\chi\,q_p(2)^2,&p\text{ inert},\\
 2\bar\pi^2\,\chi(1-a_p^0)q_p(2)^2,&p\text{ split}
 \end{cases} \pmod p.                                               \tag{1}
$$
In particular it is nonzero for every such base-two non-Wieferich prime, and hence for infinitely many primes by [Bachmann, main theorem](https://www.henrikbachmann.com/publications.html). The degree $d+2M$ is determined by the local height; no restriction on which of these primes split in $K$ is needed.

## The lower coefficient in both heights

On $E_0$ put $f=(y_0-x_0-1)/(y_0-1)$ and $D_0=d/\eta_0$. The line in its numerator meets $E_0$ at $(-1,0),(2,3),(0,1)$ and the denominator is tangent with multiplicity three at $(0,1)$. These are torsion points: $(0,1)$ has order three, $(-1,0)$ has order two and the three collinear points sum to $O$. At the origin $f=1+z+O(z^2)$ in the logarithmic coordinate. The even part $U_+=(D_0\log f(P)+D_0\log f(-P))/2$, where the derivative is taken before evaluation at $-P$, satisfies
$$
 U_+\eta_0=\tfrac12 d\log (f/(f\circ[-1])),\qquad U_+(O)=1.
$$
Direct use of $y_0^2=x_0^3+1$ gives $f/(f\circ[-1])=(x_0^2-1-y_0)/(x_0^2-1+y_0)$, hence $U_+=(x_0^2-x_0+4)/(x_0(x_0-2))$.

Write $c=\sqrt b$ and $\phi:E_b\longrightarrow E_0$, $(x,y)\mapsto(x/b,y/c^3)$. Then $\phi^*\eta_0=c\eta_b$ and $\phi^*U_+=U_b$. As Cartier fixes logarithmic differentials, reduction outside the indicated bad primes gives
$$
 C(U_b\eta_b)=c^{1-1/p}U_b\eta_b,\qquad U_b(O)=1 .
$$
The $p$th power of this transformed coefficient at $O$ in the normalized tangent is $c^{p-1}=\chi\bmod p$. The formal logarithm in $Y$ has first nonlinear term $Y^Q/(\pi-\pi^Q)$, as follows by comparing degrees $Q$ in $\ell(\pi Y+Y^Q)=\pi\ell(Y)$. Its derivative is the normalized $\eta_b/dY$. Thus the coefficient in degree $p-1$ of $\eta_b/dY$ vanishes at an inert prime, and is $p/(\pi-\pi^p)\equiv\bar\pi\bmod p$ at a split prime, with zero intermediate coefficients in both cases. Reading the Cartier transform at $O$ therefore gives
$$
 [Y^{p-1}]U_b=
 \begin{cases}
 \chi,&p\text{ inert},\\
 \chi-\bar\pi=\chi(1-a_p^0),&p\text{ split}.
 \end{cases}
$$
Here $\bar\pi\equiv a_p(E_b)=\chi a_p^0$. For $p>7$, $a_p^0\equiv1\bmod p$ would give $a_p^0=1$ by Hasse's bound, and $\#E_0(\mathbb F_p)=p$. This is impossible because $E_0$ has rational six-torsion with good reduction.

## The two transitions

The [three-coefficient calculation](2026-12-07-the-terminal-lubin-tate-curvature-of-a-fixed-dyadic-second-difference.md) applies with $M=Q-1$ and the coefficient $\alpha$ of $Y^Q$ in $[2]Y$ given by $\alpha/2=(1-2^M)/(\pi-\pi^Q)$. Its reduction is $q_p(2)$ for $\pi=-p$, and $-\bar\pi q_p(2)$ for split $p$. On exponents $d,d+M,d+2M$ the diagonal of $T_2-I$ is zero. When $d=M$ the constant term is also in this residue class, but any pullback fixes constants and it contributes to none of the positive degrees. The two successive transitions multiply to $d(d+M)(\alpha/2)^2=2(\alpha/2)^2\bmod p$. Substitution of the lower coefficients gives (1).

All the poles used in this construction pull back from $E_0[6]$. The character primitive at $37$ in the original ordinary and signed Selmer comparisons uses $37$-division marks as well. Transport of $U_b$ through $\phi$ gives the fixed even six-torsion source above, and in particular introduces no such primitive residue character. Formula (1) is an unconditional nonvanishing of a fixed elliptic expression on the given rank-two curve; applicability to the usual primary Tate–Shafarevich group still requires a comparison with the original primitive arithmetic coefficient.

## Both genuine six-torsion characters and the primitive trace at $37$

Write $x=x_0$ on $E_0$. The two character projections of $U_+$ that can contribute to the exponent $p-1$ are
$$
 B_0(P)=\tfrac13\sum_{v\in\mu_3}U_+([v]P)
       =\frac{x^3+4}{x^3-8},\qquad
 B_1(P)=\tfrac13\sum_{v\in\mu_3}v^{-1}U_+([v]P)
       =\frac{6x}{x^3-8}.
$$
Indeed $U_+=1-2/x+3/(x-2)$, $x([v]P)=v x(P)$ for $v\in\mu_3$, and the common denominator $x^3-8$ gives the two expressions. The eigencharacters under $P\mapsto[v]P$ are respectively $1$ and $v$. At split primes only the first can contribute, and at inert primes only the second, since the strict parameter is equivariant under the Teichmüller units and $p-1$ is respectively zero or one modulo three. The same holds at $d+2M$.

The poles of both functions are precisely the six primitive points of $E_0[2\delta]$, where $\delta=\sqrt{-3}$. They are $[\nu](2,3)$ with $\nu\in\mu_6$. In the normalized differential the residues of $B_0\eta_0$, $B_1\eta_0$ there are $\nu/6$, $\nu^{-1}/6$ respectively. This follows from $D_0(x^3-8)=6x^2y$ and $(x,y)([\nu]P)=(\nu^{-2}x,\nu^{-3}y)$. Thus these are the two authentic base six-torsion residue characters. Cartier commutes with translations and endomorphisms. Since $C(U_+\eta_0)=U_+\eta_0$,
$$
 C\big(U_+([v]P)\eta_0\big)=v^{1-1/p}U_+([v]P)\eta_0 .
$$
It follows that both $B_i\eta_0$ are fixed by Cartier when $p$ splits and are exchanged when it is inert.

Take the actual quadratic $37$-component $\kappa^3$ of the original twist and form
$$
 T_{37}B_i(P)=\sum_{s\in(\mathcal O_K/(37))^\times}
          \kappa^3(s)\,B_i(P+T_s)
$$
in a fixed CRT marking with $T_s$ the corresponding primitive $37$-division point. This quadratic character is nontrivial on each split component; its sum vanishes. It is trivial on $\mu_6$, equivalently it is the quadratic symbol of the norm. CRT signs, or a change of base generator, can multiply the comparison by a fixed nonzero character value. The two resulting differentials are the actual conductor-$2\delta\,37$ ordered weight-one zeta sum of the rank-two twist $E_b$ and its inverse residue-character sum, up to constants of proportionality. To check the holomorphic ambiguity, on the base conductor write each $B_i$ as the completed-zeta sum with the six displayed residues plus a constant. This follows by comparing all poles; the linear terms cancel because the residues sum to zero. After translation and $\kappa^3$ summation the additive constant vanishes. The remaining double torsion sum is exactly the CRT expansion of the indicated character. In particular $(T_{37}B_0)(O)=0$ by the original zero central value of $E_b$ in the [fixed native conductor formula](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md).

At split primes $C((T_{37}B_0)\eta_0)=(T_{37}B_0)\eta_0$. Both the origin value so obtained and the correction from the degree-$p-1$ coefficient of $\eta_0/dY$ are zero. Thus $[Y^{p-1}]T_{37}B_0=0$. At inert primes $C((T_{37}B_1)\eta_0)=(T_{37}B_0)\eta_0$, since $\kappa^3$ takes values in $\{\pm1\}$. Here $\eta_0=dY$ after reduction and the same zero origin value gives $[Y^{p-1}]T_{37}B_1=0$. The finite trace preserves the $\mu_3$ eigenspaces. Consequently the actual $37$-primitive trace of the source in (1), transported to $E_0$ and then taken in its contributing six-torsion character, has **zero** dyadic second-difference coefficient in both local heights. This establishes exactly where the nonzero quantity in (1) is lost upon passing to the original arithmetic marking.