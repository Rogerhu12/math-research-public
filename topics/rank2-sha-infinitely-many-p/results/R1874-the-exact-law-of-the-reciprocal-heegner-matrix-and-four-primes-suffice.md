# R1874 — The exact law of the reciprocal Heegner matrix and four primes suffice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-law-of-the-reciprocal-heegner-matrix-and-four-primes-suffice.md)。以下保留全部证明正文。

# The exact law of the reciprocal Heegner matrix and four primes suffice

Take $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, any sufficiently large ordinary $p$, $b\ge1$, $R=\mathbf Z/p^b$, and the pair $J=\{i,j\}$ of [the three-prime matrix theorem](../notes/2026-12-11-the-smith-factors-of-actual-three-prime-heegner-matrices-and-the-entire-usual-primary.md). Use precisely its tests on the three fixed points. Every further prime is distinct, outside $J$, inert in $K$ and has Frobenius conjugate to complex conjugation on $E[p^b]$. This is condition (1) there.

Take a list $D$ of $n$ such primes. Use **the same list** as conductors and probes, with a zero diagonal:
$$
        B_{wv}=\begin{cases}
          \operatorname{Kum}^+_w(D_iD_jD_vY[ijv]), & w\ne v,\\
          0,& w=v .
        \end{cases}                                                   \tag{1}
$$
This matrix needs only the actual reductions at the indicated distinct primes. For example the test with $n=4$ uses four points and twelve readings. We prove
$$
   \boxed{\quad T=\Sha(E/\mathbf Q)[p^\infty]\text{ is finite}
         \quad\Longleftrightarrow\quad
       \exists b,J,\ |D|=4:\ \det B\ne0\ \text{in } R.\quad}            \tag{2}
$$
In the infinite case *all* matrices (1) factor through $R^2$ at *every* depth. Indeed the positive triple classes then lie in the fixed two-generator space of the three-prime theorem or are zero. Their local finite coordinates on the diagonal are zero by transversality, so that same argument applies without a disjoint list.

Here is the exact distribution for the finite case. Write $h=v_p(\mu_p)$ for the valuation of the original integral scalar as there. List the exponents of $T$ as $e_1\ge\cdots\ge e_g>0$ with both copies included, and extend the list by zeros. Then $e_i\le h$. Take $b>2h$ and put $l=b-h$. Densities in this note are **successive** relative prime densities. Each new prime is sampled among the allowed primes with all earlier primes fixed. Equivalently take the innermost limit for the last prime first. We only claim this iterated law.

Up to multiplication of rows and columns by units, the law of $B\bmod p^l$ is the law of
$$
         \left(\sum_{\nu=1}^{g/2}p^{h-e_{2\nu}}
                  (X_\nu Y_\nu^{\rm t}-Y_\nu X_\nu^{\rm t})
                      +p^h U\right)\operatorname{diag}(c_1,\ldots,c_n).
                                                                        \tag{3}
$$
Here $X_\nu,Y_\nu$ are independent uniform $n$-vectors, $U$ is an independent uniformly distributed alternating matrix, and the $c_i$ are independent uniform scalars, independent of all the other variables. All entries are sampled over $\mathbf Z/p^l$. In particular (3) gives the law of the actual Smith invariants at this precision. Row and column units mean the law on the quotient by those changes, without any attempt to prescribe compatible markings in different residue fields.

For even $n\ge2$ and $b>(n+1)h$ the **minimum determinant valuation** is
$$
                            d_n=nh-\sum_{i=1}^n e_i .                   \tag{4}
$$
Its relative density is as follows. Put $a=\#\{i:e_i>e_n\}$, $k=n-a$, and, if $e_n>0$, put $d=\#\{i:e_i=e_n\}$. Then the answer is
$$
 (1-p^{-1})^n
 \prod_{j=0}^{a-1}(1-p^{j-n})
 \prod_{j=1}^{k/2}(1-p^{-(2j-1)})
 \begin{cases}
     \prod_{j=1}^{k/2}(1-p^{-(d-k+2j)}),& e_n>0,\\
     1,&e_n=0 .
 \end{cases}                                                          \tag{5}
$$
For four primes this tends to one uniformly as $p$ grows. The loss from using $l$ instead of $b$ is accounted for by the bound on $b$ in (4). In particular a criterion equivalent to (2) uses any one sufficiently large depth for that $p$ and any admissible $J$ at that depth, without selecting the unknown group factors.

