# R2154 — Frozen tame character and the finite unramified part of its cyclotomic reflection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-frozen-tame-character-and-the-finite-unramified-part-of-its-cyclotomic-reflection.md)。以下保留全部证明正文。

# Frozen tame character and the finite unramified part of its cyclotomic reflection

Keep the split good primes and $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $F=K(E[\pi])$, $F^c=K(E[\bar\pi])$ of R2149. Write $n=p-1$, let $\widetilde\psi$ be the Teichmüller lift to $\mathbf Z_p^\times$ of the character of $\mathrm{Gal}(F/K)$ on $E[\pi]$, and set $A=\mathrm{Cl}(F)[p^\infty]_{\widetilde\psi}$. Put
$$
 \eta=\chi_{\rm cyc}\widetilde\psi^{-1},\qquad
 D_m=K(\eta\bmod p^m),\qquad L_m=FD_m,\qquad m\ge1 .
$$
Here $D_1=F^c$, and $D_m=F^c K(\mu_{p^m})^{\mu_{p-1}}$ where the fixed field in the formula is taken over $K$. Indeed the tame part of $\eta$ is the Teichmüller lift of the conjugate residual CM character, and its principal unit part is precisely the principal unit part of the cyclotomic character. The two orders are coprime. Also $L_m=F K(\mu_{p^m})$ and $[L_m:D_m]=n$. For this last assertion, $F$ and $F^c$ are disjoint by their inertia at $\pi$, and the remaining extension in $D_m$ has $p$-power degree. In particular $F$ is disjoint from the cyclotomic extension $K(\mu_{p^m})$ as well, since it is disjoint at level $p$ by the two distinct residual CM characters and its degree is prime to $p$.

For each $m$ there is a canonical extension $B_m/D_m$, abelian of exponent dividing $p^m$, Galois over $K$, with scalar action $\eta_m=\eta\bmod p^m$, such that
$$
 [B_m:D_m]=p^m |A[p^m]|.
 \tag{1}
$$
Its maximal everywhere unramified subfield $H_m$ over $D_m$ corresponds to the *entire* $\eta_m$ ordinary class quotient of $D_m$ truncated at $p^m$. There is one finite group $W$, described below using only ideals and units of the fixed first field $F$, for which
$$
 [H_m:D_m]=|W[p^m]|,\qquad
 [B_m:H_m]=p^m |A[p^m]|/|W[p^m]|.
 \tag{2}
$$
In particular the unramified degrees stabilize and successive ramified degrees have ratio exactly $p$ eventually. At $m=1$ their values are $|A[p]|$ and $p$, respectively, recovering R2149. These assertions are about the frozen character $\widetilde\psi$ and its cyclotomic reflection. The genuine one-sided CM character can have a different strict group after their common residual layer.

## Kummer radicals without wild averaging

Write
$$
 V_m=\{a\in F^\times/F^{\times p^m}:p^m\mid v(a)\text{ at all finite places}\}_{\widetilde\psi}.
$$
Sending $(a)=I^{p^m}$ to $[I]$ identifies the quotient of $V_m$ by $(\mathcal O_F^\times/\mathcal O_F^{\times p^m})_{\widetilde\psi}$ with $A[p^m]$. The indicated units have rank one and no $p$-torsion by Dirichlet's theorem and $\mu_p\not\subset F$. The idempotent here belongs to the prime-to-$p$ first-field group ring.

