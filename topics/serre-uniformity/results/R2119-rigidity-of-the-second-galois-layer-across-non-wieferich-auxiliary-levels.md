# Rigidity of the second Galois layer across non-Wieferich auxiliary levels

**Proved.** Fix $p>67$. Use the auxiliary primes $r$ and actual completed rank-two Tate lattices $T_r$ in the
[explicit residual extension theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md).
Thus $r\not\equiv\pm1\pmod p$ and $v_p(r^{p-1}-1)=1$.

Fix a common identification of the residual extensions with
$$
 0\longrightarrow C=\mathbf F_p
   \longrightarrow M
   \longrightarrow C^D=\mu_p
   \longrightarrow0,                                           \tag{1}
$$
where the extension class is a fixed nonzero generator $\beta$ of the cyclotomic line specified in the residual theorem. The identification need not preserve the originally chosen symplectic bases. Write
$$
                          q_p(r)=\frac{r^{p-1}-1}{p}\bmod p.
$$

For each $r$, the second Galois layer defines a canonical class
$$
                    c_r\in H^1(\mathbf Q,\mathbf F_p(1))
                                  =\mathbf Q^\times/\mathbf Q^{\times p}.
                                                               \tag{2}
$$
It is obtained by taking the inverse image of $C$ under multiplication by $p$ on $T_r/p^2T_r$ and then dividing by $C$ in the kernel. In the common bases it is the lower-left extension class.

There is a single $\Lambda_p\in\mathbf F_p^\times$, independent of $r$, such that in additive Kummer notation
$$
                     \boxed{c_r=\frac{\Lambda_p}{q_p(r)}[r].}    \tag{3}
$$
In particular the local restrictions of all $c_r$ at $p$ agree and are nonzero.

Moreover, at a fixed $r$, the determinant, the given residual representation, the class $c_r$, unramifiedness away from $rp$, and trace $1+r$ on a Frobenius lift at $r$ determine the representation on $T_r/p^2T_r$ up to strict conjugacy. The determinant here is the cyclotomic character modulo $p^2$.

The proof gives an arithmetic comparison of the different levels. It does not identify $\Lambda_p$ as an explicit number or equate the global Galois representations for distinct $r$.

## 1. Definition of the second extension

Write $H_r=T_r/p^2T_r$. Under (1) we have
$$
                 0\longrightarrow M\longrightarrow H_r
                    \xrightarrow{p}M\longrightarrow0,            \tag{4}
$$
where the kernel is identified with $M$ by multiplication by $p$ on representatives. For an extension of $M$ by $M$ the map obtained by lifting an element of the quotient and multiplying by $p$ is an endomorphism of $M$. It is well defined since the kernel is killed by $p$. For (4) it is the identity.

Let $B_r$ be the inverse image of $C$ on the right and set $Q_r=B_r/C$, using the copy of $C$ on the left. Then
$$
          0\longrightarrow C^D\longrightarrow Q_r
                            \longrightarrow C\longrightarrow0  \tag{5}
$$
is killed by $p$. Its extension class is (2).

Concretely, choose bases of $T_r/p^2T_r$ lifting the common basis of $M$, with first vector reducing to the generator of $C$. Write the Galois action as
$$
                     \rho_r(g)=
                      \begin{pmatrix} *&*\\p\,c_r(g)&*\end{pmatrix}.
$$
The function $c_r(g)$ modulo $p$ is a cocycle for the cyclotomic action. Changes of lifted basis alter it by a coboundary. This is the cocycle of (5).

## 2. The global class is a nonzero multiple of the auxiliary prime

We compute with the actual cusp class before changing bases. On
$Y_r=X_{\mathrm{ns}}^+(p)\times_{X(1)}X_0(r)$ take
$$
       u_r=r^{12}\frac{\Delta(rz)}{\Delta(z)},\qquad
       D_r=\operatorname{div}(u_r)/p
                          =(r-1)(Z_\infty-Z_0),
                                                               \tag{6}
$$
where $Z_\infty,Z_0$ are the reduced cusp fibres. Each fibre has $(p-1)/2$ points, since the nonsplit-normalizer cover has degree $p(p-1)/2$ and ramification index $p$ there.

The class (5), in the endpoint bases given by $D_r$ and pairing with $D_r$, is the $[p]$-Kummer class of $D_r$ followed by this pairing. Indeed a lift of $D_r$ under $[p]$ gives exactly the cocycle in (5) when its differences are projected to $M/C$.

