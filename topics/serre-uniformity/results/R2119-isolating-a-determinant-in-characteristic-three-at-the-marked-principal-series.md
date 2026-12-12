# Isolating a determinant in characteristic three at the marked principal series

**Theorem (proved).** Let $p>37$, $V=\mathbf F_{p^2}$ as a rational plane over $\mathbf F_p$, and $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Work over an algebraically closed coefficient field of characteristic zero or prime to $p-1$. Fix a character $\kappa$ of $T$ with $\kappa^2\ne1$ in that field. For $1\le i\le k$ let $S_i$ be nonempty finite lists of invertible rational linear maps $g:V\to V$, of lengths $s_i$. Require that **no two entries of the combined list** differ by postcomposition with a multiplication in $\mathbf F_{p^2}^\times$. Reversals by conjugation are allowed. For arbitrary nonzero coefficient scalars $e_g$, independent of $\alpha$, form the functions
$$
             V_i^\alpha(x)=\sum_{g\in S_i}e_g
                \alpha\left(\frac{N(gx)}{\det g}\right)\kappa([gx])
$$
on one fixed choice of representatives of the rational projective lines. Here $N$ is the norm to $\mathbf F_p$. If
$$
                    2^{\omega(p-1)}k!\prod_i s_i\le p/10,             \tag{1}
$$
then for **one and the same** character $\alpha$ of order $p-1$ these $k$ vectors are independent over the coefficient field.

For $p\equiv2\bmod3$ this works in characteristic three, without a semisimplicity assumption at the order $p+1$. If $s_i\le(\log p)^C$ for fixed $C>0$, one may take $k=\lfloor c_C\log p/\log\log p\rfloor$ for a sufficiently small $c_C>0$, given that many lists. This follows immediately from $2^{\omega(p-1)}=p^{o(1)}$ and $k!\le k^k$.

## 1. Reversals

Write $Q_g(x)=N(gx)/\det g$. Two of these quadratics are proportional exactly when their unordered geometric zero pairs agree. In the coordinates over $\mathbf F_{p^2}$ given by $gx,\overline{gx}$, a linear change preserving the two axes either multiplies or multiplies after conjugation, since it commutes with the descent interchanging the axes. Thus by the hypothesis a proportionality class has at most two entries, and if there are two, $h(x)=a\overline{gx}$ gives
$$
                  Q_h=-Q_g,\qquad
                  \kappa([hx])=\kappa([a])\kappa([gx])^{-1}.          \tag{2}
$$
Every primitive $\alpha$ sends $-1$ to $-1$. In a single row we can group the two entries using (2). For the group represented by $g$, the coefficient at $Q_g$ is
$$
             e_g\kappa([gx])-e_h\kappa([a])\kappa([gx])^{-1}.
$$
It vanishes at at most half of all projective lines by the nontriviality of $\kappa^2$ and the bijection of lines with $T$ after applying $g$. A single entry has no zero. If a proportionality class meets two **different** rows, one must still address the permutation exchanging the two rows. We do so below.

## 2. Selecting one determinant term

Regard a proportionality class as a label. Each row has a set of possible labels and each label is incident to at most two rows. There need not be a choice of distinct labels, for example two singleton rows may have opposite orientations. Instead choose one entry in each row arbitrarily and write $L_1,\ldots,L_k$ for their labels in row order. A repeated label occurs exactly twice, in two rows each containing one of the two entries. In the determinant with variable columns $x_1,\ldots,x_k$, group all terms whose **ordered column labels** are precisely $L_1,\ldots,L_k$. Use fixed representatives $Q_L$ throughout, incorporating the sign in (2) at the level of coefficients. This is valid at every primitive character. The grouped coefficient is the determinant of a matrix with column $j$ supported on the rows incident to $L_j$, containing their corresponding weighted values at $x_j$.

For clarity, if an ordered label occurs just once but is incident to two rows, there can be other matchings besides exchanges of identical labels. Nevertheless the grouped coefficient is nonzero on a positive fraction of suitable tuples. In each column its vector of row coefficients ranges in the coordinate space $U_j$ spanned by the basis vectors of its incident rows. Any nonzero linear functional on $U_j$ is nonzero on at least half the projective lines: for dimension one this was proved in §1, and in dimension two the two coordinates are nonzero multiples of $\kappa([gx])$ and its inverse, giving the same result. Our original choices exhibit independent vectors in these subspaces, one basis vector per column. Starting from these vectors, replace them in order by actual column values, keeping the determinant nonzero at each step. With all other columns fixed the determinant is a nonzero linear functional on $U_j$ since the current basis vector works. Thus at each step there are at least $(p+1)/2$ available choices.

## 3. Avoiding all the other frequencies

Choose each $x_j$ uniformly among those available choices conditional on the preceding ones. For another ordered label tuple $L'_1,\ldots,L'_k$ that occurs in the expansion, let $j$ be the **last** place where it differs. For any given $c\in\mathbf F_p^\times$ the event
$$
                \prod_i Q_{L'_i}(x_i)/Q_{L_i}(x_i)=c
$$
has probability at most $4/(p+1)$. Indeed at step $j$ it is an equation between two nonproportional quadratics with at most two projective solutions, and later choices do not affect the event. There are at most $k!\prod_i s_i$ occurring tuples. As in [simultaneous primitive detection](R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) choose one element of order $l$ for each prime $l\mid p-1$, and take all subset products. The union bound using (1) leaves a choice of the columns for which no different tuple has ratio one of these products to the chosen tuple.

On $\mathbf F_p^\times$ put at each product of column quadratics the sum of its grouped determinant coefficients. The finite difference by all chosen prime directions applied at the selected product has exactly the selected nonzero coefficient. Its multiplicative transform is therefore nonzero at some primitive $\alpha$. At this $\alpha$ the transform before differencing is also nonzero and is exactly the evaluation determinant by (2). This proves the assertion. The preliminary grouping of proportional forms imposes a sign valid only at primitive characters, which suffices because all nonprimitive characters are discarded by the difference.
