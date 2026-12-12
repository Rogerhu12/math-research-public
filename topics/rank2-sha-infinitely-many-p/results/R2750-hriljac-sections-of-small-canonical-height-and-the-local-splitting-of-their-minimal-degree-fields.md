# R2750 — Hriljac sections of small canonical height and the local splitting of their minimal-degree fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md)。以下保留全部证明正文。

# Hriljac sections of small canonical height and the local splitting of their minimal-degree fields

Fix a number field $K$, put $k=[K:\mathbf Q]$, and let $E/K$ have good reduction at every finite place. Use the absolute canonical height $\hat h$ for the divisor $(0)$, so its double is the canonical height for the $x$ coordinate. Let $X$ be an everywhere locally soluble torsor under $E$, of index $n\ge2$. All constants below depend only on $E$ and $K$, unless a place or a local extension is indicated.

## A small representative of prescribed linear equivalence class

Fix any degree-$n$ line bundle $L$ on $X$ defined over $K$. There is a closed point $R$ of degree exactly $n$ whose orbit divisor belongs to $|L|$. Write $R_1,\ldots,R_n$ for its distinct conjugates. They can be chosen so that

$$
0\le\sum_{i,j=1}^n\hat h(R_i-R_j)
\le \tfrac12 n\log n+C_{E,K}n. \tag{1}
$$

Here $R_i-R_j$ is a point of $E$, so the formula uses no chosen origin on $X$.

Let $\pi:X\to E$ be an $N$-covering, so translation by $T$ on $X$ translates $\pi$ by $[N]T$. If $Y_i=\pi(R_i)$ and $\bar Y=\frac1n\sum_jY_j$ in $E(\overline K)\otimes\mathbf Q$, then
$$
\hat h(Y_i-\bar Y)
\le \frac{N^2}{4n}\log n+O_{E,K}(N^2/n). \tag{2}
$$
When $N=n$ we can require $\sum_iY_i=0$ as an equality in $E(K)$, and consequently obtain the absolute bound
$$
\hat h(Y_i)\le \tfrac14 n\log n+O_{E,K}(n). \tag{3}
$$
Over $K(R)$ the point $Y_i$ for the corresponding embedding represents the restricted covering class in the Kummer map. Thus (3) bounds an actual point on the fixed elliptic curve associated to a specified Selmer lift.

### The self-intersection kept in Hriljac's construction

Hriljac constructed splitting fields of the least degree with bounded discriminant. We use an intermediate inequality in that proof. The references for the normalizations and the intermediate steps are §§4.5 and 4.7 of van der Lugt's exposition below.

The minimal regular model $\mathcal X$ of $X$ is smooth over $\mathcal O_K$. Indeed the local point identifies the generic fiber with $E$ at every finite place and the minimal regular model there is its smooth proper good model. By Riemann–Roch $L$ has an effective divisor over $K$. Its degree is the index. Consequently it consists of a single simple closed point, as each closed point has degree a positive multiple of $n$. Denote its horizontal closure by $D$ and endow the divisor at infinity with the normalized genus-one Arakelov Green functions.

