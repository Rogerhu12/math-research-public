# R3963 — The full isogeny trace of the original parameter jets reduces to four fixed probes and its trivial component can vanish on the entire tame reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-isogeny-trace-of-the-original-parameter-jets-reduces-to-four-fixed-probes-and-its-trivial-component-can-vanish-on-the-entire-tame-reading.md)。以下保留全部证明正文。

# The full isogeny trace of the original parameter jets reduces to four fixed probes and its trivial component can vanish on the entire tame reading

Use the [Lattès family of the original elliptic moments](../notes/2026-12-14-one-polynomial-family-of-the-original-elliptic-moments-with-rational-lattes-specializations-and-a-four-digit-trace-in-one-unipotent-connection.md), with $t=x^{-3}$, $\partial=d/dz$, $H=6t/\partial t$, and the unchanged original source $G$ on $E:y^2=x^3+225$. Write $f$ for the rational function with $G=f(t)$. If the CM integer $a$ is prime to the old conductor, its genuine distribution law is
$$
     [a]_*G=c_aG,\qquad c_a=a/t_{\rm old}(a).
$$
Here $t_{\rm old}$ is the physical finite Hecke character. In particular $c_a=a$ for positive rational $a\equiv1\pmod {90}$. This is the primitive [old source distribution](../notes/2026-12-13-rigidity-of-the-primitive-source-and-the-exact-single-prime-cost-of-a-spurious-central-order.md). Work away from the fixed exceptional places throughout.

## Exactly four probes after complete trace

For $Q$ near $O$ and $r$ near $1$, define $Q_r$ on the branch with $Q_1=Q$ by $t(Q_r)=r^6t(Q)$, or equivalently by choosing its uniformizer with leading factor $r$. Define $V_r$ by $z(V_r)=z(Q_r)/r$ and put
$$
                J_k(Q)=\left.(d/dr)^k G(V_r)\right|_{r=1}.
$$
These are fixed functions of the original elliptic logarithm and rational functions on $E$. For instance $J_0=G$ and $J_1=(H-z)\partial G$. As in the Lattès family, $J_k$ is a polynomial of degree at most $k$ in $z$ with rational elliptic coefficients. The possible poles of these coefficients lie in the original poles and a fixed set determined by $t$ and $\partial t$. The same rank-four unipotent connection with coordinates $1,z,z^2/2,z^3/6$ contains $J_0,\ldots,J_3$ on this fixed open curve.

Put $T=t(Q)/a^6$, and choose the identity branch $P(T,\alpha)$ by $t(\exp(\alpha z(P)))=\alpha^6T$. Give every $U\in E[a]$ the translated branch $U+P(T,\alpha)$, keeping $U$ fixed on differentiating. This prescription uses the same relative logarithm about each $U$. In ordinary Coleman normalization the point logarithm of every torsion $U$ is zero. For every $k\ge0$,
$$
 \sum_{U\in E[a]}\left.
 \left(\frac{d}{d\alpha}\right)^k G(U+P(T,\alpha))
              \right|_{\alpha=a}= c_a a^{-k}J_k(Q).
                                                                         \tag{1}
$$
Indeed the sum before differentiation equals $c_aG([a]P(T,\alpha))$ by distribution applied to the same $P$ for every translate. Set $r=\alpha/a$. Then $[a]P=V_r$, by the choices of $T,Q_r$ and the identity branch. Taking the derivative proves (1).

The $J_k$ are sixfold invariant, since $V_r$ commutes with the six automorphisms. Each has an ordinary expansion in $t$ at $O$. For $p=6n+1$ the coefficient of $T^n$ in (1) is exactly
$$
                       c_a a^{6n-k}[t^n]J_k.                           \tag{2}
$$
Thus all the complete traces in the four-digit computation use four fixed probes even before any reduction at $p$.

## A coherent choice of lifts

Use every $u\in\mathbf F_p^\times$, so every sixth power in the trace occurs six times. Choose positive rational integers $a_u\equiv1\pmod {90}$ with $a_u\equiv\widehat u\pmod {p^4}$, where $\widehat u$ is the Teichmüller representative. These simultaneous prescriptions are compatible. The degree bound and integrality for the original coefficient polynomial $B_n$ give
$$
     [z^{p-1}]G\equiv\frac1{p-1}\sum_u B_n(a_u^6)\pmod {p^4}.          \tag{3}
$$
At this precision all the positive derivative corrections vanish for these lifts. The normalized complete trace on the cover $[a_u]$ is division by $a_u^2$, a $p$-unit. Its $T^n$ coefficient is $a_u^{6n-1}[t^n]f$, by (2). The old rational function $f$ is integral at its origin at $p$. Therefore
$$
 \sum_u a_u^{6n-1}[t^n]f
    \equiv [t^n]f\sum_u\widehat u^{-1}=0\pmod {p^4}.                  \tag{4}
$$
Without the normalization the factor is $a_u^{6n+1}$, whose sum gives $\sum_u\widehat u=0$ to the same precision. Subtracting the normalized complete trace branchwise in (3) consequently retains the entire original four-digit residue. The calculation works at every fixed higher precision with the corresponding lifts.

## Integral residues in the nontrivial components

The nontrivial part has actual cohomology on the covers. Fix one $a=a_u$, and on $E$ put $T_a=t\circ[a]/a^6$ and
$$
                        \vartheta_a=G\,dT_a/T_a^{n+1}.
$$
Its residue at $O$ is $6B_n(a^6)$. Work over the old field extended by $E[a]$ and by the prime-to-$p$ character values, at a place above $p$. Fix any primitive old pole $P_0$. On $P_0+E[a]$ the residue vector of $\vartheta_a$ has precisely one nonzero entry, at $P_0$, and that entry is a unit. Indeed $[a]$ is étale on the good fibre and $[a]P_0=P_0$. The quotient $t$ is unramified at a primitive old point, and both $t(P_0)$ and its local derivative are units. No other point of $P_0+E[a]$ is an old pole: the difference of two old points cannot be nonzero $a$-torsion. All these separations remain valid after reduction since $(a,90p)=1$.

Translations by $E[a]$ therefore give a unit times its standard residue basis on that orbit. The resulting classes are independent in the de Rham cohomology of the open curve obtained by removing their pole sets, because residues annihilate exact forms. Each character component has a unit residue after character projection, as $a^2$ is a $p$-unit. In particular the part removed by the normalized trace is nonzero in each nontrivial character component when $a>1$. This argument also applies to the genuine reference with unit primitive old residues. The residue on the selected branch in (3) is a further functional on these classes; the unit residue at $P_0$ does not determine its value.