Restriction identifies $F^\times/F^{\times p^m}$ with the invariants in $L_m^\times/L_m^{\times p^m}$. To check this over the wild extension, use Kummer theory and inflation-restriction with coefficients $\mu_{p^m}$. In the abelian group $\mathrm{Gal}(L_m/F)$ a tame cyclotomic scalar acts on these coefficients with unit difference from one, so all its positive cohomology groups vanish by the central-element argument. Let $M_m=L_m(\sqrt[p^m]{V_m})$. Its translation group over $L_m$ is the Kummer dual of $V_m$ with scalar action $\eta_m$. In the preimage of $\mathrm{Gal}(L_m/D_m)$ the translations are central. There is a unique complement to them, by prime-to-$p$ splitting and uniqueness under the trivial action. This complement is normal in the whole group. Removing it defines $B_m$ with $M_m=L_mB_m$. This gives (1) and is compatible with passage to higher levels. The full extension over $K$ need not be split over the wild quotient for this argument.

Consider the entire ordinary class field quotient of $D_m$ with exponent dividing $p^m$ and scalar $\eta_m$-action. It is obtained by imposing $g x=\eta_m(g)x$ and $p^m x=0$ on the ideal class group at $p$, so its definition keeps the wild action. Compositing this class field with $L_m$ gives a Kummer radical of character $\widetilde\psi$. It descends to $F$ by the preceding cohomology calculation. Unramifiedness gives valuation divisibility in $L_m$; away from $p$ the ramification of $L_m/F$ has index prime to $p$. At the two $p$-places, the valuation permutation groups over $F$ have zero $\widetilde\psi$-part even modulo $p^m$. At $\pi$ the decomposition contains full inertia, and at $\bar\pi$ it contains Frobenius with residual scalar $a_p(E)\ne1$, using Hasse, $p\equiv1\bmod3$ and the rational three-torsion as in R2149. Thus the descended valuations vanish modulo $p^m$ at these places as well. The radical is in $V_m$, giving the promised maximality of $H_m$. Conversely all subextensions of $B_m/D_m$ have scalar action. Outside $p$ local roots of virtual units are unramified, as seen by Hensel lifting in $L_m$ and prime-to-$p$ descent to $D_m$.

More precisely, the radical belonging to $L_m H_m/L_m$ is
$$
 W_m=\ker\left(V_m\longrightarrow
  \left(\prod_{w\mid p}F_w^\times/F_w^{\times p^m}\right)_{\widetilde\psi}\right).
 \tag{3}
$$
To verify necessity, an equivariant unramified homomorphism on the absolute local group over $D_m$ is zero at each $p$-place: its unramified source has trivial conjugation action and the decomposition group acts on the target with a scalar different from one modulo $p$. For $\eta_m$ these nontrivial residual scalars are supplied by the connected branch at $\bar\pi$ and the ordinary nonanomalous Frobenius at $\pi$. Local inflation-restriction with the same central scalar descends this vanishing to the underlying $H^1(K_v,\mathbf Z/p^m(\eta_m))$ class. Globally that class exists by the same central-scalar inflation-restriction for $\mathrm{Gal}(D_m/K)$, applied to each homomorphism of the class quotient into $\mathbf Z/p^m(\eta_m)$. Restricting it to $F$ gives precisely its Kummer radical after identifying $\eta_m$ there with $\chi_{\rm cyc}\bmod p^m$. Conversely a radical locally trivial at $w\mid p$ yields no local ramification after compositing with $L_m$, and hence none over $D_m$ by the prime-to-$p$ degree. This proves (3).

## The fixed finite group and its two cyclic defects

Let $V_\infty=\varinjlim_m V_m$ using $a\mapsto a^p$ and let
$$
 Y=\left(\prod_{w\mid p}F_w^\times\otimes\mathbf Q_p/\mathbf Z_p\right)_{\widetilde\psi},
 \qquad W=\ker(V_\infty\longrightarrow Y).
$$
There are no local $p$-power roots of unity in $F_w$ for $w\mid p$. At the unramified branch this follows from unramifiedness of $F_w/\mathbf Q_p$. At the connected branch the local CM character on the other branch is unramified with Frobenius $a_p(E)\ne1\bmod p$, and remains nontrivial over the totally ramified $F_w$; on its absolute group it equals the residual cyclotomic character. Finite local Kummer reduction therefore agrees with the $p^m$-torsion in the indicated local divisible module. Globally the same holds since $F$ does not contain $\mu_p$, and the virtual-unit condition commutes with truncation by evaluating valuations in $\mathbf Q_p/\mathbf Z_p$. Thus $V_m=V_\infty[p^m]$ and $W_m=W[p^m]$.