## 1. A perfect alternating form from ordinary reciprocity

Keep $T$ finite. Write $X=S_J^+\simeq T$, $S_J^-=Rz$ with $k_J=p^h z$ as proved in the three-prime theorem. Choose dual finite and transverse coordinates $f_v,t_v$ on each positive local plane, so its pairing is $ft'+tf'$. Let $L_v=f_v|_X\in X^*=\operatorname{Hom}_R(X,R)$. At a set $D$ relax the positive condition there and retain transversality at $J$, giving $H_D$. The singular map $t_D$ has kernel $X$, and its image is the kernel of
$$
                    R^D\longrightarrow X^*,\qquad
                            u\longmapsto\sum_{v\in D} u_v L_v
$$
by Poitou–Tate. When the $L_v$ generate $X^*$ the module $H_D$ is free of rank $|D|$, by the length and residual calculation of the three-prime theorem. We can always enlarge $D$ to ensure this, without changing any existing class.

For each $v$ choose $y_v\in H_{\{v\}}$ with $t_v(y_v)=p^h$, possible since $p^hX=0$. It is unique modulo $X$. There is a well-defined isomorphism
$$
                \Phi:X^*\longrightarrow X,\qquad
                          L_v\longmapsto p^l y_v.                      \tag{6}
$$
Indeed the right side is in $X$ and is unaffected by the choice since $l>h$. The rows span by the simultaneous row prescription. Given a relation $\sum u_v L_v=0$, take $y\in H_D$ with $t_D(y)=u$. Then $\sum u_v y_v-p^h y\in X$ and multiplication by $p^l$ proves the relation on the right of (6). Conversely if $\sum u_v p^l y_v=0$, enlarge $D$ until $H_D$ is free, extending $u$ by zeros. Then $\sum u_v y_v=p^h y$ in that free module, hence $t_D(y)\equiv u\bmod p^l$. Since $p^lX=0$ this gives the original relation. Injectivity implies bijectivity by the orders.

The form $(L,L')\mapsto L(\Phi L')$ takes values in $p^l R$. It is alternating. For two distinct primes global reciprocity for $y_v,y_w$ gives
$$
                   p^h(f_w(y_v)+f_v(y_w))=0
$$
since the common transverse terms at $J$ vanish. At one prime $2p^h f_v(y_v)=0$ by self-pairing. Thus these sums of finite coordinates vanish modulo $p^l$. After multiplying by $p^l$ they vanish in $R$ since $2l>b$. This proves the assertion on generators. In particular
$$
                f_w(y_v)\bmod p^h=
                    \frac{L_w(\Phi L_v)}{p^l}\quad\text{in }\mathbf Z/p^h.
                                                                        \tag{7}
$$
This division is the canonical isomorphism $p^l R\to\mathbf Z/p^h$. When $h=0$, $X=0$ and (7) imposes no restriction. The form divided by $p^l$ is perfect into $\mathbf Z/p^h$ in the sense of finite-module duality. Splitting off elements of maximal order and partners with primitive pairing of that order gives a symplectic basis in pairs of orders $p^{e_{2\nu}}$ and coefficients $p^{h-e_{2\nu}}$. The generated pair is a direct orthogonal summand by subtracting the two pairing coordinates. This proves the asserted paired form inductively.

## 2. The distribution without unproved independence assumptions

For distinct $v,w$ put $A_{wv}=f_w(y_v)\bmod p^l$, and put zero on the diagonal. This is alternating by Section 1, and depends on no choice of $y_v$ since $X$ is killed by $p^h$. By the finite-to-singular formula for $k_{J+v}$ applied to $k_J=p^h z$, one has
$$
                    t_v(k_{J+v})=p^h c_v
$$
with $c_v\bmod p^l$ equal up to a unit to the negative finite reading of $z$ at $v$. Subtracting $c_v y_v$ leaves a class in $X$, whose finite readings are divisible by $p^l$. Thus $B\equiv A\operatorname{diag}(c_v)\bmod p^l$. In particular no division of an undetermined class by $p^h$ is used.

At a new $w$ the module on which we ask for the positive finite row is generated by $X$ and the previously chosen $y_v$. A functional on this module is exactly a functional $L$ on $X$ and values $r_v\in R$ subject to
$$
                         p^l r_v=L(\Phi L_v).
