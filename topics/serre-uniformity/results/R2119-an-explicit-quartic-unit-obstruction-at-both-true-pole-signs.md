# An explicit quartic-unit obstruction at either true pole sign

Let $p>73$ be prime, $p\equiv1\bmod8$, and put
$$
 C=\mathbf Q(\zeta_p)^+,\qquad d=(p-1)/2,\qquad a=v_2(p-1).
$$
Write $F$ for the real cyclic quartic subfield of $C$. Choose a primitive residue $b\bmod p$, set $\tau(\zeta_p)=\zeta_p^b$, and form the unit
$$
              u=N_{C/F}\left(\frac{\zeta_p^b-\zeta_p^{-b}}
                                   {\zeta_p-\zeta_p^{-1}}\right).
$$

**Theorem (proved).** At every true pole $r$ of an actual rational non-CM point $P$ on $X=X_{\rm ns}^+(p)$, one has $r\equiv\pm1\bmod p$. Reduce $u,\tau u,\tau^2u,\tau^3u$ at any prime above $r$, and take their four quadratic signs in $\mathbf F_r^\times$. The signs cannot alternate around the four-cycle. Either alternating pattern is forbidden, independently of $P$, its pole depth or its marking. Among the primes of **each** sign $r\equiv1$ or $-1\bmod p$, the forbidden condition has relative natural density exactly $1/8$.

The proof identifies the small Kummer characters responsible for this obstruction. They are independent of the dimension and ramification of the dyadic Eisenstein algebra.

## 1. An integral two-dimensional representation over the Eisenstein order

Use [the full dyadic Eisenstein support theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md) and [the full rational torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md). Write $\mathcal T$ for the completed dyadic Eisenstein order of $J=\operatorname{Jac}X$, and $W=(T_2J)_{\mathfrak m}$. Choose an odd auxiliary prime $q$ with
$$
                 q\equiv b\bmod p,\qquad q\equiv -1\bmod 2^a.
$$
Such a prime exists by Dirichlet. Choose a tame inertia generator at $p$, also written $\tau$, inducing the specified automorphism of $C$. One can prescribe its cyclotomic action since $b$ is primitive. Put $A=\operatorname{tr}(\tau)$ in the simultaneous Hecke representation and $s=A-2$. Set
$$
                      B_q=T_q-1-q,\qquad y=B_qP\in J(\mathbf Q).
$$

The specialization of $y$ generates the dyadic Eisenstein component module $C_E\simeq\mathcal T/s\mathcal T$. Indeed $q$ splits in $\mathbf Q(\sqrt{-p})$, with both genus signs negative. Its ideal class projects to a generator of the cyclic 2-Sylow group. The generator proof of the full dyadic support theorem works unchanged with arbitrary odd part of that class, since it first projects to the trivial odd character. Explicitly in that proof the operator is multiplication by $c_2+c_2^{-1}$, with $c_2$ the 2-primary projection, and the same successive orders $3,5,\ldots,n-1$ result.

In the present setting there is a Hecke-equivariant identification
$$
               C_E\simeq W/(\tau-1)W
$$
under which the specialization of $y$ is the image of the Kummer cocycle value $k_y(\tau)$. For detail, the identity component over the geometric residue field at $p$ is unipotent and the formal kernel is uniquely 2-divisible. Hence over the maximal unramified extension the subgroup specializing into the identity component is uniquely 2-divisible. The local Kummer map on the 2-primary component group is therefore injective into inertia cohomology. The latter is $W/(\tau-1)W$ on this summand: wild inertia acts trivially, and the tame action here factors through its pro-2 quotient since all local types are dyadic and the monodromy is unipotent after a dyadic extension. The other inertia factors have no continuous homomorphism to $W$. For the component comparison take points over the maximal unramified field, which surject onto the geometric component group by smoothness and Hensel lifting. The 2-adic completion is the dyadic component group, by the divisibility just noted, and the finite Kummer injections for all powers of two give the stated injection after taking limits. The two groups have the same order, since on each characteristic-zero embedding $\det(\tau-1)=2-A$ and the determinant length on $\mathcal T$ is the length of $C_E$ by the full dyadic support theorem.

Consequently $W$ is generated over $\mathcal T[\tau]$ by $k_y(\tau)$. Indeed $\tau^2-A\tau+1=0$, and $\mathcal T[\tau]$ is local with $\tau-1$ in its radical since $A\equiv 0\bmod\mathfrak m$. Apply Nakayama to the preceding identification. The map
$$
 \mathcal T[U]/(U^2-AU+1)\longrightarrow W,\qquad
             f\longmapsto f(\tau)k_y(\tau)
$$
is an isomorphism of modules, by equality of rational dimensions and torsion freeness of the source.

