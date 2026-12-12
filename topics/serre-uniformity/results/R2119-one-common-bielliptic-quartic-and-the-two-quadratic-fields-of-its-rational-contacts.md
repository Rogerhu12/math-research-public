# One common bielliptic quartic and the two quadratic fields of its rational contacts

Let $p>37$ be an actual nonsplit Cartan normalizer prime for a non-CM elliptic curve $E/\mathbf Q$, let $\varepsilon=\varepsilon_K$ be the Cartan sign, and assume $(2/p)=-1$, equivalently $p\equiv3,5\pmod8$. Compare the minimum-two polarization in the [unglued R1885 family](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md) with the minimum-two polarization in the [exact genus-three spectrum of the single $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md).

**Theorem (proved).** The two polarized threefolds are geometrically isomorphic. Their rational plane quartics are related by twisting through $\varepsilon$ and their distinguished rational bielliptic involution $\jmath$. They have the same rational bielliptic quotient $F$, with an actual degree-two map from each quartic over $\mathbf Q$. The image of the rational bitangent contacts supplies a rational point of $F$, so $F$ is an elliptic curve after choosing it as origin. Its isomorphism class over $\mathbf Q$ is a quadratic twist of $E$. If the rational bitangent is ordinary, write $\gamma_1,\gamma_2$ for the quadratic characters of its two contacts in the unglued and glued models, allowing the trivial character for split contacts. Then
$$
                           \gamma_2=\gamma_1\varepsilon .
$$
The two contact algebras thus recover the actual Cartan character, including its ramification away from the large-prime reduction range. An ordinary rational bitangent is automatic whenever either reduction meets the hyperelliptic specialization criterion of the [ramified reduction theorem](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md).

## 1. Two integral graph descriptions

In reduced coordinates on the unglued binary block use
$$
 P_1=\begin{pmatrix}2&1\\1&(p+1)/2\end{pmatrix},
 \qquad r_0=(-1,2)^t,\qquad Q_1=P_1\oplus p .
$$
Here $\det P_1=p$, the binary minimum is two, $P_1r_0=(0,p)^t$ and $P_1[r_0]=2p$. It belongs to the R1885 genus. Indeed in the oriented basis $r_0,(0,-1)^t$ it has the R1885 matrix with $A=2,B=-1,c=(p+1)/2$. The $p$-graph on this model is $(r_0 t,\Theta_1t)$ with trace-zero Cartan operator $\Theta_1^2=2$ on $E[p]$ after identifying the third factor geometrically with $E$.

For the glued model use $Q_2=\operatorname{diag}(2,p,2p)$ with source coordinates $(x,y,z)$. The minimum-two binary form $\operatorname{diag}(2,p)$ belongs to the negative genus, and its binary radical is the first axis modulo two and the second modulo $p$. The two kernels are therefore $(t,0,t)$ on two-torsion and $(0,v,\Theta_2v)$ on $p$-torsion, where $\Theta_2=\Theta_1^{-1}$ and $\Theta_2^2=1/2$. Indeed the contribution of the second coordinate to the $p$-pairing is one and that of the third is $2\det\Theta_2=-1$. These Cartan elements exist because $2$ is a nonsquare and the trace-zero line in the nonsplit quadratic algebra represents all nonsquares upon taking squares.

These displays also describe the appropriate polarization for arbitrary preselected nonzero trace-zero Cartan maps in the two constructions. Their ratios to $\Theta_1,\Theta_2$ are nonzero elements $s$ of $\mathbf F_p$. For the unglued model choose an integral unimodular transformation of the binary block sending its original active coordinate to $s r_0\bmod p$. Then the original graph with map $s\Theta_1$ maps to the displayed graph, because the new parameter is $s t$. For the glued model send the original common active coordinate to $s e_2\bmod p$ and to $e_1\bmod2$. These choices can be completed to determinant-one matrices in the residue fields and lifted simultaneously in $\mathrm{SL}_2(\mathbf Z)$ by CRT and elementary generators. The changes take place among two rational copies of $E$, so respect rational descent. Pulling back the displayed binary forms gives actual polarizations in the original coordinates, with the same binary classes. In each of the relevant genera a reduced form of minimum two has precisely this class: for determinant $p$ its off-diagonal entry in a minimum-two reduced basis is $\pm1$, and for determinant $2p$ it is zero.

## 2. The geometric isomorphism and its descent cocycle

After taking the two-quotient alone in the glued model its geometric multiplicity lattice is
$$
                \mathbf Z^3+\tfrac12\mathbf Z(1,0,1).
$$
The map on coordinates
$$
                      (X,Y,Z)=(x-z,\,2z,\,y)                       \tag{1}
$$
identifies this lattice integrally with $\mathbf Z^3$. Alternatively the corresponding isogeny on the original product has kernel exactly $(t,0,t)$ for $t\in E[2]$. Direct substitution gives
$$
       2x^2+py^2+2pz^2
           =2X^2+2XY+\tfrac{p+1}{2}Y^2+pZ^2.
$$
The $p$-graph maps to $(-\Theta_2v,2\Theta_2v,v)$, which is exactly $(r_0 t,\Theta_1t)$ with $t=\Theta_2v$. This proves the asserted polarized isomorphism over $K$, after using a twisting isomorphism $E^K_K\simeq E_K$.