We recall how to evaluate the pairing even at intersecting divisor representatives. If $\operatorname{div}(u)=pD$ and $D=\sum n_P P$, use uniformizers $t_P$ and set
$$
                            u[P]=(u\,t_P^{-pn_P})(P).
$$
Then evaluation at the class of $D$ is represented by
$$
                          \prod_P N(u[P])^{n_P}                \tag{7}
$$
modulo $p$-th powers, up to inversion of the pairing convention. To verify this, move $D$ to a linearly equivalent divisor $D+\operatorname{div}(h)$ with disjoint support. Weil reciprocity for the tame symbols of $u,h$ gives (7), since at $P$ one has $v_P(h)=-n_P$, the leading factor involving $h$ is raised to $pn_P$, and every sign is a $p$-th power. A change of uniformizer also changes (7) by a $p$-th power.

One may do this calculation after extending to $\mathbf Q(\zeta_{pr})$, of degree prime to $p$ by (1) on the primes. Restriction on $p$-Kummer classes is then injective. On each branch above infinity the Tate $p$-frame gives the uniformizer $t=q^{1/p}$, with $q=t^p$. The leading coefficient of $u_r$ is $r^{12}$. Above zero use the uniformizer pulled back by the $r$-Fricke involution, which sends $u_r$ to $r^{12}/u_r$. Its leading coefficient is one.

Thus the cusp self-evaluation in (7) is
$$
                  \left[r^{\,12(r-1)(p-1)/2}\right].
                                                               \tag{8}
$$
This class is nonzero because $p\nmid6(r-1)$ and $v_r(r)=1$. Changing the endpoint identifications multiplies its additive Kummer coordinate by a nonzero scalar. We have proved
$$
                                 c_r=b_r[r],\qquad b_r\ne0.     \tag{9}
$$
Its localization at $p$ lies in the one-dimensional rational unit line and is nonzero by the non-Wieferich assumption. The Fermat quotient is a linear isomorphism from the rational $p$-adic unit quotient to $\mathbf F_p$.

## 3. The local rigidity argument

Put $U=\mathbf Q_p(p^{1/(p+1)})$. The residual theorem identifies all actual finite flat models of $M$ over $\mathcal O_U$ under the common generic identification. Denote this model by $\mathcal M$, and the flat endpoint models by $\mathcal C,\mathcal C^D$. Their Oort--Tate parameter valuations are $p-1$ and $2$. Both special fibres are $\alpha_p$ over the algebraic closure of the residue field.

The two actual finite flat models of (4) for primes $r_1,r_2$ give extensions $\mathcal H_1,\mathcal H_2$ of $\mathcal M$ by itself. For any $a\in\mathbf F_p$ take their affine Baer combination
$$
                          \mathcal H=(1-a)\mathcal H_1
                                                 +a\mathcal H_2.
                                                               \tag{10}
$$
This is a finite flat extension, obtained by pullback along the diagonal followed by pushout using the indicated linear combination on the kernels. The lifting-and-multiplication map to $\operatorname{End}(\mathcal M)$ is additive on Baer extensions. Therefore it is still the identity for (10).

Take the inverse image $\mathcal B$ of $\mathcal C$ on the quotient side of (10), and divide by $\mathcal C$ on the kernel side. We obtain the finite flat sequence
$$
         0\longrightarrow\mathcal C^D\longrightarrow\mathcal Q
                            \longrightarrow\mathcal C\longrightarrow0.
                                                               \tag{11}
$$
The generic class of (11) is
$$
                          (1-a)c_{r_1}|_U+a c_{r_2}|_U.
                                                               \tag{12}
$$
This is because pullback and pushout are additive on extensions. Also
$$
                                   [p]\mathcal B=\mathcal C     \tag{13}
$$
as fppf sheaves, including after passage to the special fibre.

Suppose that the two local restrictions of (9) at $p$ were distinct. They belong to the same one-dimensional unit line, and restriction to $U$ is injective since $[U:\mathbf Q_p]=p+1$. Thus one could choose $a$ in (10) for which (12) is zero.

