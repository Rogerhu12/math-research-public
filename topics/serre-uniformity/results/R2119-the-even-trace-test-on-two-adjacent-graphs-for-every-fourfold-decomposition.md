# The even-trace test on two adjacent graphs for every fourfold decomposition

**Proved.** Use the notation of [the paired decomposition theorem](R2119-absolute-exclusion-of-smooth-jacobians-and-the-precise-binary-lift-for-a-paired-decomposition.md). Work over an algebraically closed field of characteristic different from $2,p$ with the indicated markings. In particular these tests apply in any such good reduction, including supersingular reduction. Put
$$
 X=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\quad a^2+b^2=d^{-1},
 \qquad \alpha=\frac{a-\eta^{-1}}{b},\qquad
 \beta=\frac{\alpha-1}{\alpha+1}=\frac{-b-\eta^{-1}}a.
$$
Both slopes have norm $-1$. Write $\operatorname{Tr}$ and $\deg$ for the elliptic trace and degree, and $\operatorname{tr}$ for the trace in the finite Cartan algebra.

The polarized fourfold $D_X$ is geometrically decomposable if and only if for at least one $\gamma\in\{\alpha,\beta\}$ there exist $1\le k<p$ and $F\in\operatorname{End}(E)$ with
$$
          \deg F=k(p-k),\qquad F|_{E[p]}=k\gamma,\qquad
                             \operatorname{Tr}F\equiv0\bmod2.      \tag{1}
$$
The parity is part of the criterion. Equivalently, for each of these $2(p-1)$ possible pairs $(\gamma,k)$ form the unique balanced integer
$$
 z\equiv k\operatorname{tr}(\gamma)/2\bmod p,\quad |z|<p/2,\quad
 N=k(p-k)-z^2 .
$$
Discard $N\le0$. The test is the existence, for one remaining pair, of an endomorphism $h$ with
$$
            \operatorname{Tr}h=0,\qquad h^2=-N,\qquad
            h|_{E[p]}=k(\gamma-\operatorname{tr}(\gamma)/2).       \tag{2}
$$
Thus the required imaginary quadratic field belongs to an explicit list of at most $2(p-1)$ fields, without an enumeration of possible reduction primes. Moreover $p$ is inert in that field and $N\le (p^2-1)/4$. An embedding of the field alone does not suffice: the prescribed action in (2) is required.

## 1. Two presentations and the same binary test

For the surface $B_\gamma=E^2/\Gamma_\gamma$ take the binary identification from its odd quotient. Write $\varphi$ for exchange of its two binary coordinates, and $L_\gamma=\ker(1+\varphi)$ for their diagonal. The transformation
$$
                    M=\begin{pmatrix}1&1\\-1&1\end{pmatrix}
$$
takes $\Gamma_\alpha$ to $\Gamma_\beta$ and $M^t M=2I$. Thus it induces a polarized isogeny $m:B_\alpha\to B_\beta$ of multiplier two. Its kernel is $L_\alpha$, and the kernel of its polarized dual is $L_\beta$, by reducing $M$ and $M^t$ on binary torsion. Also replacing $(a,b)$ by $(-b,a)$ multiplies $X$ on the left by the integral quarter turn, so presents the **same** polarized fourfold. The paired decomposition theorem therefore applies with either surface.

In any polarized elliptic product $B=C_1\times C_2$ with this marking, $\varphi$ interchanges the two binary factors exactly when $L=\ker(1+\varphi)$ is a graph between them. Indeed if it interchanges the factors the fixed space is such a graph. Conversely a maximal isotropic graph gives a symplectic identification between the two binary planes. The involution exchanging them via that identification has this fixed plane and has $e_2(x,\varphi x)=1$ everywhere. It is unique with those properties: writing the pairing additively, $(x,y)\mapsto\langle x,(1+\varphi)y\rangle$ induces a nonsingular alternating form on the two-dimensional quotient by $L$. There is only one such form over $\mathbf F_2$, and the original pairing is perfect. This proves the assertion.

