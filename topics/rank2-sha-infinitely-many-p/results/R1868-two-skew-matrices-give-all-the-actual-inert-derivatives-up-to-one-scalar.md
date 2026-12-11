# R1868 — Two skew matrices give all the actual inert derivatives up to one scalar

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-skew-matrices-give-all-the-actual-inert-derivatives-up-to-one-scalar.md)。以下保留全部证明正文。

# Two skew matrices give all the actual inert derivatives up to one scalar

Fix $p,F$ as in [the strict-space calculation](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md) with the same curve and one compatible marking. Use the entire set $\mathcal P$ of good primes $i\ne p$ inert in $F$ and in $\mathbf Q(\sqrt{-3})$, $i\equiv-1\bmod p$. Fix a generator of each relative inertia group, using the order sequence with the same local reciprocity convention at all conductors. For finite $I\subset\mathcal P$ let $k_I$ denote the **actual** mod-$p$ Kummer derivative there with old conductor one, and put $s=(-1)^{1+|I|}$. Write $V^\epsilon=\operatorname{Sel}_p(E/F)^\epsilon$, $d_\epsilon=\dim V^\epsilon$. Then $V^+=V$ by restriction. The dimensions $d_+,d_-$ are even and odd respectively by $p$-parity over $\mathbf Q$ for $E$ and the quadratic twist, since their root numbers are opposite. We use the usual rational $p$-parity theorem and the parity of the dimension of the finite alternating quotient of the primary group.

There are skew matrices for the two signs
$$
       K^\epsilon_I=
       \begin{pmatrix}0&-(L_I^\epsilon)^{\rm t}\\
                      L_I^\epsilon&M^\epsilon_{II}\end{pmatrix}.       \tag{1}
$$
Here $L_i^\epsilon$ is just a row of finite localization on the original $V^\epsilon$. The other entries use relaxed global classes, chosen once simultaneously for the entire prime set, **without using the Heegner derivatives**. For $s$ the matrix has odd order. Write $w^s_I$ for the global class obtained from its signed Pfaffian cofactor vector by the isomorphism below. There exist explicit local nonzero comparison factors $\alpha_i$ and one scalar $C_F\in\mathbf F_p$ independent of $I$ such that
$$
 \boxed{\displaystyle
       k_I=C_F\,\prod_{i\in I}(-\alpha_i)\,
                             \operatorname{Pf}(K^{-s}_I)\,w^s_I .}     \tag{2}
$$
The empty Pfaffian is one. At an inert study prime the normalized logarithm of every odd derivative has the scalar formula
$$
 \frac{\log_E Z_{1,I}}p\bmod p
       =-C_F\prod_{i\in I}(-\alpha_i)\operatorname{Pf}(K^-_I)
               \operatorname{Pf}
               \begin{pmatrix} K^+_I&-\Lambda_I^{\rm t}\\
                               \Lambda_I&0\end{pmatrix},               \tag{3}
$$
where $\Lambda_I$ is the single row of normalized localization at $p$ on the relaxed positive classes. On their ordinary subspace it is $\lambda$ of the strict-space calculation. In particular for $d_+=4$ the positive Pfaffian at a triple is, up to the fixed basis sign, the determinant of its three rational rows and $\lambda$. Formula (3) supplies the other factor and the **same normalization for every triple**.

## 1. Local coordinates and the comparison in both signs

At $i\in\mathcal P$ the residual representation is trivial over the local field $F_i$ because rational Frobenius $g$ satisfies $g^2=-i$ on reduction. Local cohomology in each reflection sign has two lines, finite (unramified) and transverse (killed by the totally ramified ring class extension at $i$). Indeed the local extension with $i$ omitted is split since the prime ideal is rational principal. With $i$ included its inertia group is the cyclic nonsplit torus quotient of order $i+1$, conjugation acting by inversion. The kernel in cohomology is the space of homomorphisms from this quotient to $E[p]$. The two lines are complementary and isotropic for the symmetric local Tate pairing with Weil coefficients. For the transverse line use the fact that cup products of scalar homomorphisms factoring through the same cyclic quotient vanish for odd $p$. The two signs are orthogonal and each local plane is perfect.

