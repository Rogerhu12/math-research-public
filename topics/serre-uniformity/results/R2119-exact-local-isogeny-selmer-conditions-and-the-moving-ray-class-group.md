# Exact local conditions and ray class groups for the actual fundamental isogeny

**Proved.** Let $p>13$ and let $r\ne p$ be a prime with $p\nmid r-1$. Suppose that an abelian variety $A/\mathbf Q$ has good reduction away from $rp$, split purely toric reduction at $r$, and good reduction of $p$-rank zero over
$$
                         U=\mathbf Q_p(p^{1/(p+1)}).
$$
Suppose that $C\subset A$ is a rational constant subgroup of order $p$. Write
$$
                \phi:A\longrightarrow A'=A/C,
           \qquad \phi^\vee:A'^\vee\longrightarrow A^\vee .
                                                               \tag{1}
$$
Thus $C=\mathbf F_p$ and $\ker\phi^\vee=\mu_p$.

Let $F$ be a number field. At each $v\mid p$ suppose its absolute ramification index $e_v$ is at most six. Put
$$
 S=\{w:w\mid r\},\qquad
 \mathfrak m=p\mathcal O_F=\prod_{v\mid p}\mathfrak p_v^{e_v},
 \qquad b=\sum_{v\mid p}(e_v-1)f_v .
$$
Here $f_v$ is the residue degree. Let $\operatorname{Cl}_{\mathfrak m,S}(F)$ be the ray class group of finite modulus $\mathfrak m$, with the classes of primes in $S$ divided out, and let
$$
 \begin{split}
 V_S=\{[x]\in F^\times/F^{\times p}\mid
                  v_w(x)\equiv0\pmod p\text{ for every }w\notin S\},\\
 U_{j,v}=1+\mathfrak p_v^j\mathcal O_{F_v},\qquad
 W_p=\bigoplus_{v\mid p}U_{1,v}/U_{e_v,v}.
 \end{split}
$$
All vector space dimensions below are over $\mathbf F_p$.

There is a natural map
$$
                            \lambda:V_S\longrightarrow W_p
                                                               \tag{2}