Let $U_\infty=(\mathcal O_F^\times\otimes\mathbf Q_p/\mathbf Z_p)_{\widetilde\psi}$ and let $l:U_\infty\to Y$ be localization. Then $V_\infty/U_\infty=A$. Furthermore $U_\infty\simeq\mathbf Q_p/\mathbf Z_p$ and $Y\simeq(\mathbf Q_p/\mathbf Z_p)^2$. The valuation summands at $p$ have zero character projection by the decomposition group argument. For each of the two base places the local additive logarithmic spaces, taken over the conjugate places above it, carry the regular representation of $\mathrm{Gal}(F/K)$ by the normal basis theorem, since $K_v=\mathbf Q_p$. Each supplies one character line.

Both components of $l$ have nonzero linear map on the corresponding Tate modules. Indeed choose a global unit whose character projection is nonzero. This projection has algebraic coefficients in any fixed global unit basis since the Teichmüller character takes algebraic root-of-unity values. At either fixed embedding into $\overline{\mathbf Q}_p$ the logarithms of the basis units are linearly independent over $\mathbf Q$: a rational dependence makes the corresponding product of units a local root of unity, hence a global root of unity. Baker–Brumer makes them independent over $\overline{\mathbf Q}$. This proves the required nonvanishing. This use of a finite-character unit logarithm is the earlier Baker–Brumer argument of the topic; see [Brumer, On the units of algebraic number fields, Mathematika 14 (1967), 121–124](https://doi.org/10.1112/S0025579300003703).

Let $e$ be the minimum of the two valuations of the integral localization coordinates of a primitive generator of the unit Tate line in primitive bases of the local Tate lines. Then $\ker l$ is cyclic of order $p^e$ and $Y/l(U_\infty)$ is a single divisible line. The ideal-to-localization map
$$
 \bar l:A\longrightarrow Y/l(U_\infty)
$$
is defined by lifting to $V_\infty$ and localizing. The diagram gives the exact description
$$
 0\longrightarrow\mathbf Z/p^e\longrightarrow W
       \longrightarrow A\stackrel{\bar l}{\longrightarrow}Y/l(U_\infty),
 \qquad |W|=p^e |A|/|\bar l(A)|.
 \tag{4}
$$
In particular $W$ is finite, and its map to $A$ has cyclic kernel and cyclic cokernel. Requiring triviality at only one of the two places gives a surjection onto all $A$, since either individual nonzero unit coordinate maps onto its divisible local line. If $u_j(G)$ is the number of elementary factors of a finite group $G$ of length at least $j$, then
$$
                      |u_j(W)-u_j(A)|\le1\qquad(j\ge1).
$$
Indeed both $W\to\ker\bar l$ and $A\to A/\ker\bar l$ give the cyclic interlacing inequalities. At $j=1$ the dimensions actually agree by the ordinary reflection at level one in R2149. Equation (4) proves (2), with an exact eventual constant $|A|/|W|$ multiplying $p^m$ in the ramified degree. If the minimal number of generators of $A$ is $d$, then $W$ has $d$ generators too, and no compatible nonzero mod-$p$ class in the unramified part can be lifted indefinitely in the frozen tower under multiplication by $p$.

On the genuine CM tower the strict finite group instead has a persistent Tate lattice of rank $1+r_p$ on the original curve, by R1598 and its local index formula. The common residual field and the common number of residual classes therefore allow different lifting outcomes in the two towers. Formula (4) locates the finite obstruction in the frozen tower; it does not equate these different coefficient deformations or prove the required horizontal finiteness.
