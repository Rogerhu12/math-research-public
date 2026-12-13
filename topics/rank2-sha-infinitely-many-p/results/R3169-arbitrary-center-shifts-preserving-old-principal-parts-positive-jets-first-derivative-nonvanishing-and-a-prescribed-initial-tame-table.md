# R3169 — Arbitrary center shifts preserving old principal parts, positive jets, first derivative nonvanishing and a prescribed initial tame table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrary-center-shifts-preserving-old-principal-parts-positive-jets-first-derivative-nonvanishing-and-a-prescribed-initial-tame-table.md)。以下保留全部证明正文。

# Arbitrary center shifts preserving old principal parts, positive jets, first derivative nonvanishing and a prescribed initial tame table

Fix $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the original $G$ of conductor $f=90$ and its [nonzero first derivative reading](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md). Fix positive integers $n,d,h$, a multiple $M$ of $f$ and a prime $q>n$ with $q\equiv1\bmod M$. At any $P\in A[M]$ use the invariant additive local coordinate centered at $P$.

There are fixed rational functions $G_i\in K(A)$, $0\le i\le h$, with $G_0=G$, having the following properties.

1. They are invariant under the six units, vanish at $O$, and have only simple torsion poles. At **every** $P\in A[M]$ they have identical principal parts and identical coefficients of orders $1,\ldots,d$. Their constant coefficients there for $i>0$ are zero. All CM distribution laws of $G$ for endomorphisms prime to $qf$ continue to hold.
2. At every sufficiently large split $p$ the trivial tame series $C_{p,i}$ of $G_i$ has exact central order
$$
                    \operatorname{ord}_0 C_{p,i}
                  = \operatorname{ord}_0 C_p+i .                       \tag{1}
$$
Each of its marked first derivative readings with any fixed simple dual jet is nonzero. Its valuation exceeds that of the original by exactly $i\,v_p(q^{p-1}-1)$. Every complex first derivative resolvent at every matching tame character is nonzero as well.
3. On one positive-density ray there is one fixed $J\in K(A)$ with only simple torsion poles and $J(O)=0$, $\partial J(O)=1$, such that the actual correlation entries
$$
 U_{a,i}=\frac1\pi\sum_{T\in A[\pi]\setminus\{O\}}J(T)(\partial G_i)([a]T),
                     \qquad 1\le a\le n,
$$
are **identical for all $i$** and may even be prescribed as arbitrary $K$-linear combinations of $1,\pi,\bar\pi,\pi^2$, independently for each $a$. The ray can be chosen before prescribing the entries.

In this assertion $p=\pi\bar\pi$ uses the marked connected prime of the CM curve. Uniform old denominators can be cleared simultaneously for this whole finite construction. The functions with $i>0$ have extra poles at the one auxiliary prime $q$. They do not give the original primitive arithmetic measure, and (1) makes no assertion of extra Selmer classes.

## Polynomial interpolation with no lost character

Write $\rho_q F(Z)=F([q]Z)$ and $D=\max(d,6)$. For $i>0$ choose a polynomial $P_i(X)\in\mathbf Q[X]$ with a root of exact multiplicity $i$ at one, satisfying
$$
 P_i(q^j)=1\quad(j=-1,1,\ldots,D),\qquad
 P_i(q\xi)\ne0\quad\text{for every root of unity }\xi .
$$
For existence prescribe the Taylor polynomial $(X-1)^i$ modulo $(X-1)^{i+1}$ and the indicated values by the Chinese remainder theorem. Add a rational multiple of
$$
 (X-1)^{i+1}(X-q^{-1})\prod_{j=1}^D(X-q^j).
$$
The degrees are bounded independently of the multiple. A possible root $q\xi$ therefore has $\varphi(\operatorname{ord}\xi)$ bounded, so only finitely many need to be tested. Each excludes at most one multiple, since the only such zero of the added polynomial is $q$ and its prescribed value is one. Set $P_0=1$.

Put $G_i=P_i(\rho_q)G$. At an $M$-torsion center the dilation fixes the center and acts by $z\mapsto qz$, proving the local assertions. Dilation permutes the kernel of every isogeny $[\alpha]$ with $\alpha$ prime to $q$, and commutes with that endomorphism. Thus it commutes with the distribution equations including their old scalar factors. A highest nonzero dilation of positive order introduces genuine new poles: take a preimage of a primitive old pole whose $q$-part has the full order of that dilation. All lower dilations are regular there.

For a large split $p$, multiplication by $q$ acts on the additive Amice measure by pushing $x$ to $qx$. It preserves units and acts after the trivial tame projection by the group element of $\langle q\rangle$. Thus
$$
 C_{p,i}(X)=P_i((1+X)^{s_q})C_p(X),
                  \qquad s_q=\log_p\langle q\rangle/\log_p(1+p).
$$
Here $s_q\ne0$ since the integer $q>1$ is not torsion. This proves (1), with both orders finite by the first derivative theorem. At $X=p$ the first factor is $P_i(\langle q\rangle)$. Writing $P_i=(X-1)^i V_i$, $V_i(1)\ne0$, shows that outside a fixed finite set its valuation is exactly $i v_p(q^{p-1}-1)$. The first derivative identity for the marked character follows either from this computation or from the exact complex resolvent formula
$$
 \sum_{a\ne0}\chi(a)\partial G_i([a]T)
    =P_i(q\chi(q)^{-1})\sum_{a\ne0}\chi(a)\partial G([a]T).
$$
The latter follows by the chain rule and permutation of the labels. Nonvanishing at every matching character follows from the polynomial choice and the boundary Hecke argument for $G$.

## Keeping the actual entries fixed

Take $b=\max_i\deg P_i$ and prescribe any allowed target $R_a(\pi,\bar\pi)$ for $1\le a\le n$. Apply [the simultaneous table and jet theorem](../notes/2026-12-13-prescribing-arbitrary-fixed-entries-of-the-true-tame-table-independently-of-its-formal-jet.md) once, through index $nq^b$, with the required jet of $J$ and with
$$
                    U_{a q^j,0}=q^{5j}R_a(\pi,\bar\pi)
                       \qquad(1\le a\le n,\ 0\le j\le b).
$$
There is no collision since $q>n$. The chain rule supplies a further $q^j$ for each such term. Therefore $U_{a,i}=P_i(q^6)R_a=R_a$ for all $i$. In particular the independence of (1) from these data does not rely on changing the dual jet, on making any of the specified entries zero, or on introducing a zero at a positive marked character. The original infinitude problem must still use the original source.
