# A simultaneous rank-72 ordinary quotient through every original division layer and all fixed-target depths

Let $E/\mathbf Q$ be non-CM with a sufficiently large actual exceptional prime $p$. Write $J=j(E)$. Use **both** fixed non-CM elliptic curves $A_r=X_0(r)$ at $r=17,19$, with the original projective fields $L_r$ and centered points $B_{r,i}$ of [the fixed division result](R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves.md). Write
$$
 \Gamma_r=\mathbf Z_p[\mathbf P(E[r])]/\mathbf Z_p\mathbf 1,\qquad
 t_r=\max\{t\ge0:B_{r,i}\in p^t A_r(L_r)\}.
$$
The exponent is finite and label independent by nontorsion and transitivity. Write $D_{r,i}=B_{r,i}/p^{t_r}$ in $A_r(L_r)$. These primitive points are unique since $p$ is large and torsion in bounded degree on each target is bounded. Hence they have the same permutation law and sum zero.

Combine the two solvable Galois fields and the two finite Galois-stable sets of auxiliary points of [the local preselection](R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md), denoting them by $F_0$ and $\mathcal P_r$. They depend only on $p$ and the two fixed targets. In particular each set is selected **once** over a field of absolutely bounded degree for the entire tower. Put
$$
       F=F_0 L_{17}L_{19},
  \qquad W_{n,a}=
    F\big(E[a],\, A_r[p^n],\,p^{-n}\mathcal P_r:\ r=17,19\big)
                 \qquad(n\ge1,\ a\ge1).
$$
All division points of each selected set are included. For $k=0$ interpret $A_r[p^k]$ as zero.

**Theorem.** For all $n,a$ simultaneously there are equivariant surjections
$$
\begin{split}
 \mathrm{Cl}(W_{n,a})/
       \langle[\mathfrak p]:\mathfrak p\mid p\rangle
       &\twoheadrightarrow
        \bigoplus_{r=17,19} A_r[p^n]\otimes_{\mathbf Z_p}\Gamma_r^\vee,
                                                                    \tag{1}\\
 \mathrm{Cl}(W_{n,a})/
       \langle[\mathfrak q]:\mathfrak q\mid p\operatorname{den}J\rangle
       &\twoheadrightarrow
        \bigoplus_{r=17,19}
                 A_r[p^{(n-t_r)^+}]\otimes_{\mathbf Z_p}\Gamma_r^\vee .
                                                                    \tag{2}
\end{split}
$$
In (1) the image in the $r$-summand of every prime above a true pole is killed by $p^{t_r}$. The maps are compatible with norm on the left and natural reduction on the right. In particular, along any divisibility chain $a_n\mid a_{n+1}$, including one exhausting all original division fields, the inverse limit by norm of the $p$-primary groups on the left of (2) has a quotient
$$
                         \bigoplus_{r=17,19} T_p A_r\otimes\Gamma_r^\vee
                                  \simeq\mathbf Z_p^{72}             \tag{3}
$$
as $\mathbf Z_p$-modules with the indicated Galois action. No hypothesis of nondivisibility at the initial stage is needed. At depth $n+\max(t_{17},t_{19})$, (2) retains at least the full rank-$72$ quotient modulo $p^n$. The fields contain the two moving original line fields; the auxiliary local basis and its division tower do not require those fields as input.

## 1. The two special linear groups and the whole original torsion field

Let
$$
       K=F(A_{17}[p^\infty],A_{19}[p^\infty]),\qquad
       T=F(E_{\rm tors}).
$$
We first prove
$$
      \mathrm{SL}_2(\mathbf Z_p)^2
         \ \subset\ \operatorname{Gal}(K/F)
          \ \subset\ \mathrm{GL}_2(\mathbf Z_p)^2,\qquad
                       K\cap T=F(\mu_{p^\infty}).                   \tag{4}