In the common coordinates $(X,Y,Z)$, the nontrivial sign acts in the unglued model by $(X,Y,-Z)$. In the glued model it originally acts by $(x,y,-z)$, which becomes $(X+Y,-Y,Z)$. These matrices commute, and their ratio is
$$
                      J(X,Y,Z)=(X+Y,-Y,-Z).
$$
The order-two integral automorphism $J$ of the polarized quotient is rational on both sides. Its positive eigenspace is the first elliptic axis, on which the polarization has degree two, and its negative plane is $2X+Y=0$. The relative automorphism preserves the graph since $J$ sends $r_0$ to $-r_0$ and $Z$ to $-Z$. The difference of the two rational descent data is exactly the cocycle $\sigma\mapsto J^{(1-\varepsilon(\sigma))/2}$.

## 3. The associated plane involution

The rational Torelli quartics are nonhyperelliptic by R1885 and the [bitangent-field theorem](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md). Geometric Torelli says one of $J,-J$ is induced by a curve automorphism. On the canonical plane the resulting involution is nontrivial and has a fixed axis and an isolated centre. A smooth plane quartic cannot avoid its fixed axis, so its quotient cannot be a genus-two quotient by a fixed-point-free involution. In fact the $+1$-eigenspace on differentials has dimension one for $J$ and two for $-J$. Riemann–Hurwitz excludes the latter sign, which would give an unramified double cover of a genus-two curve. Thus $J$ itself is induced by a unique bielliptic involution $\jmath$. It is rational by faithfulness of the Jacobian action, since $J$ is rational and the separate scalar Torelli twist commutes with it.

Twisting the unglued curve by the rational involution $\jmath$ and character $\varepsilon$ produces a rational curve realizing the second descent datum, with exactly the same scalar Torelli character. More explicitly for a nonhyperelliptic curve the full geometric polarized Jacobian automorphism group is the direct product of the curve automorphism group and the central group generated by $[-1]$. The relative cocycle takes its values in the first factor, so the distinguished scalar character is unchanged and the associated curve twist is as claimed. In particular the genus-one quotient by $\jmath$, on which the twisting automorphism is the identity, descends as the same curve $F$ in both models.

## 4. The rational bitangent and the degree-two map

Both models single out the same geometric line under (1). In the common model the square of a lift of a three-cycle on $E[2]\setminus0$ acts diagonally on the three elliptic factors with trivial Cartan sign. It has no nonzero invariant vector on Jacobian two-torsion and fixes exactly one odd characteristic, by the torsor property and $28\equiv1\bmod3$. This applies to both descent actions. It also follows that the rational involution $\jmath$ preserves that bitangent.

In diagonal projective coordinates for the involution over the algebraic closure the quartic has form
$$
             x^4+x^2 f_2(y,z)+f_4(y,z)=0,\qquad
                         \jmath:(x:y:z)\mapsto(-x:y:z).
$$
The opposite parity for its defining equation would make it divisible by $x$. The isolated centre lies off the curve, as otherwise the curve is singular there. Thus the leading coefficient can indeed be normalized to one. The fixed axis $x=0$ meets the quartic transversely at four points: a repeated root of $f_4$ would give a singularity on the axis. The axis therefore is not a bitangent. Every other invariant line passes through the centre and contains only one point of the fixed axis. As a result, on any invariant ordinary bitangent $\jmath$ interchanges its two distinct contacts. On an invariant hyperflex it fixes the unique contact.

The image of the chosen contact divisor on $F=C/\jmath$ is consequently supported at one geometric point, fixed by Galois because the bitangent and quotient map are rational. This yields $R\in F(\mathbf Q)$ even in the hyperflex case. Choosing $R$ as origin gives an elliptic curve and the desired degree-two maps over $\mathbf Q$. The pullback of its Jacobian is the positive elliptic axis: the pullback has trivial kernel since the double cover is ramified (a nontrivial two-torsion kernel would yield an étale double cover of $F$ factoring the given degree-two map). The axis was a rational copy of $E$ before the common scalar Torelli twist. Hence this elliptic quotient is that twist of $E$, over $\mathbf Q$.

In the ordinary case the geometric contact set on the line is the same on both sides, and twisting multiplies its two-point permutation character by $\varepsilon$, proving $\gamma_2=\gamma_1\varepsilon$. The contact difference $[U-V]$ on this line is anti-invariant and belongs to the kernel of the norm to $F$, which is connected for a ramified double cover. On its preimage plane $2X+Y=0$ the polarization is $(p/2)Y^2+pZ^2$. This last identity locates the small geometric lifts; it does not imply they are defined over a field of bounded degree.

The pencil of lines through the centre gives a further rational map $F\to\mathbf P^1$ of degree two. Its fibres over the invariant bitangents are its branch fibres: restricting the quartic to such a line gives a quadratic equation in $x^2$ with repeated root, including a possible double root at $x^2=0$ in the hyperflex case. Conversely each branch fibre gives such a line. Thus the four invariant bitangents map to the four points of $F[2]$ after using $R$ as origin. This procedure supplies a rational degree-one divisor on the quotient, without asserting a rational point of infinite order on $F$.
