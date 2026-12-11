# R2021 — One overconvergent kernel and arbitrarily long consecutive carries in the original marked Gram

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-overconvergent-kernel-and-arbitrarily-long-consecutive-carries-in-the-original-marked-gram.md)。以下保留全部证明正文。

# One overconvergent kernel and arbitrarily long consecutive carries in the original marked Gram

Let $p\ge17$ be an inert prime outside the fixed old exclusions. Keep every original transported tensor $V_s$ and use the notations $r=p+1$, $c=(p-1)!$, $G_0=\sum_s |V_s(0,0)|^2$, $B=p[z^r]90\log(\sigma/z)$ and
$$
 A(d)=\frac{p^d\mathcal G_{dr}}{(dr)!(B\bar B)^d}.
$$
We construct a single series $R_p(u)$, independent of $d$, with
$$
 R_p(0)=G_0,\quad v_p([u^a]R_p)\ge a/4,\qquad
 A(d)=c^d[u^d](1+u)^{rd+1}R_p(u) \quad(d\ge0).                      \tag{1}
$$
If $K=v_p(rd+1)$ this gives, at every index,
$$
             A(d)\equiv c^d G_0\binom{rd+1}{d}\pmod{p^{K+1}}.        \tag{2}
$$
In particular, whenever the addition $d+pd$ has no carry, $v_p(A(d))=K$. Addition of an extra one may initiate an arbitrarily long chain of carries. On this larger digital locus the exact projector $X_{dr}=[q]P_{dr}H_{1,dr}$ satisfies
$$
 \frac{rd+1}{pd}X_{dr}\in\mathcal O_p,\qquad
 \frac{rd+1}{pd} X_{dr}\equiv\frac{2X_r}{p}\pmod p,\qquad
 v_p(X_{dr})=1+v_p(d)+v_p(N_p(d))-K \quad(d\ge1).                    \tag{3}
$$
Here $N_p$ is the true original unary Newton series and the projection is onto the individual moving CM packet. The starting point is [the full Gram identity (3)](../notes/2026-12-11-the-complete-native-gram-at-every-weight-and-the-digital-unit-locus-of-the-original-projection.md); thus these assertions include the entire old norm and all nonzero Taylor residues. The [direct double-carry computation](../notes/2026-12-11-the-exact-double-carry-of-the-original-gram-and-the-denominator-at-weight-index-p-squared-minus-one.md) independently gives the first nontrivial example.

## Analytic bounds for the factorial and theta weights

Put $L_t(k)=(rk+t)!/(p^k(k!)^2)$ as in the full Gram identity. Define
$$
 U(k)=\frac{(pk)!}{p^k k!\,c^k} .
$$
The function on the nonnegative integers so defined extends to a power series of Gauss norm at most one on the disk $|k|_p\le p^{1/3}$, with $U(0)=1$. To see this write the product for the $k$ complete blocks of units and take its logarithm:
$$
 \log U(k)=\sum_{n\ge1}\frac{(-1)^{n+1}p^n}{n}
 \left(\sum_{i=1}^{p-1}i^{-n}\right)\sum_{j=0}^{k-1} j^n .
$$
The polynomial in $k$ in the last sum equals $\sum_{i=0}^n {n\brace i}(k)_{i+1}/(i+1)$, where braces denote Stirling numbers of the second kind and $(k)_i$ is falling factorial. Its denominators have valuations at most $\log_p(n+1)$. The Gauss valuation of the $n$th summand on the disk is therefore at least
$$
 n-v_p(n)-\lfloor\log_p(n+1)\rfloor-(n+1)/3 .
$$
For $n=1,2$ the integer denominator losses are zero. For $n\ge3$ even the lower bound $n-\log_p n-\log_p(n+1)-(n+1)/3$ exceeds $1/(p-1)$ and increases to infinity. For instance use $p\ge17$, check the bound at 3 and differentiate the real expression. The exponential converges in this Gauss ring and has norm one. At nonnegative integers it returns the displayed factorial product by the ordinary logarithm and exponential on principal units. In particular $U(k)\equiv1\bmod p$ at nonnegative integers.