A generically split extension (11) is integrally split. Indeed the closure of a generic complement is finite flat, with connected special fibre inside $\mathcal Q$. Its map to $\mathcal C$ is a generic isomorphism. The order-$p$ minimality argument of Section 5 of the residual theorem makes this map an integral isomorphism. Hence $\mathcal Q$ on the geometric special fibre would be $\alpha_p^2$.

Write a subscript $s$ for geometric special fibres. The relative Frobenius on $\mathcal Q_s$ is zero. Thus the image of the relative Frobenius on $\mathcal B_s$ lies inside $\mathcal C_s^{(p)}$. Verschiebung on this last subgroup is also zero because $\mathcal C_s=\alpha_p$. Functoriality and the identity $[p]=VF$ now give
$$
                            [p]\mathcal B_s=0 .
$$
This contradicts (13). In particular the argument does not require that every affine combination (10) lift to a $p$-divisible group.

The restrictions of all the classes $c_r$ at $p$ are therefore equal. Applying the rational unit coordinate to (9) yields
$$
                                 b_r q_p(r)=\Lambda_p\ne0,
$$
which proves (3).

## 4. Strict uniqueness at the fixed auxiliary level

Fix $r$. Take two lifts $\rho_1,\rho_2$ to $\mathbf Z/p^2$ with the properties in the statement and the same identified residual representation $\overline\rho$.

Their difference
$$
               X(g)=\bigl(\rho_2(g)\rho_1(g)^{-1}-1\bigr)/p
$$
is a cocycle with values in $\mathfrak{sl}_2(\mathbf F_p)$ for the adjoint action of $\overline\rho$. Equality of determinants gives the trace-zero condition. Equality of (2) for the two lifts makes its lower-left quotient a coboundary in the cyclotomic line. Conjugating by a matrix congruent to the identity modulo $p$ removes that coboundary.

Now $X$ has upper triangular values, and its diagonal coefficient $h$ is a cocycle with trivial action. It is unramified outside $rp$. Since $r\not\equiv1\bmod p$, it has no possible ramified order-$p$ component at $r$. By Kronecker--Weber, the space of such global characters is one-dimensional and generated by the degree-$p$ layer of the cyclotomic $\mathbf Z_p$-extension.

At $r$ the residual local extension splits, by the calculation in Section 3 of the residual theorem. On a Frobenius lift the two residual diagonal entries are $1,r$. The difference of the lifted traces, divided by $p$, is therefore
$$
                                  (1-r)h(\operatorname{Frob}_r).
$$
Both traces are $1+r$ by assumption. The cyclotomic degree-$p$ character is nonzero on $\operatorname{Frob}_r$ by $q_p(r)\ne0$. As $1-r\ne0$ modulo $p$, it follows that $h=0$.

The remaining cocycle takes values in the upper-right line $\mathbf F_p(-1)$. The residual theorem identifies its global cohomology, unramified outside $rp$, with the line generated by the nonzero extension class $\beta$. The adjoint coboundary of $\operatorname{diag}(1,-1)$ has upper-right class equal to $2\beta$ up to sign. Since $p$ is odd, another strict conjugation removes the entire remaining difference, including any upper-right coboundary.

This proves strict uniqueness. The actual lifts have the prescribed Frobenius trace at $r$ because split toric uniformization gives a trivial quotient and a cyclotomic toric submodule on the corresponding rank-two rational Tate component.

## 5. What the comparison fixes

The class $c_r$ in (2) changes if one independently changes the endpoint bases of the common residual extension. Once (1) is fixed, its equivariant automorphisms act by the same scalar on the two endpoints. Indeed the characters are distinct and the extension class is nonzero. Such automorphisms leave (2) unchanged. Thus the comparison in (3) is independent of further choices of isomorphism with the fixed residual model.

Formula (8) computes the class in the actual cuspidal basis. Formula (3) gives the comparison after normalizing the opposite residual extension across all auxiliary primes. The two normalizations carry different information. No equality of the full higher Galois towers has been used.

The original rational points have to satisfy these Galois conditions simultaneously. A further argument is required to convert that fact into a uniform exclusion.

## Inputs

* [The explicit wild residual extension and uniqueness of its integral local models](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), especially Sections 3 and 5.
* [The actual cusp class and its order](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md), Section 2.
* J. Tate and F. Oort, *Group schemes of prime order* (1970), Theorem 2 and the local model description, for the order-$p$ parameters used in Section 3. [Paper](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf).
