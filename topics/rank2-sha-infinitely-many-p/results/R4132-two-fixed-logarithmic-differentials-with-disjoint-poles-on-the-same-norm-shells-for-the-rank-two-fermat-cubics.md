# R4132 — Two fixed logarithmic differentials with disjoint poles on the same norm shells for the rank-two Fermat cubics

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-fixed-logarithmic-differentials-with-disjoint-poles-on-the-same-norm-shells-for-the-rank-two-fermat-cubics.md)。以下保留全部证明正文。

# Two fixed logarithmic differentials with disjoint poles on the same norm shells for the rank-two Fermat cubics

Let $K=\mathbf Q(\sqrt{-3})$, $\omega^2+\omega+1=0$, and $\mathcal O=\mathbf Z[\omega]$. In [the complete cubic trace](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md), the two actual first derivatives for $n=19,37$ use shells $9N(A)+N(B)=np^k$ with a projective cubic weight at $n$. Both can instead be evaluated on the same shells of norm $p^k$. For a specified common residue class at $3$ their angular integrands have nonzero logarithmic differentials with disjoint poles, all independent of the study prime.

## A common integral quaternion shell

Put $\mathcal R=\mathcal O+\mathcal O j$, where $j^2=-1$ and $jt=\bar t j$ for $t\in K$. Its norm is $N(a+bj)=N(a)+N(b)$. The order is left and right norm-Euclidean. In either division algorithm approximate the two complex coordinates of the quaternion quotient by Eisenstein integers. Their lattice has covering radius $1/\sqrt3$, so the remainder has norm at most $2/3$ times that of the divisor. Every left and right ideal is principal, and the units are exactly $\mu_6\cup\mu_6j$.

At a split prime $l$, identify $\mathcal R\otimes\mathbf Z_l=M_2(\mathbf Z_l)$ using
$$
 a+bj\longmapsto
       \begin{pmatrix}a_+&b_+\\-b_-&a_-\end{pmatrix}.                    \tag{1}
$$
The two components come from $K\otimes\mathbf Q_l$; (1) preserves multiplication and norm. The line in the cubic trace is the row space of the matrix of $3A+Bj$ modulo $n$. For each $L\in\mathbf P^1(\mathbf F_n)$ the quaternions whose rows lie in $L$ modulo $n$ form a left ideal $I_L$ of index $n^2$. If $I_L=\mathcal R t$, right multiplication by $t$ has determinant $N(t)^2$, hence $N(t)=n$. There are twelve generators, differing by left units. Each quaternion $x$ of norm $np^k$ has a unique nonzero row line modulo $n$, and exactly twelve decompositions $x=yt$ with $N(t)=n$, $N(y)=p^k$. Conversely any such pair gives this quaternion and its line equals that of $t$, since $y$ is invertible at $n$.

Use the native branch with trivial finite half-twist. For $y=a+bj$ and $t=d+ej$ put
$$
 U_t(y)=ad-b\bar e,\qquad V_t(y)=ae+b\bar d,\qquad
 R_t(z)=\frac{dz-\bar e}{3(ez+\bar d)}.                                 \tag{2}
$$
Write $w_n(t)$ for $\xi_n(L(t))$, using the cubic projective weight, extended by zero at the coordinate axes. The condition at $3$ is $U_t(y)=0\bmod3\mathcal O$. Thus the unnormalized traced coefficient is exactly
$$
 \frac{9\xi_n(3)^{-1}}{36\cdot12}
 \sum_{Ny=p^k}\ 
 \sum_{\substack{Nt=n,\ 3\mid U_t(y)\\p\nmid N(U_t(y)V_t(y))}}
             w_n(t)\frac{\log_p R_t(a/b)}{\log_p(1+p)}.                   \tag{3}
$$
Zero weights are discarded and $(a:b)$ may be used projectively. This follows by substituting $x=3A+Bj=yt$ in the complete trace, retaining both integrality tests at $p$. The outer shell is identical for the two choices of $n$.

For $c\in\mathcal R/3\mathcal R$ of norm one, let $\mathcal T_n(c)$ consist of the norm-$n$ elements with $U_t(c)=0\bmod3$ and $w_n(t)\ne0$. Before the finitely many $p$-local deletions, the logarithmic differential of the inner sum is
$$
          \Omega_{n,c}(z)=\sum_{t\in\mathcal T_n(c)}
                                         w_n(t)\,d\log R_t(z).           \tag{4}
$$
It is defined over $K$. One common $c$ has both $\mathcal T_{19}(c)$ and $\mathcal T_{37}(c)$ nonempty. Take
$$
 t_{19}=1-\omega+4j,\qquad t_{37}=2(1-\omega)+5j,\qquad
                           c=j\overline{t_{19}}\pmod{3\mathcal R}.         \tag{5}
$$
The last bar denotes quaternion conjugation. The norms are $3+16=19$ and $12+25=37$, and $t_{37}\equiv-t_{19}\bmod3$. Thus $ct_{19}\equiv19j$ and $ct_{37}\equiv-19j$. Both $w_n(t_n)$ are nonzero since the norms of the two components of $t_n$ are positive and less than $n$.

## Private poles and the local exceptions

For $t=d+ej$ of norm $n$ and nonzero weight, $d,e$ are nonzero. The pair $(d,\bar e)$ is primitive: the norm of a common prime divisor would divide $N(d),N(e)$ and their sum $n$, while both are strictly between zero and $n$. The same holds for the pair determining the pole. The zero $\bar e/d$ and the pole $-\bar d/e$ in (2) are distinct since $N(d)+N(e)>0$.

Two zeros coincide only if their primitive pairs differ by an Eisenstein unit. In that case the second quaternion is $t v$ for $v\in\mu_6$, and in particular its norm is the same $n$. Right multiplication by $j$ exchanges the zero and the pole, so coincidence of a zero and a pole means the second quaternion is $tjv$. The six translates $tv$ have the same weight: their row slopes are multiplied by $v_+/v_-$, which the cubic character kills. They satisfy the same $3$-condition. If $3\mid U_t(c)$, then $N(ct)\equiv1\bmod3$ makes $V_t(c)$ a unit at the prime over $3$. Right multiplication by $jv$ exchanges these coordinates up to units, so none of $tjv$ can belong to the same $\mathcal T_n(c)$. Hence every zero and pole selected in (4) has nonzero residue $6w_n(t)$ or $-6w_n(t)$. Those for $19$ and $37$ are disjoint by primitivity and the unequal norms. In particular the two differentials at (5) are linearly independent and retain their disjoint poles at all sufficiently large ordinary study primes. Only fixed coordinate coincidences and residue divisors are excluded.

At a split study prime with $Ny=p^k$, remove $y\in p\mathcal R$ and matrices (1) with a zero row modulo $p$; they contribute nothing to (3). For the others the two rows modulo $p$ are nonzero and proportional. The integrality condition in (3) then fails for a given $t$ precisely when their common line, translated on the right by the invertible matrix of $t$, is a coordinate axis. Equivalently the row parameter meets a zero or pole of $R_t$ in the marked residue field. Thus outside the reductions of the fixed zero and pole set no term in (4) is deleted. Existence of the private poles is a conclusion about the actual angular integrands. The original regulator also involves summation over the outer shell and a difference between shells.