$$
Indeed any relation modulo $X$ among the $y_v$ has every coefficient divisible by $p^l$, by looking separately at each singular coordinate. These are exactly the relations (6). Therefore conditional on $L_w=L$ the new entries are independent uniform lifts of (7) modulo $p^l$. Here $l>h$ is essential. The negative row on $Rz$ is independently uniform.

To justify the counting form of the row assertion, one may mark the residual and higher torsion at each prime by choosing a Frobenius representative above the specified matrix of complex conjugation. In the finite joint translation extension the fiber there is a coset of the entire simultaneous translation group, by the injection and matrix-algebra proof in Section 2 of the three-prime theorem. Uniform counting of the fiber projects by the square map on evaluations to the uniform functionals in the two signs, since twice the sign projections are surjective. This counting is also obtained by picking primes in the indicated conjugacy condition and a uniform conjugate above the specified base matrix. All elements of a joint conjugacy class have equal multiplicities, and the projection to the base conjugacy class has constant fiber size on that joint class. Conjugation changes local bases only by units on the one-dimensional readings. Rescaling $f_v$ rescales the dual $t_v$ inversely, hence rescales $y_v$ modulo $X$ by the original unit. It acts on $A$ by simultaneous row and column scaling. The units relating $c_v$ to the negative reading can be discarded on the column side. Thus removing all frames preserves the asserted law on equivalence classes. Successive conditional laws depend on earlier data only through these finite coordinates and (7), so taking successive limits gives the distribution described here.

In symplectic coordinates the uniform $L_v$ give the independent pairs of columns in (3) modulo $p^h$. The conditional independent lifts above and skew symmetry give the remaining $p^h U$. Arbitrary independent lifts of the symplectic coordinates can be used since changing them alters the matrix only by multiples of $p^h$. This proves (3).

## 3. Sharp determinant and its frequency

For even $n$ expand the Pfaffian of the alternating part of (3). Each displayed rank-two wedge can occur only once. This follows by multilinear expansion in the entries, pairing terms with interchanged repeated vectors, or by exterior powers over the rational polynomial ring followed by integrality of the resulting Pfaffian identity. Thus every term has valuation at least $d_n/2$, obtained by taking the largest $n/2$ available pair exponents and completing with $U$ as needed. The same bound holds **for every list**, since the alternating matrix for a given list is a lift of (7), hence has the displayed shape with some $U$. The determinant is the square of the Pfaffian times the product of the scalar column factors, so equality requires all $c_i$ units, of probability $(1-p^{-1})^n$.

For the leading term mod $p$, all $a$ columns of weights strictly above the cutoff must occur. They have to be independent modulo $p$, with probability $\prod_{j=0}^{a-1}(1-p^{j-n})$. Upon a change of basis sending them to the first coordinate vectors, the remaining leading Pfaffian is the ordinary Pfaffian on the complementary $k$ coordinates. If $e_n=0$ this is a uniform alternating form there. Counting symplectic bases gives nondegeneracy probability $\prod_{j=1}^{k/2}(1-p^{-(2j-1)})$. If $e_n>0$ the form is the pullback by a uniform map from the $k$-space to a symplectic $d$-space. Its probability of nondegeneracy is
$$
              \frac{|\operatorname{Sp}_d|\,|\operatorname{GL}_k|}
              {|\operatorname{Sp}_{d-k}|\,|\operatorname{Sp}_k|\,p^{dk}}
            =\prod_{j=1}^{k/2}(1-p^{-(2j-1)})(1-p^{-(d-k+2j)}).
$$
Indeed the symplectic group acts transitively on nondegenerate $k$-planes with the displayed block stabilizer and one chooses any ordered basis on the plane. The equality follows by choosing successively a nonzero vector and its partner of pairing one, which gives $|\operatorname{Sp}_{2s}|=p^{s^2}\prod_{j=1}^s(p^{2j}-1)$. This proves (5). Its positivity proves sharpness and (2), since $l>nh\ge d_n$.

Thus if the whole usual primary is finite, four moving primes attain the sharp minimum with probability $1-O(1/p)$ at every depth $b>5h$. In the infinite case not one list works at any depth. Establishing a successful list at infinitely many different study primes is still required.