$$
Each individual projection over $\mathbf Q$ is full for sufficiently large $p$ by Serre's open image theorem for the two fixed non-CM curves. At the prime $17$ the first target has multiplicative reduction and the second good reduction. Tate uniformization gives all upper unitriangular matrices on the first target in a suitable basis, with identity on the other. Indeed the Tate valuation is a fixed positive integer prime to large $p$, the unramified splitting twist is harmless on inertia and the tame $p$-adic character is onto. Restricting to $F$ preserves this full unipotent group since $[F:\mathbf Q]$ is absolutely bounded and prime to $p$. Conjugating by the full projection over $\mathbf Q$ is allowed because $F$ is Galois. This yields the entire first $\mathrm{SL}_2(\mathbf Z_p)$ alone, since elementary unipotents generate it. Interchanging $17$ and $19$ supplies the other one.

No finite Galois quotient of $\operatorname{Gal}(T/F)$ has a composition factor $\mathrm{PSL}_2(\mathbf F_p)$. To see this, it suffices to consider subgroups of finite products of the original prime-power images. For the original $p$-part the residual image is in a nonsplit Cartan normalizer and the higher kernel is a $p$-group, hence all subgroups are solvable. At $\ell\ne p$, the higher kernel is an $\ell$-group. Dickson's classification over the prime field gives only $A_5$ and $\mathrm{PSL}_2(\mathbf F_\ell)$ as possible nonabelian simple factors of any subgroup at that residual prime. None is $\mathrm{PSL}_2(\mathbf F_p)$ for large $p$. Filtering a subgroup of the product by successive projection kernels reduces its composition factors to those of such subgroups. This also applies after adjoining $F$, by restriction.

Every nontrivial finite quotient of $\mathrm{SL}_2(\mathbf Z_p)$ has a composition factor $\mathrm{PSL}_2(\mathbf F_p)$: the group is perfect for $p>3$ by elementary unipotent commutators and the first congruence kernel is pro-$p$. Thus the two special linear groups act trivially on $K\cap T$. Their fixed field in $K$ is $F(\mu_{p^\infty})$, since the two determinants are the same cyclotomic character. This field lies in $T$ by the Weil pairing, proving (4).

## 2. The primitive Kummer groups

First fix $r$, and put $V_r=A_r[p]$. The classes of the $D_{r,i}$ give a copy of $\Gamma_r/p$ in $A_r(F)/pA_r(F)$. Indeed they are nonzero by primitivity and trace since $[F:L_r]$ is prime to $p$. The label group over $F_0$ projects onto a group containing $\mathrm{PSL}_2(\mathbf F_r)$ by solvability of $F_0$ and fullness of the original projective group. This subgroup is doubly transitive. Thus $\Gamma_r/p$ is absolutely irreducible and nontrivial by semisimplicity and the two orbits on ordered pairs. It has zero intersection with the span of the selected auxiliary points, which are fixed over $F_0$.

In the $p$-adic completion of $A_r(F)$, take the **saturation** $S_r$ of the $\mathbf Z_p$-span of $\mathcal P_r$. The completion is a finite free $\mathbf Z_p$-module for sufficiently large $p$ by Mordell–Weil and bounded-degree torsion. The saturation is fixed by $\operatorname{Gal}(F/F_0)$ since the ambient module is torsion free. Its reduction modulo $p$ embeds in $A_r(F)/pA_r(F)$ and still has zero intersection with $\Gamma_r/p$. Consequently $S_r$ together with any $r$ of the $r+1$ primitive points is a direct summand of the completed module, by independence modulo $p$. Saturation here is important because higher division levels of the chosen local generators may expose classes invisible in their first reductions.

Use Kummer translation over $K$ on bases of these summands. For a completed point the translation is defined by its classes modulo $p^n$ for every $n$, using the usual finite Kummer maps restricted to $G_K$. These classes are compatible and identify with a continuous homomorphism to $T_p A_r$. Over $K$ the corresponding mod-$p$ map on $A_r(F)/pA_r(F)$ is injective. Indeed $H^1(\operatorname{Gal}(K/F),V_r)=0$ by the central element acting as $-I$ on the $r$-factor and identity on the other in (4). Inflation-restriction and Kummer give the injection.

