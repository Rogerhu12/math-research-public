# R1652 — Terminal Heegner lines and the exact localization rank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-terminal-heegner-lines-and-the-exact-localization-rank-in-every-residual-dimension.md)。以下保留全部证明正文。

# The terminal Heegner lines and the exact localization rank in every residual dimension

**Proved.** Apply [the no-loss flag](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md) for $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$. Put
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\quad n=\dim T[p]=d-2,\quad
 \delta=\operatorname{corank}T,\quad T_0=T/T_{\rm div},\quad f=n-\delta.
$$
Suppose $n>0$ (the case $n=0$ already gives $T=0$). Keep the first two steps fixed. The terminal fields $A=D_{d-1}$ of the remaining choices give at least $p^{n-1}$ distinct lines
$$
 U_A=\ker(T\to\Sha(E/A))\ \subset\ T[p].                             \tag{1}
$$
No nonzero homogeneous polynomial of degree less than $p$ on $T[p]$ vanishes on all of them. All these fields have a nontorsion actual trace of order at most the original $b_1$, and the $p$-primary Tate–Shafarevich group of their trace kernel is zero.

For each such $A$, let $W_A^\pm$ consist of classes in $H^1(F,E)[p^\infty]^\pm$ whose localizations die over $A$. Put $e_A=\dim_{\mathbf F_p}\bar U_A$, where $\bar U_A$ is the image of $U_A$ in $T_0$. Then
$$
 \boxed{\quad
 \dim_{\mathbf F_p}(W_A^+/T)=n-\delta-e_A,\qquad
 W_A^-\simeq(\mathbf Z/p)^n.\quad}                                   \tag{2}
$$
In particular the original usual primary is finite if and only if for **one** such field the allowable positive localizations attained globally have dimension at least $n-1$. If so this dimension is $n-1$ for **all** of them. In the infinite case it is at most $n-2$ in every field.

## Branching

At a stage $r\ge2$ with current strict space $S_r$ of dimension $s>1$ the next space can be any hyperplane of $S_r$ not containing $x_r$. Indeed extend its functional to the original Selmer group and use the prime choice in the no-loss flag; the extra absolute prescription there only needs a nonzero vector in the chosen hyperplane. The first two independent rational restrictions have already been arranged. For $s=1$ there is one terminal line. Inductively, there are $p^{s-1}$ allowable hyperplanes, each supplying at least $p^{s-2}$ terminal lines. Each line other than $\langle x_r\rangle$ occurs in at most $p^{s-2}$ of these hyperplanes (normalize the functional at $x_r$ and impose vanishing on the line). Thus there are at least $p^{s-1}$ lines. A polynomial of the asserted degree vanishing on the terminal lines restricts by induction to the zero polynomial on each allowable hyperplane; it is divisible by all their distinct defining linear factors, impossible unless zero. In dimension one the assertion follows by evaluation on a generator. Now $S_2$ identifies with $T[p]$ by the two rational rows, giving the claims once the kernel in (1) is identified.

## The full primary and multiplication by the degree

Set $B=\Sha(E/A)[p^\infty]$. As in [the three-conductor calculation](../notes/2026-12-10-the-whole-primary-in-the-three-conductor-fields-and-one-localization-line.md), the old point norms on completion are precisely $pE(F)^\wedge_p$ by the first two rational rows and the primitive twist. The norm-zero lattice has cyclotomic rank one, so the global Weil–Châtelet restriction kernel is its quotient by the uniformizer and is the line of the terminal point in $S_{d-1}\subset S_2$, by the first derivative formula. This proves (1). The trace kernel and its dual both have zero primary. Hence restriction identifies
$$
                  B^+=W_A^+/U_A,\qquad B^-=W_A^- .
$$
At each of the $n+1$ conductors there is one local relative dimension of each sign, and there are none elsewhere. Thus $pW_A^+\subset T$ and $pW_A^-=0$. For order-$p$ classes the localization image is exactly the annihilator of the ordinary old residual Selmer group in these local targets by finite Poitou–Tate. The negative point gives one independent equation. On the positive sign the $n+1$ finite rows are independent on the old Selmer group by the flag. It follows that $W_A^-$ has dimension $n$ and $(W_A^+)[p]=T[p]$.

Consequently multiplication by $p$ gives an **injection**
$$
                W_A^+/T\longrightarrow T/pT .
$$
Its image is $pW_A^+/pT=\operatorname{Tr} B^+/pT$. The divisible part of $B^+$ is exactly the image of the divisible part of $T$ since restriction has finite cokernel; the kernel of restriction on reduced parts is precisely $\bar U_A$ by subtracting a divisible preimage. Trace on $B^+$ contains $pT$, hence contains $T_{\rm div}$. By adjointness and perfection of the reduced Cassels–Tate pairings its image in $T_0$ is $\bar U_A^\perp$. Here the signs on the quadratic fields are orthogonal and the factors of two from restriction are units. Thus
$$
                   W_A^+/T\simeq\bar U_A^\perp/pT_0 ,
$$
which gives (2) since $T_0/pT_0$ has dimension $f$. The criterion follows because $\delta$ is even and $e_A=1$ whenever $\delta=0$.

## At each finite depth

In a paired elementary-divisor expression $T_0=\bigoplus_j(\mathbf Z/p^{a_j})^2$, for $m\ge1$ let $l_A(m)$ be the dimension of the image of $(W_A^+)[p^m]$ in the local relative lines. Then
$$
 l_A(m)=2\,\#\{j:a_j<m\}-
 \begin{cases}
  1 & \bar U_A\ne0,\ h_A<m,\\
  0 & \text{otherwise},
 \end{cases}
 \qquad h_A=1+\max\{t:\bar U_A\subset p^t T_0\}
 \quad(\bar U_A\ne0).                                                  \tag{3}
$$
In fact a class modulo $T$ has a representative killed by $p^m$ exactly when its multiplication-by-$p$ image in $T/pT$ has a representative killed by $p^{m-1}$: change a lift by an element of $T$ to correct the multiple. In the finite coordinates these are exactly the directions with $a_j<m$. The functional from pairing with $\bar U_A$ is nonzero on these directions exactly when $\bar U_A$ has a nonzero projection on at least one such paired block, i.e. $h_A<m$. This proves (3). In particular the criterion above can be tested using a single finite depth at each study prime, with the depth allowed to vary.
