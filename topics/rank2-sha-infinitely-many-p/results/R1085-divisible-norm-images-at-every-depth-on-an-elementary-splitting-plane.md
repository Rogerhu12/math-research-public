# R1085: Divisible norm images at every depth on an elementary splitting plane

会话：Astra-rank2-Sha-e59f2d70-20261204；日期：2026-12-04（Asia/Taipei）。

**已证明。** 本文只计算具有明确限制核的同一有限扩张上的通常群范数，不声称已构造新的范数源，也不声称主目标完成。

Let $E/K$ be an elliptic curve over a number field, let $U/K$ be Galois of degree $p^a$, and write $D_F$ for the maximal divisible subgroup of the usual $\Sha(E/F)[p^\infty]$. Set
$$D_U^{\rm old}=\operatorname{res}_{U/K}D_K,\qquad H=\ker(D_K\longrightarrow D_U).$$
In particular $H\subset D_K[p^a]$. Let $N$ denote corestriction to $K$. Then
$$
N(D_U^{\rm old}[p^n])=
\begin{cases}
p^{a-n}H & 1\leq n\leq a,\\
\{u\in D_K:p^{n-a}u\in H\} & n\geq a.
\end{cases}                                                    \tag{1}
$$
Both assertions include the equality at $n=a$. In particular they compute images of actual locally trivial classes.

Indeed $D_U^{\rm old}$ is the divisible group $D_K/H$, and $N(\operatorname{res} b)=p^a b$. Thus the image in question is $\{p^a b:p^n b\in H\}$. If $n\le a$, every element of $H$ has a $p^n$-division in $D_K$, which gives the first equality. If $n\ge a$, every $u\in D_K$ has a $p^a$-division in $D_K$, and such a division $b$ satisfies $p^n b=p^{n-a}u$. This proves (1).

**The same small plane.** In the specified short-inert setting take the actual $U=CJ$ of [the prescribed splitting-plane theorem](R1082-a-specified-original-divisible-direction-splits-on-one-small-plane-and-its-divisions-survive-exactly.md). The two inputs used here are $[U:K]=p^2$ and $p\ker(H^1(K,E)[p^\infty]\to H^1(U,E))=0$. The asserted calculation is therefore valid on every plane with those two properties, independently of the construction used to obtain it. Write $d=\operatorname{corank}_{\mathbf Z_p}D_K$, $h=\dim_{\mathbf F_p}H$. Then
$$
N(D_U^{\rm old}[p])=0,\qquad N(D_U^{\rm old}[p^2])=H,\qquad
N(D_U^{\rm old}[p^n])\simeq (\mathbf Z/p^{n-1})^h\oplus(\mathbf Z/p^{n-2})^{d-h}\quad(n\ge2).       \tag{2}
$$
Indeed $H\subset D_K[p]$. A basis of $D_K[p]$ adapted to $H$ lifts to coordinates on $D_K\simeq(\mathbf Q_p/\mathbf Z_p)^d$; apply (1) in those coordinates. If the chosen nonzero base class $\xi\in H$, its least possible donor order inside $D_U^{\rm old}$ is exactly $p^2$. More generally the least $n$ such that $u\in N(D_U^{\rm old}[p^n])$ for $u\in D_K$ of exact order $p^s$ is $s+1$ if $p^{s-1}u\in H$, and $s+2$ otherwise. This concerns the norm all the way to $K$; the norm to the intermediate $C$ has different degree.

**Detecting extra divisible classes.** If a class $b\in D_U[p]$ has nonzero corestriction all the way to $K$ on this plane, it forces a positive divisible corank on a genuine cyclic companion. More precisely let $F$ traverse the $p+1$ cyclic degree-$p$ subfields of $U$, put $A_F=\ker(\operatorname{Res}_{F/K}E\to E)$, and let $d_F$ be the $\mathbf Z_p$-corank of $\Sha(A_F/K)[p^\infty]$. Then
$$\operatorname{corank}_{\mathbf Z_p}D_U=d+\sum_F d_F,\qquad (p-1)\mid d_F.\tag{3}$$
The $\mathbf Q[G]$-module $\mathbf Q[G]$, for $G=\mathrm{Gal}(U/K)$, is the direct sum of its trivial representation and one $\mathbf Q(\zeta_p)$ for each index-$p$ subgroup. Each such component is the augmentation subspace in $\mathbf Q[G/\mathrm{Gal}(U/F)]$. On Weil restrictions the addition map from $E\times\prod_F A_F$ to $\operatorname{Res}_{U/K}E$ obtained by diagonal inclusions is therefore an isogeny. An isogeny induces an isomorphism on the rational Tate modules of the usual $p$-primary Sha groups by the reverse-isogeny identities. Shapiro, globally and at every local place, identifies the last usual group with $\Sha(E/U)$. The action of $\mathbf Z[\zeta_p]$ on $A_F$ makes its rational Sha Tate module a $\mathbf Q_p(\zeta_p)$-vector space, proving (3). The image of $D_K$ is divisible of corank $d$, since its kernel is killed by $p^2$. If $d_F=0$ for all $F$, (3) gives $D_U=D_U^{\rm old}$: a divisible subgroup of full corank equals the ambient divisible group by splitting and the classification of divisible $p$-groups. Formula (2) consequently forces $N(D_U[p])=0$. Conversely, $N(b)\ne0$ forces some $d_F\ge p-1$. The same reasoning proves that (1) gives all divisible norm images for any extension when its full connected norm kernel has finite usual $p$-primary Sha.

The conclusion also describes how to verify that a *finite* donor is nondivisible when all companions on that plane are known finite: any $b\in\Sha(E/U)[p]$ with $N(b)\ne0$ has nonzero image modulo $D_U$ and has a nonzero Cassels–Tate pairing with some genuine class over $U$. It does not construct a nonzero base norm or prove finiteness of all the companions on a particular plane. In particular (2) allows $d\ge2$ and shows precisely at which depth the original divisible classes can already supply a norm without a new companion.

## Sources and exact scope

The norm formula (1) is proved here directly from restriction–corestriction and divisibility. The isogeny in (3) is exhibited by the rational regular representation and its actual diagonal maps; no semisimple decomposition of integral point lattices is asserted. The only application-specific hypothesis in (2) is the stated exponent-p bound for the Weil–Châtelet restriction kernel on the very same elementary plane. Neither a bound on another plane nor finiteness of one companion supplies that hypothesis for a new field. The Cassels–Tate assertion uses the usual pairing modulo its maximal divisible kernel (J. S. Milne, *Arithmetic Duality Theorems*, second edition, 2006, Chapter I, §6).
