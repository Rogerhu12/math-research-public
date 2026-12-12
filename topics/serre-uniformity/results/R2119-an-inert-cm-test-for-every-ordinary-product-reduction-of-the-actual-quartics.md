# An inert CM test for every ordinary product reduction of the actual quartics

**Theorem (proved).** Use the [actual polarized threefolds](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) of $E/\mathbf Q$ at $p>37$ with Cartan sign field $K$. Let $M$ be the binary matrix reduced to diagonal entries $r,t$ and off-diagonal entry $b$, with $|2b|\le r\le t$. Assume $r\ge5$ and write $n=2p$. Let $q\nmid 2p$ be a prime of good ordinary reduction of $E$. Identify prime-to-$q$ torsion by specialization. Write $\mathcal O=\operatorname{End}_{\overline{\mathbf F}_q}(\widetilde E)$ and $\Delta=\operatorname{disc}(\mathcal O)$.

If the principal polarization of the threefold becomes geometrically decomposable at $q$, then

* the subalgebra $\mathcal O/p\mathcal O$ of $\operatorname{End}(\widetilde E[p])$ is exactly the **original marked** nonsplit Cartan algebra,
* $p$ is inert in the CM field and prime to the order conductor, and $q$ splits in $K$,
* either $|\Delta|\le32p/3$, or for an integer $L$ represented by $M$ and positive integers $d,k$ one has
$$
                L\ge r,\quad dL<2p,\qquad
                 |\Delta| k^2=4d(2p-dL)\le 4p^2/r .               \tag{1}
$$

In particular at every ordinary $q$ as above inert in $K$ the corresponding curve has smooth geometric stable fibre, with no splitting of the Jacobian polarization. No size restriction on $q$ is needed.

## 1. An elliptic projection at the reduction

The Cartan sign is unramified here as the $p$-torsion of $E$ is unramified. The quotient and polarized graph construction extend over good reduction, since $q\nmid n$. We work geometrically over the residue field, identifying the twist factor with $\widetilde E$. After the binary integral basis change the map
$$
                \pi:\widetilde E^3\longrightarrow\widetilde A
$$
pulls back the polarization to $G=\operatorname{diag}(M,n)$. Its kernel is
$$
              (k_1 v,k_2 v,Uv),\qquad v\in\widetilde E[n],
$$
where the binary column $\mathbf k$ generates the kernel of $M$ on the multiplicity module modulo $n$, $U_p=u$ is the actual nonscalar trace-zero Cartan element with no eigenline, and $U_2$ is the identity. In particular the kernel of $M$ as an elliptic-square endomorphism is exactly $\mathbf k\widetilde E[n]$, by containment and order $n^2$.

Choose a polarized elliptic projection of the geometric product to an elliptic curve $D$ and let $f=(f_1,f_2,f_3)$ be its composite with $\pi$. For homomorphisms of elliptic curves use the degree pairing
$$
             (g,h)=\tfrac12(\deg(g+h)-\deg g-\deg h)
$$
and write a star for the elliptic adjoint. Put $S=((f_i,f_j))_{1\le i,j\le2}$ and $m=\deg f_3$, with degree zero for a zero map. The projection times its adjoint is the identity, so
$$
               1=\operatorname{tr}(M^{-1}S)+m/n .                 \tag{2}
$$
Indeed the adjoint pulls back through $\pi$ in rational Hom spaces as $G^{-1} f^*$, and symmetric terms use $g h^*+h g^*=[2(g,h)]$. Also
$$
                   \deg f_1\le r,\qquad \deg f_2\le t,\qquad m\le n,
$$
by restricting the two summands of the product polarization to each source coordinate.

In fact $0<m<n$. If $m=0$, the binary row kills the whole kernel of $M$ and factors as $(g_1,g_2)M$ with integral homomorphisms $g_i$. Then (2) equals
$$
                 r\deg g_1+2b(g_1,g_2)+t\deg g_2
                \ \ge\ (r\deg g_1+t\deg g_2)/2>1
