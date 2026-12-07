# A quadratic Jacobi sum on the full two-variable native $E_{24}$ translation

Use the rational $j=0$ model $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and the [original level-$72$ divisor](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Write $A=E'[72]$, $m_T=w(T)+w(T)^{-1}$ on its $\mathcal O_K$-primitive points, zero elsewhere. The six consecutive rotated orbits carry $(2,1,-1,-2,-1,1)$, each with $432$ points. Thus $m_{-T}=-m_T$. Let $\operatorname{div} U=\sum m_T[T]$, $U(O)=1$. We use the two distribution identities $[2]_* m=[\sqrt{-3}]_* m=0$. For the Weierstrass function $W=y^2/x^3$ define the rational function
$$
 \mathcal D(P,B)=\prod_{T\in A}\big(W(P-T)-W(T+B)\big)^{m_T}.
$$
It has the exact identity
$$
 \mathcal D(P,B)=\frac{U(P)^3}{U(B)^3}
 \prod_{\epsilon=\omega,\omega^2} U\left(\frac{P-\epsilon B}{1+\epsilon}\right). \tag{1}
$$
In particular $\mathcal D(P,O)=U(P)^4$, and restricting the rational function to $B=-P$ after cancelling the common factor gives $U(P)^8$.

Indeed the quotient of $E'$ by the six origin-preserving automorphisms is given by $W$. The six simple graphs in the generic zero divisor of a single difference are $P=(1+\epsilon)T+\epsilon B$. For $\epsilon=-1$ the coefficient is $\sum m_T=0$, for $\epsilon=1$ it is the pushforward by $2$, and for the two primitive sixth roots it is a pushforward by an associate of $\sqrt{-3}$. The other two give the displayed graphs with unit denominators. The vertical poles before summing are the two translates of the nonzero points in $E'[\sqrt{-3}]$, each of order three. The complete sum of their translates has coefficient $3m$ in $P$ and $-3m$ in $B$, by the same three-term distribution and oddness. Thus the quotient in (1) is a constant on the proper surface. At a generic $P=B$, the terms $T,-T$ on the left have quotient $-1$. The number of such pairs with odd weight is $864$. On the right the two arguments are negatives of one another. Both values are $1$. At $B=O$ the two unit pullbacks contribute one further $U(P)$, from $-\omega-\omega^2=1$ on the two original character lines. On $B=-P$ both arguments equal $P$. This evaluation uses the whole rational function, including the diagonal zeros of each separate factor.

Fix an inert $p>3$, $q=p^2$, $M=q-1$, a generator $S\in E'[p]$, and $\vartheta:\mathbf F_q^\times\to\mu_M$ the Teichmüller character. For a function $f(a)$ write $e_1 f=M^{-1}\sum_a\vartheta(a)^{-1}f(a)$. All evaluations of (1) on $p$-torsion are units at $p$ for sufficiently large $p$, including repeated or opposite arguments. Put $s=M/2$, $r=1-s$ in $\mathbf Z/M$. Then exactly
$$
 \frac1{M^2}\sum_{a,b\in\mathbf F_q^\times}
 \vartheta(a)^{-r}\vartheta(b)^{-s}\log_p\mathcal D(aS,bS)
   =\frac{J}{M}\,e_1\log_p U(aS),\qquad
 J=\sum_{x\in\mathbf F_q}\vartheta(x)^{M/2}\vartheta(1-x).
 \tag{2}
$$
Nontrivial multiplicative characters are extended by zero at zero. In (1) the two separate-coordinate terms vanish on summing the other variable. For each mixed argument $ca+db$ with $c=(1+\epsilon)^{-1}$ and $d=-\epsilon c$, the term with zero argument vanishes because $\log_p U(O)=0$. On every nonzero sum, scaling both variables by their sum gives the Jacobi sum $J(\vartheta^{-r},\vartheta^{-s})$. The scalar from $c,d$ is $c^r d^s=c$ because $6\mid s$. The two $c$ sum to $1$. Finally $J(\chi,\chi\vartheta^{-1})=J(\chi,\vartheta)$ for $\chi=\vartheta^s$. Substitute $x=t/(t-1)$ and use $\chi(-1)=1$.

The first correction to $J$ sees the ordinary rational Fermat quotient $q_p(2)=(2^{p-1}-1)/p$:
$$
 J\equiv-2p^2(1+2p\,q_p(2))\pmod {p^4}. \tag{3}
$$
For a Teichmüller unit $z$, $(1-z)^{p^4}$ agrees with its residue's Teichmüller lift modulo $p^4$, including $z=1$. Summing its binomial expansion gives $M\sum_{j\equiv s\bmod M}\binom{p^4}{j}$, with positive signs since $s$ is even. For $p\nmid j$ the binomial vanishes modulo $p^4$. For $v_p(j)=1$, put $j=p(s+tM)$, $0\leq t<p$, omitting the single multiple of $p$ in the parentheses. Dividing those binomials by $p^3$ gives $-1/(s+tM)$ modulo $p$, whose sum is zero. Only $j=p^2s$ remains. In
$$
 \binom{p^4}{p^2s}/p^2=-\frac1s\prod_{i=1}^{p^2s-1}(1-p^4/i)
 \equiv 2(1-p H_{(p-1)/2})\pmod {p^2},
$$
only the $i$ divisible by $p^3$ contribute to the product. Lastly $H_{(p-1)/2}\equiv-2q_p(2)\pmod p$, by summing $\binom pi/p\equiv(-1)^{i-1}/i$ for $0<i<p$. Since $M\equiv-1\bmod p^2$, this proves (3).

Both (2) and (3) hold without an assumption on usual $\Sha$. They locate $q_p(2)$ in the first correction to the scalar multiplying the complete native readout. A horizontal non-Wieferich theorem for $2$ controls this scalar correction. To obtain a horizontal statement about the elliptic curve would require an independent value of the left side of (2).

As a check, direct summation in $(\mathbf Z/p^4)[\omega]$ at $p=5,11,17,23$ gives $J=325,2420,78030,11109$ respectively in the rational coefficient, and zero in the $\omega$ coefficient. The congruence above is proved for every good inert $p$, independently of this check.