Choose finite coordinates $f_i^\pm$ by taking bases $e_\pm$ of the respective $g$-eigenspaces on evaluation at arithmetic Frobenius of $F_i$. Use transverse coordinates $t_i^\pm$ dual under the Tate pairing, so the pairing on each plane is $ft'+tf'$. Extend each coordinate by zero on the complementary line. Write $S_I^\epsilon$ for the signed Selmer group with the transverse condition exactly at $I$. Then
$$
        k_I\in S_I^s,\qquad
        t_i^{-s}(k_{I+i})=\alpha_i f_i^s(k_I)
                    \qquad(i\notin I),                               \tag{4}
$$
where $I+i$ denotes adjoining the prime.

We verify the normalization. Away from $I$ the conditions follow from the strict-space calculation. At a factor $i$ the point after $D_i$ reduces to zero in the $p$-completion, since inertia acts trivially on reduction and $\sum_{j=0}^i j$ is divisible by $p$. Thus its Kummer image restricts to zero on the local ring class field, giving transversality. For the comparison, before $D_i$ the new point has zero relative trace and reduces to $g$ applied to the old point. Evaluate the descent cocycle on an inertia lift of the fixed generator. If $P$ is the point before $D_i$ and $pQ=D_iP$, the cocycle value is
$$
                 (\sigma_i-1)Q-\frac{i+1}{p}P
$$
by $(\sigma_i-1)D_iP=(i+1)P$ and uniqueness of division of this difference in the completed ring class points. Its reduction is $-((i+1)/p)g$ applied to the old reduction. On an old reduction $A$, the unramified Kummer cocycle on Frobenius is $(g^2-1)(A/p)=-((i+1)/p)A$. These formulas use actual multiplication on $E[i+1]/pE[i+1]\to E[p]$, which is bijective under multiplication by $(i+1)/p$ even if $p^2\mid i+1$. All choices can first be made with algebraic points modulo prime-to-$p$ torsion.

Consequently the inertia evaluation in (4) is $g$ applied to the unramified evaluation. Its dual coordinate, starting with $e_s$, is the local pairing of the finite vector $e_{-s}$ with the transverse vector of inertia value $g e_s$. These two numbers for $s=\pm$ coincide, since $e_p(e_-,e_+)=e_p(e_+, -e_-)$ for the Weil pairing and the scalar local cup convention is the same. This common nonzero number defines $\alpha_i$. The check avoids dividing by an extra factor of $p$ in deep tame inertia groups.

## 2. Two simultaneous matrix presentations

Work in one sign and suppress it. Choose a basis of $V^\epsilon$ and let $L_i$ be its $f_i$ row. In the direct sum $D=\bigoplus_{i\in\mathcal P}\mathbf F_p$ put $D_0=\ker L^{\rm t}$. The union of the spaces relaxed at finite subsets has an exact sequence
$$
       0\longrightarrow V^\epsilon\longrightarrow
       H_{\rm rel}^\epsilon\xrightarrow{\,t\,}D_0\longrightarrow0 .
$$
Indeed for each finite list the Poitou–Tate comparison sequence for the self-dual finite conditions and their relaxations gives image the annihilator of the ordinary Selmer localizations. Projection to either reflection sign preserves exactness and identifies this annihilator with the stated kernel. This works over $F$ with the same finite conditions at $p$ throughout. Choose a linear section $z:D_0\to H_{\rm rel}^\epsilon$. Global reciprocity gives
$$
              u^{\rm t} f(z(t))+t^{\rm t} f(z(u))=0
                          \qquad(u,t\in D_0).
$$
Extend the pairing $u^{\rm t}f(z(t))$, initially on $D\times D_0$, to a skew form $M$ on $D\times D$. This is possible by skew symmetry on the reverse block and choosing zero on a complement paired with itself. The finite rows on $x+z(t)$ are now $Lx+Mt$ at **every** prime. Here $x$ is a vector in the ordinary basis. All singular vectors have finite support, so no infinite summation is involved.

For $t$ supported on $I$ the kernel of (1) is isomorphic to $S_I^\epsilon$ by
$$
                              (x,t)\longmapsto x+z(t).
$$
The upper equation requires $t\in D_0$, the lower equations impose transversality. For the odd matrix define the cofactor vector by
$$
              a_j=(-1)^{j-1}\operatorname{Pf}(K_{\widehat j}),
$$
deleting row and column $j$. It is in the kernel by Pfaffian expansion and it is nonzero exactly for nullity one, by the normal form of a skew form (or the maximal principal minors). Its image is $w^s_I$. A reordering of $I$ multiplies this class by the permutation sign, which is canceled by the even Pfaffian in (2).