For clarity write $F$ for a fundamental domain of $H^0(\mathcal X,\mathcal O(D))$, measured using the Faltings determinant norms. Let $T$ be the weighted sum-of-$L^2$-norms unit body, with weights $1$ at real and $2$ at complex places, scaled so their weighted sum is at most $k$. Write $a=2(\operatorname{vol}F/\operatorname{vol}T)^{1/(kn)}$. Minkowski's theorem gives a nonzero section in $aT$. The horizontal part $D'$ of its zero divisor is again a single closed point of degree $n$ and belongs generically to $|L|$. Jensen's inequality bounds its integrated logarithmic norm and the effective vertical part gives
$$
(D')^2_{\rm Ar}\le D^2_{\rm Ar}+2nk\log a. \tag{4}
$$
In the smooth situation the vertical part is a combination of full fibers, so removing it has the required sign. Arithmetic Riemann–Roch gives
$$
2\log\operatorname{vol}F=-D^2_{\rm Ar}+(D,\omega)_{\rm Ar}
-2\chi(\mathcal O_{\mathcal X})+O_K(n).
$$
In the normalization being used, $(D,\omega)_{\rm Ar}=0$ by van der Lugt, Theorem 4.5.1, and the indicated Euler characteristic depends only on $E/K$. It follows that (4) is at most $-2\log\operatorname{vol}T+O_{E,K}(n)$.

We record the origin of the leading coefficient. In the product $L^2$ Euclidean measures the unit body has $-2\log\operatorname{vol}_{L^2}T=kn\log n+O_K(n)$. This follows either by integrating the blocks of real dimensions $n$ and $2n$, or by comparison with their product of fixed-radius balls, since the number of blocks is fixed. For the change to Faltings measure, the determinant bound in §1.7.5 as applied in §4.7 contributes at most
$$
k\bigl(\tfrac12 n\log n-\log(n!)\bigr)+O_{E,K}(n)
=-\tfrac12 kn\log n+O_{E,K}(n)
$$
to the negative twice logarithm. The constants are uniform in $L,X$ because every complex fiber is a translate of the fixed complex elliptic curve. Combining these estimates gives
$$
(D')^2_{\rm Ar}/k\le\tfrac12 n\log n+O_{E,K}(n). \tag{5}
$$
The second half of the $n\log n$ term in the usual discriminant argument is an archimedean pair estimate applied *after* (4). Thus (5) uses the small section itself.

### Passage to the fixed elliptic curve

Let $F'/K$ be a finite Galois extension splitting the orbit of $R$. Smooth base change of the model stays smooth and the pullback of $D'$ is the sum of the $n$ sections, with multiplicity one. After choosing one as origin we identify the resulting model with the elliptic good model. The projection formula multiplies the self-intersection by $[F':K]$. At this level every section $P$ has $(P,P)_{\rm Ar}=0$, by adjunction and the everywhere-good case of Theorem 4.5.1. For distinct sections $P,Q$ the Faltings–Hriljac formula gives
$$
(P-Q,P-Q)_{\rm Ar}=-2[F':\mathbf Q]\hat h(P-Q).
$$
The subtracted sections on the left denote a degree-zero divisor. All finite fibers are irreducible, so its vertical correction is zero. Our height uses $(0)$, which accounts for the factor two. Expanding the square and then summing the sections in $D'$ proves the identity
$$
(D')^2_{\rm Ar}/k=\sum_{i,j}\hat h(R_i-R_j).
$$
This proves (1). The variance identity for a quadratic form gives
$$
\hat h(Y_i-\bar Y)=\frac{1}{2n^2}\sum_{j,t}\hat h(Y_j-Y_t)
=\frac{N^2}{2n^2}\sum_{j,t}\hat h(R_j-R_t).
$$
The equality for each $i$ uses Galois transitivity, since the barycenter is invariant. This proves (2).

For an $n$-covering $\pi$, the class $[nR-\pi(R)]$ in $\operatorname{Pic}^n(X_{\overline K})$ is constant as $R$ varies, with $E$ identified with $\operatorname{Pic}^0 X$. It is $K$-invariant. Its obstruction in $\operatorname{Br}(K)$ vanishes at every completion because $X$ has a point there. Brauer reciprocity therefore gives a genuine line bundle $L$ in the class. For this choice $\pi(R_i)=[nR_i-L]$, and $\sum_i[nR_i-L]=0$ since $\sum_i(R_i)\sim L$. This proves (3).

### A restriction on these very same fields at every finite place

Let $v$ be a finite place of $K$, put $q_v=\#k_v$, fix $f\ge1$, and write $s_{v,f}$ for the number of $K$-embeddings of $K(R)$ into the unramified degree-$f$ extension of $K_v$ for the chosen embedding of $K$. Equivalently it is the sum of the local degrees over unramified factors having residue degree dividing $f$. Set $A_{v,f}=\#E(\mathbf F_{q_v^f})$. For every finite set $S$ of such places and any $f_v$ we have
$$
\sum_{v\in S}\frac{\log q_v}{k}
\max\left(0,\frac{s_{v,f_v}^2}{A_{v,f_v}}-s_{v,f_v}\right)
\le n\log n+O_{E,K}(n). \tag{6}
$$
In particular $s_{v,f}=O_{E,K,v,f}(\sqrt{n\log n})$ for each fixed $v,f$. The same orbit works at all places.

Indeed, over a chosen completion of the common normal field, reduce the $s=s_{v,f}$ points defined in the unramified degree-$f$ extension. They occupy at most $A=A_{v,f}$ residue classes on the torsor, by its local triviality. Counting ordered pairs in each class gives at least $\max(0,s^2/A-s)$ distinct-index ordered pairs with equal reductions. Their local intersection multiplicities, normalized to give a uniformizer of $K_v$ valuation one, are at least one. Here it matters that the two points lie in an extension unramified over $K_v$. The other local intersections between distinct sections are nonnegative. The whole orbit is Galois stable, so summing over places in the splitting field and dividing by its absolute degree produces the factor $(\log q_v)/k$.

At infinity the Green contribution to the distinct-pair intersection sum is bounded below by $-\tfrac12kn\log n-O_{E,K}(n)$ before absolute normalization. This is Elkies' genus-one energy bound, with intersection contribution equal to minus the logarithmic Green function of van der Lugt, Theorem 1.3.4. There are no diagonal self-intersections. Subtracting the archimedean lower bound from (5) proves (6).

### Application to prime powers

For an everywhere locally soluble genus-one curve its period equals its index. For example, the minimum positive degree of a rational Picard class is the period, the Brauer obstruction above vanishes, and Riemann–Roch gives an effective divisor in that degree. Thus (3) applies at $n=p^m$ for every class of exact order $p^m$ and every $p^m$-Selmer lift. If a fixed curve over $\mathbf Q$ has potentially good reduction everywhere, one fixed finite extension $K$ suffices to obtain the good model used here. For $p\nmid[K:\mathbf Q]$ restriction preserves the exact order by corestriction. This includes the fixed CM curves of rank at least two in the project.

The totally split witnesses of R2746 have a quadratic lower bound at a fixed auxiliary place. The small absolute-height witnesses here may have different fields. Inequality (6) bounds even the fraction of their embeddings that land in a fixed finite unramified local field. Comparing the two estimates on a common orbit would require an additional arithmetic input; the bounds above by themselves give no conclusion on the number of primes at which the usual primary group is finite.

## Sources

- P. Hriljac, *Splitting fields of principal homogeneous spaces*, in *Number Theory*, Lecture Notes in Mathematics **1240** (1987), 214–229.
- S. van der Lugt, [*Arakelov intersection theory applied to torsors of semi-stable elliptic curves*](https://www.universiteitleiden.nl/binaries/content/assets/science/mi/scripties/vanderlugtmaster.pdf), Theorems 1.3.4, 4.5.1 and §4.7, especially the self-intersection inequality on printed page 57 and the determinant and volume estimates on pages 58–60.
- P. Hriljac, *Heights and Arakelov's intersection theory*, American Journal of Mathematics **107** (1985), 23–38; G. Faltings, *Calculus on arithmetic surfaces*, Annals of Mathematics **119** (1984), 387–424.
- L. Radičević, [*Capitulation discriminants of genus one curves*](https://arxiv.org/abs/2212.00838), Theorem 1.2 and the comparison with Hriljac in the introduction.