For each $r$, the image of the combined mod-$p$ translations on its chosen basis is the full direct sum of copies of $V_r$. The group algebra of $\mathrm{SL}_2(\mathbf F_p)$ spans the full two by two matrix algebra by elementary unipotents; any proper stable subspace would therefore give a nonzero linear combination of the basis mapping to zero. Across the two targets these images are a direct product, since the two separate central signs of (4) split any stable subspace into its two projections for odd $p$. The full translation image over $K$ is a closed $\mathbf Z_p$-submodule of the corresponding sum of Tate modules. Its reduction is the image just computed. Nakayama gives the full product over $\mathbf Z_p$.

Let $\mathcal U/K$ be the extension cut out by this full translation group. The completed-point construction defines a normal extension over $F$: the points are in the completion over $F$, and conjugation acts on their homomorphisms by the target Tate-module action. Every division point of every original auxiliary generator lies in $\mathcal U$, since its translations are integral linear combinations of the auxiliary basis translations. The entire primitive summand can be varied independently while fixing every one of those auxiliary division points at every depth.

## 3. Independence after adjoining the original tower

In fact
$$
                             \mathcal U\cap KT=K.                  \tag{5}
$$
The group $\operatorname{Gal}(KT/T)$ contains, by (4), each of the two separate central signs on $K$. It acts by trivial conjugation on $\operatorname{Gal}(KT/K)$: these two subgroups commute since each is normal and their intersection is trivial. Thus on the Galois group of the intersection in (5) over $K$ both signs act trivially. On the other hand this group is a quotient of the translations for $\mathcal U/K$, and conjugation by the sign on target $r$ negates that entire summand. Since two is a unit, the quotient must kill each summand. This proves (5).

It follows that over $W_{n,a}$ the extension obtained by adjoining all $p^n$-division points of the primitive $D_{r,i}$ has Galois group exactly
$$
                        \bigoplus_{r=17,19}
                              A_r[p^n]\otimes\Gamma_r^\vee .        \tag{6}
$$
For the lower bound use the full primitive translations after passing even to $KT$ and all auxiliary divisions, which is allowed by (5). For the upper bound each target's translations respect the sum-zero relation and its torsion is already in the base. The action over $\mathbf Q$ is the one in (6) by naturality, since the primitive points really are permuted.

## 4. Local conditions and the inverse limit

At $p$ the fixed local generators used in the preselection span modulo $p^n$ on the same completion for every $n$. Indeed if they span $A_r(K_v)/p$ at the selected local field $K_v$, writing the remainder as $p$ times another point and repeating $n$ times gives generation modulo $p^n$. The original completions of $L_r$ embed in this field at the selected place, and conjugation gives the required generation of their images at every place. In particular each $D_{r,i}$ is divisible by $p^n$ in the completion of $W_{n,a}$, since this contains the $p^n$-divisions of the auxiliary generators. Thus all primes above $p$ split in (6).

At every other prime, division of $D_{r,i}$ is unramified at every depth over $L_r$ by the same good-reduction or prime-to-$p$ component-group argument as in the preselection proof. At a true pole $B_{r,i}$ is locally divisible by every $p$-power over $L_r$ because its reduction is fixed prime-to-$p$ cuspidal torsion. Therefore the local translation on the primitive point is killed by $p^{t_r}$ in (6), using $p^{t_r}D_{r,i}=B_{r,i}$. Reducing the $r$-summand to level $(n-t_r)^+$ kills this image. All arguments persist under further base change. Odd degree leaves no infinite-place ramification. Ordinary reciprocity gives (1) and then (2).

Finally choose compatible division points in the two primitive towers. Kummer translation reduces by multiplication by $p$ from one depth to the next, independently of any simultaneous increase of $a$ by divisibility. Reciprocity intertwines restriction with the ideal norm. Thus the displayed quotients are compatible, including after the two fixed depth shifts in (2). Surjectivity on inverse limits follows by compactness: every finite list of compatible targets can be lifted from its highest level and then normed down. This proves (3). The assertion is about a quotient of the norm limit and does not require the norm maps on the full class groups to be surjective.