For each residue pair $t_1,t_2$ with $t_1+t_2=0$ or $r$, use the exact corrected Newton weights $W^s_{t_1,t_2}(k,l)$ of the full Gram identity. Their analytic extensions are bounded by one on $|k|,|l|\le p^{1/3}$. Indeed a term of total falling-factorial degree $h$ has valuation at least
$$
 h-\left\lfloor (h+1)r/(5(p-1))\right\rfloor-h/3.
$$
This is nonnegative and tends to infinity (at $h=0$ the floor vanishes). The same holds for the algebraic conjugate at the same place. In particular
$$
 Q^s_{t_1,t_2}(k,l)=U(k)U(l)\,W^s_{t_1,t_2}(k,l)\,
                           \overline W^s_{t_1,t_2}(k,l)
$$
is bounded on that bidisk. This is the source of the uniform bound in (1); losing one unit of radius for each of the $t$ factors would not suffice.

## Exact extraction of the common power

Use the formal change $T=1+zT^r,\ u=T-1,\ z=u/(1+u)^r$ and put $\theta=z\,d/dz$, $H(z)=T/(1-pu)$. For $0\le t<r$,
$$
 H_t(z):=\sum_{k\ge0}\frac{(rk+t)!}{(pk)!\,k!}z^k
      =\prod_{j=1}^t(p\theta+j)\bigl(T^tH(z)\bigr).                 \tag{4}
$$
In fact Lagrange, or the substitution for $z$ in the coefficient residue, gives $[z^k]T^tH=\binom{rk+t}{k}$. The displayed operator supplies the missing rising factors $(pk+1)\cdots(pk+t)$. This use of $p\theta+j$ preserves the disk and pays the exact power of $T$ even on the mixed residues.

Set $T=1+u$ in rational functions of $u$. The conjugate of $\theta$ under multiplication by $T^m$ is the operator
$$
 \theta_m=\frac{u(1+u)}{1-pu}\,\partial_u+\frac{mu}{1-pu}.
$$
On the Gauss disk $|u|\le p^{1/4}$ it has operator norm at most $p^{1/4}$ for every nonnegative integer $m$. This follows from the derivative norm bound $p^{-1/4}$ and the unit denominator $1-pu$. Rational radii can equivalently be tested over a temporary ramified coefficient field. Accordingly (4) factors *exactly* as $H_t=T^{t+1}h_t(u)$, where $h_t$ has Gauss norm at most one: apply the conjugated operators $p\theta_{t+1}+j$ to $(1-pu)^{-1}$. No inverted factor $1+u$ is introduced in $h_t$.

In two independent variables apply the power series $Q^s_{t_1,t_2}(\theta_1,\theta_2)$ to $H_{t_1}(z_1)H_{t_2}(z_2)$, and then set $z_1=z_2=z$. The operation is defined after extracting $T_1^{t_1+1}T_2^{t_2+1}$ by the two operators $\theta_{t_i+1}$ on their separate disks. Their norm is at most $p^{1/4}<p^{1/3}$, so the operator power series converges in Gauss norm. After identifying both $u$ variables this gives $T^{t_1+t_2+2}h^s_{t_1,t_2}(u)$ with $\|h^s_{t_1,t_2}\|\le1$. It is also an identity of formal series at zero: on a monomial $z_1^kz_2^l$, the power series in the commuting Euler operators acts by its value at $k,l$. This verifies all angular weights without commuting a limit through an unbounded Taylor projection.