Let $b_I$ denote the right hand side of (2) with $C_F=1$. It satisfies **the same exact edge equality** (4). Append $i$ last to $I$. In sign $s$ the new bottom row before its diagonal is $(L_i^s,M^s_{iI})$. Expansion of the new even Pfaffian by the last column gives $-f_i^s(w_I^s)$. In sign $-s$ the last coordinate of the new odd cofactor vector is $\operatorname{Pf}(K^{-s}_I)$. Multiplying and including the new factor $-\alpha_i$ gives (4).

## 3. Why a single scalar works on the whole graph

Write $r^\epsilon_I=\dim S_I^\epsilon$. Upon adjoining or removing one prime each dimension changes by one in absolute value, by (1) and the rank change of a bordered skew matrix. On adjoining a prime it drops precisely when some class has nonzero finite localization there. The analogous criterion for removal uses transverse localization. Indeed a nonzero reading is equivalent to the bordering row being nonzero on the old kernel for addition, and for removal use the last coordinate of the larger kernel. Call $I$ a core when $(r^s_I,r^{-s}_I)=(1,0)$.

If $k_I\ne0$ and $r^{-s}_I>0$, take a nonzero class in that opposite space. A fresh prime detecting it and $k_I$ simultaneously contradicts reciprocity with $k_{I+i}$ by (4), since both classes are transverse at every old factor. If $r^s_I\ge2$, adjoin a prime detecting $k_I$. The new nonzero derivative has opposite dimension at least one, again impossible. Thus $k_I$ vanishes off cores, precisely where $b_I$ vanishes.

For completeness, the simultaneous prime choices used here and below are available for any list of at most four nonzero signed classes. Take a basis of their span separately in each sign. The injection and matrix argument of [the strict-space calculation](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md) gives full independent translations on this basis. On the Frobenius coset of complex conjugation the square evaluations range over independent corresponding eigenlines. Each requested nonvanishing excludes one proper affine hyperplane, and $p>4$ suffices. All fresh primes can even satisfy $p\parallel i+1$.

Cores exist. Whenever both dimensions are positive, adjoin a prime detecting one nonzero class in each and decrease both. When only one dimension $r>1$ is positive it is odd. Adjoin a detecting prime to reach $(r-1,1)$ in that order of the signs, then decrease both. This terminates. Moreover the graph of cores with edges toggling a single prime is connected. Induct on the size of the symmetric difference of two cores $I,J$. Take $i\in I\setminus J$ after interchanging the two if necessary. If $I-i$ is core, use induction. Otherwise its dimensions are $2,1$ in some order. Pick a fresh $v$ detecting both core lines and one class in each of those last two spaces. Then $I+v$, $J+v$, $(I-i)+v$ are cores. The latter and $J+v$ have smaller symmetric difference. This gives a path using the two edges at $I+v$ and the last edge at $J$.

On cores $k_I$ is a scalar multiple of $b_I$. Between adjacent cores (4) compares nonzero coordinates of the two model lines by the dimension-drop criterion. Thus the scalars coincide. This proves (2) without assuming primitivity or a large-image nonvanishing theorem.

## 4. The actual local scalar

For an inert $p$, define $\Lambda$ by applying the positive normalized local Kummer reading to $x+z(t)$, then extending linearly from $V^+\oplus D_0$ to $V^+\oplus D$. This is legal since relaxation was away from $p$. On a kernel in (1) it is independent of the extension. Because $p$ splits completely over $F$ in every ring class field used here, this gives the actual logarithm of the differentiated point after dividing by $p$ and reducing. Expanding the appended Pfaffian along the last column gives (3).

As one consequence, for $d_+=4$ the negative dimension must be one or three for a nonzero triple. For $d_-=3$ its second factor apart from the local units and the common scalar is just a three-row determinant of the **negative** localizations. For $d_-=1$, writing $u_i=L_i^-$ as scalars, it is up to sign
$$
                       u_i M^-_{jk}-u_j M^-_{ik}+u_k M^-_{ij}.
$$
Indeed the upper block in (1) pairs only with the auxiliary indices. In particular across triples with two shared primes these extra factors can be compared without any Heegner input. The complete formulas do not by themselves exclude dimension four at infinitely many study primes or assert that $C_F$ is a unit.
