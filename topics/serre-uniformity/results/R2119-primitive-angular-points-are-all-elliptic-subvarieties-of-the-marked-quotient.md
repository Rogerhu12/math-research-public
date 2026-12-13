# Primitive angular counts by complementary elliptic curves, without exceptions

Keep the notation of [the primitive spheres](R2119-primitive-five-variable-spheres-retain-the-entire-graph.md) and [the line of principal polarizations](R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations.md). Write $A=E\times F$ and $Q_l=\pi_l\pi:A\to A_l$ for $l\ne l_0$. Write $\xi_l$ for the graph map in $\ker Q_l$. The degree of an elliptic subvariety of a principally polarized surface means the degree of the polarizing **line bundle** on it. The orthogonal complement of an elliptic subvariety $C$ is denoted $C^\perp$.

**Theorem (proved).** The primitive points in $\mathcal R_g^*$ with $\xi(a,\gamma)=\xi_l$ are in bijection with the elliptic subvarieties $C\subset A_l$ of degree $g$. The differential condition in the line formula is automatic. Every unordered complementary pair of degree $g$ contributes exactly two points, with equal weights $a^{-2}$, related by $(a,\gamma)\mapsto(pg-a,-\gamma)$. For $g=1$ this detects precisely the decomposable members among the $p^2$ nondistinguished marked members of the line.

**Proof.** First associate to a sphere point the symmetric endomorphism
$$
      T=\begin{pmatrix}a&\gamma^\dagger\\ \gamma&pg-a\end{pmatrix}
                        \quad\text{of }A,\qquad T^2=pg\,T .
$$
Its image is elliptic, since on the rational Tate module at a prime different from $p$ the trace is $2pg$ and the minimal polynomial divides $X(X-pg)$. Write $i:B\hookrightarrow A$ for this image. Then $T=i s$ with $s:A\to B$. With the canonical principal polarization on $B$ we have $i^\dagger i=[b]$ where $b$ is its degree.

The symmetric projector onto $B$ is $ii^\dagger/b$, so $T=(pg/b)ii^\dagger$. Indeed $T$ acts by $pg$ on $B$, hence $i^\dagger T=pg\,i^\dagger$ by symmetry and $i^\dagger T=bs$. The endomorphism $ii^\dagger$ is indivisible by any prime $r$. The dual of the inclusion gives a smooth quotient with connected elliptic kernel, surjective from $A[r]$ onto $B[r]$ as flat sheaves, so $ii^\dagger$ cannot kill $A[r]$. Thus $pg/b$ is an integer, the content of $T$. This content is prime to $p$ since $p\nmid a$, so primitivity as defined for $\mathcal R_g^*$ is exactly $b=pg$.

Consequently a primitive point gives $f=i^\dagger:A\to B$, unique up to target isomorphism, with $ff^\dagger=[pg]$, $f^\dagger f=T$ and connected smooth kernel. Its first component has degree $a$ and the second degree $pg-a$. It factors as $f=hQ_l$ by the graph formula, with $hh^\dagger=[g]$. The map $h^\dagger$ is an inclusion since $Q_l^\dagger h^\dagger=i$ is. Take $C=\operatorname{im} h^\dagger$, of degree $g$.

Conversely take the inclusion $j:C\to A_l$ of any elliptic subvariety of degree $g$. Its orthogonal complement $C'$ is the smooth connected kernel of $j^\dagger$, using duality for the quotient by $C$. For its inclusion $j'$ one has
$$
       jj^\dagger+j'j'^\dagger=[g],\qquad j'^\dagger j'=[g].
$$
Indeed $C\cap C'=j(C[g])$ scheme-theoretically, while $(C')^\perp=C$ by orthogonality and dimension. Thus the degree on $C'$ is also $g$, and checking on $C,C'$ proves the sum formula. Their tangents span because $g<p$.

Set $f=j^\dagger Q_l$, $f'=j'^\dagger Q_l$. The differential of $Q_l$ has rank one by the graph description of its kernel. In particular $df,df'$ cannot both vanish, by the preceding tangent decomposition. Write $a,a'$ for the degrees of their first components (zero for zero maps). The sum formula gives
$$
      f^\dagger f+f'^\dagger f'=[pg],\qquad a+a'=pg.
$$
If $df\ne0$, its restriction to the first factor is nonzero since the tangent graph projects isomorphically to the second. Hence $p\nmid a$ by supersingularity, so $p\nmid a'$ and $df'\ne0$ as well. Interchanging the roles proves this for both maps in all cases. Their second components likewise have nonzero differential.

Now $f^\dagger=Q_l^\dagger j$ is an inclusion: its kernel is killed by $p$ since $Q_l Q_l^\dagger=[p]$, and also killed by $a$ by the projection to $E$ and duality. Thus $f^\dagger f$ yields a primitive point as above, with the prescribed graph since $f$ kills it and the second component induces an isomorphism on $p$-torsion. The constructions are inverse since an inclusion is determined by its image up to source isomorphism and factorization through $Q_l$ is unique. The sum formula now gives the stated involution and equal weights. Degree one gives a product decomposition by the trivial intersection, and every product supplies such elliptic factors. $\square$