In the coefficient residue $dz/z=(1-pu)du/(uT)$. For $t_1=t_2=0$ take degree $d$ and include $c^{k+l}=c^d$ from the factorials. The power left after substitution is $T^{rd+1}$. For $t_1=t,\ t_2=r-t$ take degree $d-1$. Here the power is again $T^{r(d-1)+r+1}=T^{rd+1}$; writing this coefficient at degree $d$ supplies an extra factor $u$. The powers of $c$ now give $c^{d-1}$. Inserting the genuine factor $p/(B\bar B)$ from the full Gram identity produces
$$
 R_p(u)=(1-pu)\sum_s\left(h^s_{0,0}(u)+
              \frac{pu}{cB\bar B}\sum_{t=1}^{r-1}h^s_{t,r-t}(u)\right).
$$
Its norm on $|u|\le p^{1/4}$ is at most one. At zero the Euler operators act by zero, $Q^s_{0,0}(0,0)=|w_s|^2$ and the mixed terms have an explicit factor $u$. This proves (1), including its leading constant.

## The binomial with a long final chain

Write $R_a=[u^a]R_p$. For every positive $a$,
$$
                            v_p(R_a)>v_p(1+ra).                      \tag{5}
$$
If $p\nmid1+ra$, integrality of valuations in the unramified ring gives this at once from $v_p(R_a)\ge a/4$. Otherwise $a\ge p-1$ and $a/4>\log_p(1+(p+1)a)$ for $p\ge17$: the inequality holds at $a=p-1$ and its difference is increasing thereafter. If $0<a<d$ and $v_p(d-a)<K$, then $v_p(1+ra)=v_p(d-a)$ since $1+ra=(1+rd)-r(d-a)$. Also
$$
 v_p\binom{rd+1}{d-a}\ \ge\ K-v_p(d-a)
$$
by pulling out $(rd+1)/(d-a)$. Therefore $R_a\binom{rd+1}{d-a}$ lies in $p^{K+1}\mathcal O_p$. When $v_p(d-a)\ge K$, including $a=d$, (5) gives $v_p(R_a)\ge K+1$ by itself. This proves (2).

Finally,
$$
 \binom{rd+1}{d}=\frac{rd+1}{pd+1}\binom{rd}{d},\qquad
 L_0(d)=c^d U(d)\binom{rd}{d}.
$$
If $d+pd$ has no carry then $\binom{rd}{d}$ is a unit. Consequently $A(d)$ has exact valuation $K$ and $(rd+1)L_0(d)/A(d)\equiv1/G_0\bmod p$. The exact physical identity
$$
 X_{dr}=\frac{D_*}{\delta}\frac{L_0(d)\,(p/B)d\,N_p(d)\,\overline M_S(d)}{A(d)}
$$
has fixed $M_S(d)\equiv S(0)\bmod p$ and $N_p(d)\equiv N_p(1)\bmod p$. At $d=1$ this yields $2X_r/p\equiv D_*\,\bar S(0)N_p(1)/(\delta B G_0)$. The three identities in (3) follow.

For a concrete unbounded chain, take $d_h=(p^{2h}-1)/(p+1)$ for each $h\ge1$. Its base-$p$ digits alternate $p-1,0$ beginning with $p-1$; hence $d_h+pd_h=p^{2h}-1$ has no carry. Here $K=2h$, so $A(d_h)/p^{2h}\equiv G_0\bmod p$ and
$$
           p^{2h-1}X_{p^{2h}-1}\equiv-\,2X_{p+1}/p\pmod p .
$$
The specialized value of $A$ uses $c^{d_h}\equiv1$, $\binom{p^{2h}-1}{d_h}\equiv(-1)^{d_h}=1$ and $pd_h+1\equiv1$. The sign in the last formula is $d_h\equiv-1\bmod p$. Thus the reduced denominator contains the maximal power $p^{2h-1}$ at any one of these indices exactly when it does so at every one, equivalently when the original first divided digit is a unit. If the usual primary group is infinite the exponent of $p$ in every such reduced denominator is at most $2h-2$. The $p$-adic limit of the $d_h$ is $-1/(p+1)$, a unit. This last sequence alone does not compare its limiting valuation in characteristic zero with the order at $0$ of $N_p$.
