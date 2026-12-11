# A single invariant row saves two powers per depth and is optimal among mixed intermediate fields

Use $A=X_0(r)$, $r=17,19$, $p$ sufficiently large, $a_p(A)\ne\pm1$, and the fields $S_n$ of [the local-degree preselection](R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained.md). Thus $[S_n:\mathbf Q]=N_n$ with $N_1=p^2$. Choose any primitive continuous row $\lambda:T_p A\twoheadrightarrow\mathbf Z_p$, write $\lambda_n$ for its reduction on $A[p^n]$, and put
$$
          R_n=\mathbf Q(A[p^n])^{\operatorname{Stab}(\lambda_n)},
       \qquad c_n=(p^2-1)p^{2n-2}.
$$
Use the same primitive row for every depth. The fields $R_n$ are nested with $[R_n:\mathbf Q]=c_n$.

**Theorem.** Over $B=S_nR_n L_u(E[a])$ for all $u,n,a\ge1$ one has norm-compatible quotients
$$
 \mathrm{Cl}(B)/\langle[\mathfrak q]:\mathfrak q\mid
                          p\operatorname{den}j(E)\rangle
     \twoheadrightarrow \bigoplus_{j=1}^u
                \Gamma_j^\vee/p^{(n-t_j)^+}\Gamma_j^\vee .          \tag{1}
$$
At $a=1$ the degree is exactly $N_n c_n D_u$ with $D_u=r^{3(u-1)}r(r^2-1)$. In particular a single preselection of degree $p^2(p^2-1)$ over $\mathbf Q$ before adjoining any $L_u$ suffices at $n=1$ for every local type. All high layers contribute their full label ranks at this degree.

There is a converse for descent of this particular source of classes. Put $W=S_n L_u(A[p^n])$, and take **any** intermediate field $S_n\subseteq B'\subseteq W$. Suppose $k\ge1$ characters on the indicated class quotient of $B'$ with values in $\mathbf Z/p^n$ remain jointly surjective on pullback by the ideal norm from $W$, and their pullbacks factor through the full marking quotient (2) of the local-degree preselection over $W$. Then
$$
          [B':S_n]\ge c_n,\qquad
          k\ll_r\left(\frac{[B':S_n]}{c_n}\right)^{1/3}.           \tag{2}
$$
In particular this allows arbitrary coupling of the torsion action with the original labels. The order of the second bound, including its $p,n$ dependence, is attained by (1) at $a=1$ for all sufficiently high $u$. There is no claim here on class characters that disappear on pullback or come from another source.

## 1. Degrees and the row characters

The target image is $G=\mathrm{GL}_2(\mathbf Z/p^n)$ by Serre for this fixed curve at large $p$. Primitive rows form a single orbit of size $c_n$. The intersection of $\mathbf Q(A[p^n])$ with $L_u$ is trivial. Indeed the common Galois quotient has order prime to $p$ and therefore kills the special linear group by elementary unipotents, so factors through the determinant. On the original side the only nontrivial abelian quotient is the determinant modulo squares by [the infinite auxiliary tower, §1](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md). The corresponding quadratic field of conductor $r$ cannot lie in $\mathbf Q(\mu_{p^n})$. By the disjointness of $S_n$,
$$
            \operatorname{Gal}(W/S_n)=G\times G_u,\qquad
            G_u=\mathrm{PGL}_2(\mathbf Z/r^u).
$$
This proves the degree assertions.

For a marked $B_H$ take a division $[p^n]Q_H=B_H$. Over $B$ the function
$$
           \sigma\longmapsto\lambda_n(\sigma Q_H-Q_H)
$$
is a homomorphism since $\lambda_n$ is invariant. It is independent of the chosen division because invariant rows kill all coboundaries. Using $B_H=p^{t_j}D_H$ with $D_H$ rational over $L_j$ shows that its values lie in $p^{t_j}(\mathbf Z/p^n)$. Identify this ideal with $\mathbf Z/p^{(n-t_j)^+}$ by division by $p^{t_j}$ when nonzero. The sibling sums vanish. The global image is full subject to these relations, since even after adjoining the full target torsion at depth $n$ the translation calculation gives the whole product before application of the primitive row. This argument uses the full-field result to prove surjectivity and defines the homomorphism directly over the smaller field.

At every place over $p$, §1 of the local-degree preselection supplies a division in the completion of $S_n L_u$, for **every** local embedding. Thus the row character is trivial there even though the conjugate row at a place may vary. At true poles there is a local division already over the corresponding original line completion. At other finite primes away from $p$ a division can be chosen over the maximal unramified extension of the original line completion, by the good reduction or prime-to-$p$ component argument of §4 of the infinite auxiliary tower. These choices imply the required splitting and unramifiedness by independence of the division. Ordinary reciprocity proves (1). Compatibility follows by using the reductions of $\lambda$ and the usual restriction of the Kummer characters, identifying the ideals by the same depth shifts throughout.

## 2. Lower bound even for coupled subgroups

Let $H=\operatorname{Gal}(W/B')$, $K=H\cap G$ and $J=\operatorname{pr}_{G_u}H$. One has
$$
                    [B':S_n]=[G:K]\,[G_u:J].                        \tag{3}
$$
The full marking quotient over $W$ is equivariant under $G\times G_u$, since Galois permutes the labels and acts on the target torsion in the usual way. The norm pullbacks are $H$-invariant. As the full marking quotient map is surjective, the resulting homomorphisms on its target are themselves $H$-invariant.

After reduction of the values modulo $p$, the $k$ rows remain independent by joint surjectivity. All strictly shorter summands contribute zero, as their values before reduction are divisible by $p$. Thus a summand of exact depth $n$ has an evaluation giving a primitive row on $A[p^n]$, obtained by holding an element of $\Gamma_j^\vee$ fixed. Every such evaluation is fixed by $K$, whence $[G:K]\ge c_n$.

On reduction the independent functionals belong to the $H$-invariants of
$$
     A[p]^*\otimes_{\mathbf F_p}
          \bigoplus_{j\le u,\ t_j=0}\Gamma_j/p
        \ \subseteq\
                  A[p]^*\otimes_{\mathbf F_p}\mathbf F_p[\mathcal H_u].
$$
The inclusion is equivariant by the split parent projections. An invariant vector in the larger space is a row-valued function on labels determined by one value on each $J$-orbit. Consequently $k\le 2\#(J\backslash\mathcal H_u)$. By [the sharp orbit estimate](R2119-all-intermediate-fields-and-the-sharp-cube-root-exponent-for-the-fixed-target-sibling-quotient.md) this is $O_r([G_u:J]^{1/3})$. Formula (3) proves (2).

For $B'=S_nR_nL_u$ the characters of (1) retain their joint image upon pullback by the same full translation computation. As soon as the top layer is high, that layer alone contributes $(r^2-1)r^{u-2}\gg_r D_u^{1/3}$ independent factors of depth $n$. This proves the claimed sharpness.