$$
obtained by removing local $p$-th powers of uniformizers and the residue-field unit at the places over $p$. The two actual isogeny Selmer groups are exactly
$$
 \boxed{\begin{split}
 \operatorname{Sel}_{\phi}(A/F)
       &=\operatorname{Hom}(\operatorname{Cl}_{\mathfrak m,S}(F),\mathbf F_p),\\
 \operatorname{Sel}_{\phi^\vee}(A'^\vee/F)&=\ker\lambda .
 \end{split}}                                                   \tag{3}
$$

Writing $c_S=\dim\operatorname{Cl}(\mathcal O_{F,S})[p]$, one has
$$
 \boxed{\begin{split}
 \dim\operatorname{Sel}_{\phi}
                 &=c_S+b-\operatorname{rank}\lambda,\\
 \dim\operatorname{Sel}_{\phi^\vee}
                 &=r_1+r_2+|S|-1+c_S-\operatorname{rank}\lambda .
 \end{split}}                                                   \tag{4}
$$
In particular, if $p$ is unramified in $F$, the exact formulas become
$$
 \operatorname{Sel}_{\phi}
       =\operatorname{Hom}(\operatorname{Cl}(\mathcal O_{F,S}),\mathbf F_p),
 \qquad
 \operatorname{Sel}_{\phi^\vee}=V_S .                             \tag{5}
$$

The hypotheses apply to the fundamental modular factors and the actual cuspidal subgroup specified in Section 6. Formula (5) shows precisely where the varying ordinary class group enters this descent. An additional restriction on actual Mordell--Weil images is required to remove that term.

## 1. The finite flat constant subgroup at the good-reduction extension

Normalize $v_U$ to have value group $\mathbf Z$. Thus $v_U(p)=p+1$. Let $\mathcal C$ be the finite flat closure of $C$ in the good abelian scheme over $\mathcal O_U$.

The Oort--Tate classification gives a parameter $a$ and an algebra
$$
                   \mathcal O_U[X]/(X^p-aX),
              \qquad 0\le v_U(a)\le p+1.                        \tag{6}
$$
A nonzero point of the constant generic group is defined over $U$. Its coordinate satisfies $X^{p-1}=a$. Consequently $v_U(a)$ is divisible by $p-1$.

If $a$ were a unit, the special fibre of $\mathcal C$ would be étale. Its inclusion in the special fibre of $A[p]$ would contradict the assumed $p$-rank zero. Since $p>3$, the only remaining value in (6) is
$$
                                v_U(a)=p-1.                    \tag{7}
$$

Fix a finite extension $k/\mathbf Q_p$ of absolute ramification index $e_0\le6$. Take $W=kU$, allowing a further unramified extension of degree prime to $p$ when needed to identify the tame extensions. Write
$$
 g=\gcd(e_0,p+1),\qquad h=e_0/g,\qquad t=(p+1)/g .
$$
The tame compositum has
$$
 e(W/\mathbf Q_p)=h(p+1),\qquad e(W/k)=t,\qquad p\nmid[W:k].
                                                               \tag{8}
$$
These identities are unchanged by that unramified extension. Indeed the normal closure of $U$ is obtained by adjoining the $(p+1)$-st roots of unity and has degree dividing $2(p+1)$ over $\mathbf Q_p$.

Base changing $\mathcal C$ gives
$$
                              v_W(a)=h(p-1).                   \tag{9}
$$
At the identity $X=0$, its invariant differentials are $\mathcal O_W/(a)$. The exact conormal sequence for the quotient isogeny therefore gives
$$
                v_W(\det d\phi)=h(p-1).                         \tag{10}
$$
The local isogeny index formula, or Haar measure on sufficiently small formal groups followed by the isogeny of the finite special fibres, gives
$$
       \frac{\#(A'(W)/\phi A(W))}{\#A(W)[\phi]}
                     =|\det d\phi|_W^{-1}
                     =p^{f_W h(p-1)} .
$$
The kernel has order $p$. Thus the local Kummer image in
$H^1(W,\mathbf F_p)$ has dimension
$$
                              1+f_W h(p-1).                    \tag{11}
$$

## 2. The exact conductor bound at p

Every point of $A'(W)$ extends to $\mathcal O_W$, by properness. Pulling back the good isogeny gives a finite flat $\mathcal C$-torsor. Its discriminant ideal equals that of $\mathcal C$, since discriminants commute with flat base change and a torsor becomes its group scheme after a faithfully flat base change.

The discriminant of the polynomial in (6) is
$$
                           \pm(p-1)^{p-1}a^p.
$$
If the corresponding character is ramified, its generic algebra is a cyclic extension of degree $p$. The discriminant of the maximal order divides that of this finite flat order. If its ramification break is $b_W$, the conductor--discriminant formula therefore gives
$$
             (p-1)(b_W+1)\le p\,v_W(a)=ph(p-1).
$$
Every character in the local image has conductor at most $ph$.

The entire space of $\mathbf F_p$-valued characters of $W^\times$ of conductor at most $ph$ has dimension (11). Here is a direct count. The uniformizer contributes one dimension. The residue-field units have order prime to $p$. For principal units the relevant quotient is
$$
                 U_1/(U_{ph}U_1^p).
$$
If $j=v_W(z-1)<h$, the binomial expansion gives
$$
                                v_W(z^p-1)=pj.
$$
Indeed $pj<h(p+1)+j$, and the other binomial terms have still larger valuation. If $j\ge h$, all terms have valuation at least $ph$. Thus the image of the $p$-power map on $U_1/U_{ph}$ has order $p^{f_W(h-1)}$, whereas this unit quotient has order $p^{f_W(ph-1)}$. The quotient by $p$-th powers has dimension $f_W h(p-1)$.

Comparison with (11) proves equality with the whole conductor-bounded character space.

Restriction to a tame extension of ramification index $t$ multiplies a positive upper break by $t$. It preserves the unramified condition. Also
$$
 \operatorname{res}_{W/k}^{-1}
    \bigl(\operatorname{im}\delta_{\phi,W}\bigr)
                          =\operatorname{im}\delta_{\phi,k}.     \tag{12}
$$
For the nontrivial inclusion in (12), corestrict a Kummer class and use the norm on points. The composite of restriction and corestriction multiplies by $[W:k]$, which is invertible modulo $p$.

Since $p+1>e_0+g$, the inequalities for the positive integral break $b_k$ are equivalent,
$$
                         tb_k\le ph-1
                    \quad\Longleftrightarrow\quad
                         b_k\le e_0-1.
$$
Consequently
$$
 \boxed{\operatorname{im}\delta_{\phi,k}
        =\{\chi\in H^1(k,\mathbf F_p)
                         \mid \operatorname{cond}(\chi)\le e_0\}.}       \tag{13}
$$

Local Tate duality identifies the dual isogeny image with the annihilator of (13). Under local reciprocity this is exactly
$$
 \boxed{\operatorname{im}\delta_{\phi^\vee,k}
                   =U_{e_0}k^{\times p}/k^{\times p}.}           \tag{14}
$$
Because $e_0<p-1$, the logarithm is an isomorphism on $U_1$ and
$$
                                  U_1^p=U_{e_0+1}.
$$
Thus (14) is a single residue-field slot,
$$
                U_{e_0}k^{\times p}/k^{\times p}
                       \simeq U_{e_0}/U_{e_0+1}
                       \simeq\kappa_k .                        \tag{15}
$$
In particular (13) is unramified when $e_0=1$. Its local index is
$p^{f_k(e_0-1)}$.

### The same local calculation over arbitrarily ramified fields

The conductor computation also works over an arbitrary finite extension $k/\mathbf Q_p$. Set
$$
 e_0=e(k/\mathbf Q_p),\quad g=\gcd(e_0,p+1),\quad
 h=e_0/g,\quad t=(p+1)/g,\quad
 a(k)=1+\left\lfloor\frac{ph-1}{t}\right\rfloor .
$$
The extension $kU/k$ has degree prime to $p$ and ramification index $t$, even if $k/\mathbf Q_p$ is wild. One can see this by writing $p=\varpi_k^{e_0}u$. After an unramified extension the needed $g$-th root of the unit is present, and the remaining ramification index is forced to be $t$ by the valuation.

Equations (9)--(12) and the binomial count require only $h\ge1$. For a ramified cyclic degree-$p$ extension, the two towers in its tame compositum give
$$
 (p-1)(b_W+1)+p(t-1)
       =(t-1)+t(p-1)(b_k+1),
$$
so $b_W=tb_k$. Therefore
$$
 \operatorname{im}\delta_{\phi,k}
       =\{\chi\mid\operatorname{cond}(\chi)\le a(k)\},
 \qquad
 \operatorname{im}\delta_{\phi^\vee,k}
       =U_{a(k)}k^{\times p}/k^{\times p}.                       \tag{19}
$$
No assumption on $\mu_p(k)$ is made.

Here $a(k)\le e_0$. In the unit quotient $U_1/U_{a(k)}$, the image of the $p$-power map has order
$p^{f_k\lfloor(a(k)-1)/p\rfloor}$. Indeed the terms of depth $j<a(k)/p$ have $p$-th power of depth $pj$, and all deeper terms disappear in that quotient. Thus the dimension of the allowed character space in (19) is
$$
       1+f_k\left(a(k)-1-
                   \left\lfloor\frac{a(k)-1}{p}\right\rfloor\right).
$$
For $e_0\le6$ and $p>13$, this specializes to $a(k)=e_0$ and (13)--(15).

## 3. All other places

At a finite place away from $rp$, good reduction and $p$ invertible identify the constant-kernel Kummer image with the unramified characters. This follows from the étale isogeny of the good models and Lang's theorem on the connected special fibre. Its dual image consists of units modulo $p$-th powers.

First work over $k_0=\mathbf Q_r$. Split toric uniformization gives
$$
                     A(\overline k_0)=T(\overline k_0)/\Lambda,
$$
where $T$ is a split torus and $\Lambda$ is a constant lattice. The lattice is constant because the valuation map is injective on it and Galois fixes the split characters and their valuations. Therefore $H^1(k_0,\Lambda)=0$ and $T(k_0)$ surjects onto $A(k_0)$.

The assumption $p\nmid r-1$ gives $\mu_p(k_0)=1$. Thus $C$ has trivial intersection with $T[p]$. A generator lifts to $t_0\in T(k_0)$ with $t_0^p\in\Lambda$. Adjoining $t_0$ enlarges $\Lambda$ to a constant lattice $\Lambda'$ of index $p$, with the same torus. The descriptions $A=T/\Lambda$ and $A'=T/\Lambda'$ persist after every finite extension $k/k_0$. Since both lattices remain constant, $H^1(k,\Lambda)=H^1(k,\Lambda')=0$. Hence
$$
                             T(k)\twoheadrightarrow A'(k)
$$
for every such $k$, and the induced map $A(k)\to A'(k)$ is surjective. This includes fields $k$ containing $\mu_p$. The local $\phi$ image is zero. Duality makes the local $\phi^\vee$ image all of $k^\times/k^{\times p}$.

At the archimedean places the cohomology in question vanishes because $p$ is odd.

These conditions and class field theory immediately give the first identity in (3), including the quotient by primes in $S$. The dual conditions give the second identity once (2) is defined.

## 4. The global unit map and the exact class group contribution

For $[x]\in V_S$ and $v\mid p$, its local valuation is a multiple of $p$. Divide by the corresponding power of a uniformizer, which is a $p$-th power, and remove the Teichmüller unit. The result is a principal unit.

Changing the uniformizer or the representative of $[x]$ changes this unit by a $p$-th power of a unit. By $U_{1,v}^p=U_{e_v+1,v}$ this does not change its image in $U_{1,v}/U_{e_v,v}$. This proves that $\lambda$ is well defined. Formula (14) now proves the second equality in (3).

Put
$$
 E_S=\mathcal O_{F,S}^{\times},\qquad
 A_S=\operatorname{Cl}(\mathcal O_{F,S}).
$$
Factoring the principal ideal of $x$ away from $S$ gives the exact sequence
$$
       0\longrightarrow E_S/E_S^p
        \longrightarrow V_S\longrightarrow A_S[p]
        \longrightarrow0.                                    \tag{16}
$$
The condition $e_v<p-1$ excludes $\mu_p(F)$. Dirichlet's unit theorem therefore gives
$$
                 \dim E_S/E_S^p=r_1+r_2+|S|-1.
$$
Taking the kernel of $\lambda$ in (16) proves the second formula in (4).

For completeness the first dimension formula follows directly from the ray class sequence. The $p$-primary parts fit into
$$
       0\longrightarrow B
        \longrightarrow \operatorname{Cl}_{\mathfrak m,S}(F)(p)
        \longrightarrow A_S(p)\longrightarrow0,                \tag{17}
$$
where
$$
                         B=\operatorname{coker}
                               (E_S/E_S^p\longrightarrow W_p).
$$
The non-principal residue units have order prime to $p$ and disappear from this sequence. The principal units modulo $\mathfrak m$ have exponent $p$, since each $e_v<p-1$.

The multiplication-by-$p$ sequence for (17) has connecting map
$$
                             A_S[p]\longrightarrow B .
$$
Represent a class by an ideal $I$ prime to $\mathfrak m$ with $I^p=(x)$ away from $S$. Its connecting image is $\lambda(x)$ modulo $\lambda(E_S)$. Thus this map has rank
$$
                   \operatorname{rank}\lambda
                              -\operatorname{rank}(\lambda|_{E_S}).
$$
It follows that
$$
 \dim \operatorname{Cl}_{\mathfrak m,S}(F)/p
                              =c_S+b-\operatorname{rank}\lambda.
$$
This proves (4) without any hypothesis about the finiteness of a Tate--Shafarevich group. Setting every $e_v=1$ gives (5).

## 5. The allowed local representation of actual evaluations

Suppose now that $F/\mathbf Q$ is Galois with group $G$. For a chosen $v\mid p$, let $D_v$ and $I_v$ be its decomposition and inertia groups. In (15), write a unit as $1+pz$ modulo $U_{e_v+1,v}$. The element $p$ is rational, and inertia fixes the reduction of $z$. Thus inertia acts trivially on this slot.

The normal basis theorem for the residue field identifies its additive representation with the regular representation of $D_v/I_v$. Taking all places over $p$ yields
$$
          \bigoplus_{v\mid p}
              \operatorname{im}\delta_{\phi^\vee,F_v}
                      \simeq\operatorname{Ind}_{I_v}^G\mathbf F_p .
                                                               \tag{18}
$$
Consequently, whenever $p\nmid|G|$, every irreducible constituent $V$ of an actual global evaluation with $V^{I_v}=0$ restricts to zero at every place over $p$. The statement concerns the actual Kummer value of the point and can be applied before estimating the full Selmer group.

## 6. Application to the original modular cuspidal class

Let $J_r$ be the Jacobian of the nonsplit-normalizer curve with a cyclic $r$-marking. Let $D$ be its actual rational cuspidal class of order $p$.

At $r=2$, the all-constituent fundamental-type assertion was proved in
[the actual Legendre detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md).
For the preselected larger auxiliary primes, the corresponding statement is in
[the common quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md).
In these settings form the abelian subvariety $A\subset J_r$ that is the sum of the rational simple factors supporting the actual Eisenstein maximal ideal.

The quotient $J_r/A$ has no Tate module at that maximal ideal. As $D$ is killed by the same maximal ideal, its image in this quotient is zero. Hence $D\in A(\mathbf Q)$ and gives the constant subgroup $C$ in (1).

All these factors are $r$-new with $a_r=1$, giving split purely toric reduction at $r$. Their finite inertia characters at $p$ are the Galois conjugates of the primitive fundamental character of order $p+1$. They acquire good reduction over $U$. For a prime $\ell\ne p$, an arithmetic Frobenius lift on each two-dimensional $\ell$-adic constituent interchanges its two inertia eigenlines, since the $p$-power map inverts a character of order $p+1$. Its trace is zero and its determinant is $p$. The good special fibre therefore has characteristic polynomial $(T^2+p)^{\dim A}$ and all Newton slopes equal to $1/2$. In particular its $p$-rank is zero. These arguments are also used in
[the localized class group rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md).

Let $i:A\hookrightarrow J_r$ and identify $J_r$ with its dual by the principal polarization. The dual quotient diagram shows that evaluation against $D$ on a point $P\in J_r(F)$ is the $\phi^\vee$-Kummer value of $i^\vee(P)\in A^\vee(F)$. In particular every modular-unit value from the actual original divisors satisfies all of (3), (14) and (18).

For $r=2$ the hypothesis $p\nmid r-1$ is automatic. It also holds for all the preselected auxiliary primes, which satisfy $r<p$ for sufficiently large $p$. The split toric condition therefore requires no restriction on the residue degrees at $r$ in $F$.

For unramified $p$, the ordinary class group in (5) is the exact constant-kernel Selmer group. Improving that equality to a uniform bound on the original points requires information about their Mordell--Weil images, higher descent, or another global construction. The local conductor calculation itself supplies no such bound.

## References

* J. Tate and F. Oort, *Group schemes of prime order* (1970), Annales scientifiques de l'École Normale Supérieure 3, 1--21, Theorem 2 and Remarks 1, 5 and 6. [Original paper](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf).
* E. F. Schaefer, *Class groups and Selmer groups* (1996), Journal of Number Theory 56, 79--114, Lemma 3.8 for the local isogeny index. [Author's corrected version](https://arxiv.org/pdf/1507.08324).
* J. S. Milne, *Arithmetic Duality Theorems*, second edition (2006), Chapter I for local Tate duality and Chapter III for finite flat duality. [Author's text](https://www.jmilne.org/math/Books/ADTnot.pdf).