We claim $D_X$ decomposes if and only if **one of these two surfaces is an elliptic product with the two binary factors exchanged**. Sufficiency is immediate from the paired decomposition theorem. For necessity apply that theorem to $B_\alpha$. If the two exchanged nonzero summands occur, they are the desired elliptic factors. Otherwise there is a polarized involution $v$ of $B_\alpha$ lifting $\varphi$. This includes a possible product $B_\alpha$. Since $\varphi\ne1$, $v\ne\pm1$. Its two elliptic eigensubvarieties are $C_\pm=(1\pm v)B_\alpha$. The addition map $j:C_+\times C_-\to B_\alpha$ has kernel from their intersection $H$, contained in the binary torsion of both. The restrictions of the principal polarization have the same degree $r$ as line bundles: the eigensubvarieties are orthogonal, and the kernel of addition projects injectively into the kernels of both restrictions. More explicitly, for degrees $r_+,r_-$ the order of the addition kernel is $r_+r_-$ by pullback and at most $\min(r_+^2,r_-^2)$ by those injections. Thus $r_+=r_-=r$ and $r\le2$. If $r=1$, $v$ acts by signs on a product, contrary to its binary action. Hence $r=2$, and $j$ has kernel a graph on the full binary planes.

The dual $j^\dagger:B_\alpha\to C_+\times C_-$ has the maps $1+v,1-v$ as components viewed in $B_\alpha$: this follows by precomposing with the surjective $j$ since $j^\dagger j=2I$. Its kernel is $L_\alpha$ (that subgroup is killed and has order four). Uniqueness of polarized descent identifies this quotient with $B_\beta$. The dual kernel is $L_\beta$ and is the graph just found. This proves the claim also in the case of two decomposable surfaces.

## 2. Detecting exchange by the trace

Use the prime-degree graph calculation of [R1846](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md), keeping track of the factor projector. Write $q:E^2\to B_\gamma$. If $e$ is a polarized projection onto an elliptic factor then
$$
         P=q^\dagger e q=
                 \begin{pmatrix} k& F^\dagger\\ F&p-k\end{pmatrix},
              \qquad P^2=pP .                                      \tag{3}
$$
Indeed the diagonal entries are integers and the relation on an off-diagonal entry gives their sum $p$ when $F\ne0$. If $F=0$ the diagonal entries are zero or $p$, and a proper projection would be the corresponding coordinate projection in the rational coordinates. It cannot descend since $\gamma$ is invertible. Positivity and (3) give $1\le k<p$ and $\deg F=k(p-k)$. Killing the graph gives $F|_{E[p]}=k\gamma$.

Conversely with these two conditions the matrix (3) satisfies $P^2=pP$ and kills $\Gamma_\gamma$ by the top and bottom equations, using $\gamma^\dagger\gamma=-1$ on the finite module. Write $P=Vq$. Then $qV$ kills $B_\gamma[p]$: for $q(x)$ killed by $p$ one has $px\in\Gamma_\gamma$, so $Px\in E^2[p]$ and $P(Px)=0$. The kernel of $P$ on $E^2[p]$ is exactly $\Gamma_\gamma$ by its bottom equation. This proves the assertion. Therefore $e=qV/p$ is an integral symmetric idempotent giving the elliptic splitting.

Modulo two the projector is precisely $P$ in the binary identification since $q^\dagger q=pI$. Exchange of its image and kernel by $\varphi$ means $\varphi P\varphi^{-1}=1-P$ there. On exchanging the two rows and columns this says $F=F^\dagger$ modulo two, exactly the evenness of $\operatorname{Tr}F$ since $F+F^\dagger=[\operatorname{Tr}F]$. This proves (1).

## 3. The finite list

If (1) holds, put $z=\operatorname{Tr}F/2$. The bound $z^2\le\deg F$ is strict by nonscalarity of the action modulo $p$. It gives $|z|<p/2$, and the reduction of the trace specifies $z$ uniquely. Then $h=F-z$ gives (2). Conversely $F=z+h$ recovers (1). The required reduction of $h$ is a nonzero trace-zero element of the nonsplit Cartan algebra, so its square $-N$ is a nonsquare modulo $p$. The order $\mathbf Z[h]$ has discriminant $-4N$. In particular for an ordinary reduction with endomorphism order of discriminant $\Delta$, $-4N=\Delta f^2$ for some positive integer $f$, and $|\Delta|\le p^2-1$. If $\Delta$ is odd then $f$ is even and $|\Delta|\le(p^2-1)/4$.