Project $\mathcal T$ onto the prime-level dyadic cuspidal Eisenstein order $R$, via the quadratic twists of the prime-level systems. This is a surjection by the full dyadic support theorem and good-Hecke generation: at good primes it sends $T_j$ to $(\frac jp)T_j^{(0)}$ for the prime-level operator $T_j^{(0)}$. Write $\mathfrak n$ for the maximal ideal of $R$ and $t$ for the image of $B_q$. On $W_R=W\otimes_{\mathcal T}R$, write $\rho$ for the Galois action. In the basis
$$
                  e_2=k_y(\tau),\qquad e_1=(\tau+1)e_2
$$
with vectors ordered $e_1,e_2$, one has
$$
 \rho(\tau)=-1+N,\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$
Here and below cocycles are projected to $W_R$ when working in this basis.

## 2. An inertia commutator detects one bit

Let $I_0$ be the Eisenstein ideal of $R$. By B. Mazur, *Modular curves and the Eisenstein ideal* (1977), II, §§9, 16, on the index, and the good-prime criterion, $R/I_0=\mathbf Z/2^{a-2}$ and $T_q^{(0)}-1-q$ generates $I_0$. We use the **if and only if** assertion of [Calegari–Emerton, *On the ramification of Hecke algebras at Eisenstein primes* (2005), Proposition 3.18](https://www.math.uchicago.edu/~fcale/papers/Deformation.pdf). Since
$$
              t=-(T_q^{(0)}-1-q)-2(q+1)
$$
and $2(q+1)\in 2I_0$, $t$ also generates $I_0$. It is a non-zero-divisor as $I_0$ has finite index in the finite flat order.

For any $\gamma\in G_{\mathbf Q}$ let $c_\gamma$ be the lower-left entry of $\rho(\gamma)$, and put $\epsilon=(\frac{\cdot}{p})$ on $G_{\mathbf Q}$ via the mod-$p$ cyclotomic character. Simultaneous Chebotarev approximation gives
$$
       \operatorname{tr}\rho(\gamma)\equiv
          \epsilon(\gamma)(1+\chi_{\rm cyc,2}(\gamma))\pmod{tR}.
$$
As $\epsilon(\tau)=-1$ and $\chi_{\rm cyc,2}(\tau)=1$, we obtain
$$
       c_\gamma=\operatorname{tr}\rho(\tau\gamma)+
                      \operatorname{tr}\rho(\gamma)\in tR .
$$
In particular the bottom coordinate modulo $\mathfrak n$ gives a trivial Galois quotient $W_R\to\mathbf F_2$.

For $g$ an arithmetic Frobenius at $q$, one has the stronger identity
$$
                         c_g\equiv t\pmod{\mathfrak n t}.
$$
Indeed $\tau g$ acts by a square modulo $p$, so every approximating good-level prime with this same sign is **not** a Mazur generator. Its prime-level trace minus its degree belongs to $\mathfrak n I_0$, since $I_0$ is principal and the local ring has residue field $\mathbf F_2$. Passing to the limit gives $\operatorname{tr}\rho(\tau g)\equiv1+q\bmod\mathfrak n t$. Also $\operatorname{tr}\rho(g)=1+q+t$, proving the identity.

Fix a cusp $c$, let $x=[P-c]\in J(C)$ before removing any torsion, and put $z=[(\tau-1)c]$. For $D\in J(C)$ let $\psi_D$ denote its Kummer character on $G_C$ obtained by projecting to the bottom coordinate modulo $\mathfrak n$. It is a homomorphism to $\mathbf F_2$, independent of cocycle lifts. We show
$$
               \psi_x(\sigma)=1,\qquad
               \sigma=g\tau^2g^{-1}\tau^{-2}\in G_C.              \tag{1}
$$

For the torsion computation project the dyadic torsion to $(W_R\otimes\mathbf Q_2)/W_R$. This uses the natural map from the corresponding quotient for $W$; the projected Kummer cocycle on a torsion point represented by $v$ is $\gamma\mapsto(\rho(\gamma)-1)v$ up to a coboundary. On all $C$-rational torsion, Eichler–Shimura and the common action of $g,\tau$ on $C$ give
$$
            tD=\{-2(q+1)+(1-q)N\}D .
$$
Thus the bottom coordinate is killed by $t$, since $t+2(q+1)$ is a unit times $t$, and hence also by $2^{a-2}$. In particular
$$
                 Z=B_q c=(1-q\tau^{-1})z
$$
projects to the top line, as $1+q$ kills the bottom coordinate of $z$. Its top coordinate is killed by $t$. We have $y=B_q x+Z$ on $G_C$ in the sense of the corresponding Kummer classes.

Set $M=\rho(g)N\rho(g)^{-1}$. Its bottom row is $(-c_g^2/q,\rho(g)_{11}c_g/q)$, in $t^2R\times tR$. Hence
$$
          \rho(\sigma)=(1-2M)(1+2N),\qquad
          (\rho(\sigma)-1)_{\rm bottom}\in 2t^2R\times 2tR.
$$
In particular the bottom coordinate of $k_Z(\sigma)$ lies in $2tR$, since the top coordinate of $Z$ has a lift in $t^{-1}R$, and every coboundary has bottom value in $2tR$ at $\sigma$. On the other hand $k_y(\tau^2)=e_1$, and the relation $g\tau^2=\sigma\tau^2g$ gives
$$
               k_y(\sigma)=2M k_y(g)+
                            (\rho(g)-\rho(\sigma))e_1 .
$$
Its bottom coordinate is $c_g\bmod 2tR$. We deduce that $t\, k_x(\sigma)_{\rm bottom}\equiv c_g\bmod 2tR$. Cancellation of $t$ and reduction modulo $\mathfrak n$ prove (1).

## 3. Descent to the real quartic field

Use the natural conjugation action on characters, $(\tau\psi)(h)=\psi(\tau^{-1}h\tau)$. The Kummer construction is equivariant, since the bottom quotient is trivial. Thus $(\tau-1)\psi_x=\psi_z$ and $(\tau-1)^3\psi_x=0$, the latter because $(\rho(\tau)-1)^2=4(1-N)$ on the projected torsion. More explicitly $(\tau-1)^2 z$ has the same projection as $-4\tau z$, so its projected mod-two Kummer character vanishes. But $(\tau-1)^2\psi_x\ne0$: writing $h=g\tau^{-1}\in G_C$, one has $\sigma=h\tau^2 h^{-1}\tau^{-2}$, and (1) gives $((1+\tau^{-2})\psi_x)(h)=1$.

Also $\psi_x(\tau^d)=0$. In fact $\rho(\tau^d)=1-dN$ and $k_y(\tau^d)=(d/2)e_1$. The bottom coordinates of all coboundaries and of the torsion cocycle for $Z$ vanish here. Using $y=B_q x+Z$ and cancelling $t$ proves the assertion.

It follows that $\psi_x$ extends to a character $\Psi_x$ of $G_F$ trivial on $\tau^4$. Indeed $G_F/G_C$ is generated by $\tau^4$ with order $d/4$, and $\tau^4$ fixes $\psi_x$, with the single power relation just checked. The extension remains killed by $(\tau-1)^3$, since every conjugate also vanishes on $\tau^4$, and its second difference remains nonzero.

This quadratic character is unramified at every odd finite place of $F$. Away from $2,p$ use good reduction and étale division for $J$, and the fact that $C/F$ is unramified there. At $p$ the wild inertia has odd pro-order and the relevant tame inertia is generated by $\tau^4$. Furthermore its Kummer squareclass has even valuation at all places over two. It suffices to check this on $C$, unramified over $F$ at two. The bottom quotient $J[2]\to\mathbf F_2$ on the generic fibre extends over the integers of $\mathbf Q_2$ to a finite flat quotient, by taking the schematic closure of its kernel in the good model and dividing by that finite flat subgroup. This group of order two is either $\mu_2$ or the constant group $\mathbf Z/2$ by the Tate–Oort classification (J. Tate and F. Oort, *Group schemes of prime order*, 1970). The point $x$ extends by properness, so the pushed-out division torsor is flat over the local integers. In the multiplicative case this gives a unit Kummer class by flat Kummer theory. In the constant case it gives an unramified class, also of even valuation.

The class number of $F$ is odd. Otherwise a nonzero quadratic unramified class character could be chosen invariant under the cyclic group of order four, by its action on the nonzero mod-two dual. This would give a Galois extension of $\mathbf Q$ of degree eight unramified at finite primes outside $p$, abelian because its kernel of order two is central and its quotient cyclic. Its inertia at $p$ would have order four, giving a quadratic field unramified at all finite primes, an impossibility. Consequently a squareclass with even valuations everywhere finite is represented by a unit of $F$.

## 4. Identifying the forbidden signs

The unit $u$ in the statement has norm $-1$ to $\mathbf Q$. The ratio defining it is a unit since both numerator and denominator generate the same prime at $p$ in the full cyclotomic field. Its norm from $C$ is the sign obtained by permuting the residues $1,\ldots,(p-1)/2$ up to sign under multiplication by $b$, hence is $(b/p)=-1$ by Gauss's lemma. The four conjugates of $u$ are independent modulo squares. Indeed their span is an image of the regular module $\mathbf F_2[\tau]/((\tau-1)^4)$, and every nonzero ideal contains $(\tau-1)^3=1+\tau+\tau^2+\tau^3$, which maps to $-1$, a nonsquare in $F$. They thus form a basis of units modulo squares by Dirichlet's unit theorem.

Under this identification the class of $\Psi_x$ has the form
$$
               (\tau-1)u+\delta(\tau-1)^2u+\delta'(\tau-1)^3u
$$
in additive squareclass notation, by its exact length three. At a prime with alternating signs, the first term evaluates nontrivially and the other two trivially. Hence $\psi_x$ evaluates nontrivially for **every** choice of the cusp $c$. But at a true pole [the true-pole theorem](R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md) gives $r\equiv\pm1\bmod p$, and at a chosen place of $C$ above $r$ the point reduces to some cusp $c$. Then $x=P-c$ reduces to zero, so its mod-two Kummer value is zero by good reduction and étale division. This proves the contradiction.

For the stated relative density it suffices to show that the four unit classes stay independent over $\mathbf Q(\zeta_p)$. A kernel of restriction from $F$ would be a nonzero invariant submodule and therefore contain $-1$. This is impossible since $\mathbf Q(\zeta_p)$ does not contain $i$, by ramification at two. Both cyclotomic Frobenius elements under consideration, $1$ and $-1$ modulo $p$, restrict trivially to $F$. More precisely apply Chebotarev to the compositum with the four square roots. Above each prescribed element the sign tuples form a torsor under the full group of sixteen sign changes, and the alternating subset is conjugation stable. Its proportion is $2/16=1/8$.

## 5. The exact angle from the real point

There is a stronger test when the actual pole cusp is recorded. Fix a complex embedding and use the induced real embedding of $F$. Choose the two endpoint cusps $c_1,c_2$ of the following real path through $P$. Write $c_2=\tau^j c_1$. Then $j$ is odd. There is a unique $k\bmod4$ for which **both** real ratios
$$
            \frac{\tau^{k+1}u}{\tau^k u},\qquad
            \frac{\tau^{k+j+1}u}{\tau^{k+j}u}
$$
are positive. At any true pole, choose a place in $C$ and write its actual cusp as $\tau^i c_1$. Then
$$
                     \frac{\tau^{k+i+1}u}{\tau^{k+i}u}
$$
must be a square in the residue field. Thus the real marking determines which neighboring pair of signs to compare at any specified pole angle.

For the real path, use the complex uniformization with respect to a real differential and scale its period lattice by a positive real number. The primitive real and purely imaginary periods are $1$ and $iy$ for $y>0$. The lattice is either $\langle1,iy\rangle$ or $\langle1,(1+iy)/2\rangle$. Indeed doubling every period puts it in the rectangular sublattice by conjugation, and primitivity excludes the two single-axis half-periods. Vary $y$ from zero to infinity using this same choice, transporting the marking with the displayed basis. Complex conjugation has constant matrix along the path, hence the marking continues to be real. At infinity the angular $p$-torsion generator is represented by $1/p$; at zero it is represented up to sign by $iy/p$, as one sees by taking $iy$ as first period with second period $-1$ or $(iy-1)/2$, respectively. Both paths extend to the compactification by the usual Tate charts. These two directions are opposite eigenspaces for complex conjugation on $E[p]$.

In the nonsplit Cartan coordinates $\mathbf F_{p^2}$ complex conjugation must be $v\mapsto b_0\bar v$ with $N(b_0)=1$, since its two distinct rational eigenvalues preclude a Cartan element. The ratio of vectors in the two eigenlines is a nonzero trace-zero element. Its norm is a nonsquare since $-1$ is square modulo $p$. The cusp labels are the norms of the angular vectors modulo signs, with $\tau$ acting by division by $b$, as in [the cusp calculation, §2](R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md). Hence $j$ is odd. This description uses the same transported symplectic basis at both ends and is independent of signs of the primitive periods.

Finally, in the squareclass description of §4 the four possibilities for $\Psi_{P-c_1}$ are exactly $\tau^k(\tau-1)u$, $k\bmod4$, by expanding $\tau^k=(1+(\tau-1))^k$. The character for $P-\tau^i c_1$ is its $i$-th translate, also after descent because the extensions all vanish on $\tau^4$. Both classes $P-c_1,P-c_2$ lie in the identity component of the real Jacobian along the displayed path. They are thus divisible by two over $\mathbf R$, so both Kummer signs at infinity are positive. The four real conjugates of $u$ have negative product, so precisely one sign differs from the other three. The four neighboring ratios therefore have signs $+,+,-,-$ up to cyclic order. For odd $j$ the two positivity conditions select a unique $k$. The finite test now follows by reducing $P-\tau^i c_1$ at the chosen place, as in §4.