$$
since at least one map is nonzero. If $m=n$, (2) and positivity give a zero binary row, so $f_3$ kills $\widetilde E[n]$ and has degree at least $n^2$. This proves both strict inequalities.

## 2. Recovering the whole Cartan, including the singular-matrix case

Let $R=\mathcal O/p\mathcal O$ acting on $\widetilde E[p]$. The action is injective by factoring any endomorphism killing the full torsion through $[p]$. The algebra $R$ has dimension two by ordinarity. For $i=1,2$, put $A_i=f_i^* f_3\in\mathcal O$. Applying $f_i^*$ to the graph identity shows
$$
                  \overline{A_i}\,u
                       =-\sum_{j=1}^2 k_j\overline{f_i^* f_j}\in R.       \tag{3}
$$
For a nonzero $f_i$ the reduction $\overline{A_i}$ is nonzero. Indeed
$$
     0<\deg A_i\le nt,\qquad
     t\le n/r+r/4\le n/5+5/4,\qquad nt<p^2
$$
for $p>37$, so $A_i$ cannot be divisible by $p$. The monotonicity in the middle bound uses $r\le\sqrt{4n/3}$. Such an $i$ exists by (2).

If this nonzero matrix had rank one, it and its product on the right by $u$ would be linearly independent: a dependence would give a rational left eigenvector of $u$. But both images are contained in the same line, so their span cannot contain the identity. This contradicts (3) and $\dim R=2$. Thus the matrix is invertible and its inverse belongs to $R$ by Cayley–Hamilton. This also proves $p\nmid m$. Consequently $u\in R$ and $R=\mathbf F_p[u]$ is the required quadratic field. This forces the inert and conductor assertions. Frobenius on $\widetilde E$ lies in the commutative ring $\mathcal O$ and commutes with $u$ modulo $p$, giving the positive Cartan sign at $q$.

## 3. The two possible types of the binary row

If $f_1,f_2$ are independent over $\mathbf Q$, then $\alpha=f_1^* f_2$ is nonscalar, since $f_1^*$ is an isogeny. Hence
$$
           |\Delta|\le |\operatorname{disc}\mathbf Z[\alpha]|
                   \le 4\deg\alpha\le 4rt\le 16n/3=32p/3 .
$$
Here $rt=n+b^2$ and $b^2\le r^2/4\le n/3$.

Otherwise the row equals $(w_1 g,w_2 g)$ for a primitive integer vector $w$ and a nonzero homomorphism $g$ (use Bézout on the two integer coefficients). Set $d=\deg g$, $L=w^t\operatorname{adj}(M)w$. The adjugate is equivalent to $M$ by a signed interchange, so $L\ge r$. By (2) we have $dL+m=n$. Put $\beta=g^* f_3$. The graph relation gives
$$
                 \bar\beta\,u=-d(w^t\mathbf k)I\bmod p.
$$
Since $m,d$ are prime to $p$ (use $d<n/r$ and §2), $\bar\beta$ is a nonzero scalar multiple of $u^{-1}$. Its trace is zero modulo $p$. On the other hand
$$
             |\operatorname{Tr}\beta|\le2\sqrt{dm}
                =2\sqrt{d(n-dL)}\le n/\sqrt L<p
$$
since $r\ge5$. Thus its integral trace is zero. Taking the index $k=[\mathcal O:\mathbf Z[\beta]]$ proves (1) by the discriminant formula.

Finally the Jacobian is a quadratic twist of the polarized threefold. After stable reduction and trivializing the twist it has good reduction, so the special curve is of compact type. If singular, a stable unmarked compact-type curve would have at least two positive-genus components (each leaf has positive genus) and a product polarization. The contrapositive proves the stated smoothness at inert ordinary primes. Smooth special fibres can still be hyperelliptic, and the proof uses the two-dimensional endomorphism algebra at ordinary reduction.
