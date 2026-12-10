# Central order and the information retained by wild unit ranks

R57 Supplement 326. Fix the two original curves \(E_d\), an inert good study prime \(p\), \(K_0=\mathbf Q_{p^2}\), \(O=\mathcal O_{K_0}\) and \(N=p^2-1\). Write \(S_H(W)\) for the integral pure reader R312 (A1) of a norm-coherent unit with Coleman series \(H\), and use \(x=NW\). R301 identifies the full faithful first-division local unit lattice with \(O^2\) by \({\bf W}=(W_0,W_1)\). R323 gives an actual target and its own dyadic reference which span this space after tensoring with \(K_0\), for at least one \(d\) at each such \(p\).

Two calculations locate the precision missing from that rational span. The first uses fixed globally defined functions on the original elliptic curves and gives the exact finite wild determinant of their modification. The second keeps an entire prescribed first-division unit fixed and constructs genuine local norm-coherent lifts with different central orders. Only the unmodified original global system retains both its fixed elliptic-unit index and its original usual Selmer input.

## A global operation preserving the rational finite-layer data

Fix a positive ordinary integer \(a>1\) equal to one modulo the two old moduli and prime to the two fixed smoothers. Exclude the finitely many study and auxiliary primes dividing \(a\). Write \(\gamma_a\) for multiplication by \(a\) on Gaussian division points. For an original global normalized Robert function \(G\) put
\[
 G^{[k]}(P)=\prod_{i=0}^k G([a]^iP)^{\binom{k}{i}(-a)^{k-i}}
 \qquad(k\ge1).
\]
This is one rational function, fixed as \(p\) varies. On division fields this operation is the integral group-ring operator \((\gamma_a-a)^k\): the CM generator of the ideal \((a)\) is \(a\) in the two characters, by the choice of the old congruence. Multiplication by \(a\) fixes the old points. The same operator commutes with corestriction at all auxiliary levels prime to \(a\), so it carries the complete norm identities there to norm identities. At each finite layer \(\gamma_a\) has finite order. Thus this operator acts invertibly on every rational character component in characteristic zero, since \(a>1\) is not a root of unity. In particular the rational group-ring span of the full orbit of a given unit is unchanged in every layer.

In the reader at positive integral \(j=x\), the \((j+1)\)-st invariant logarithmic derivative contributes \(a^{j+1}\), while changing the first-division point from \([b]P\) to \([ab]P\) in its angular sum contributes \(\omega(a)^{-j}\). This is also true when the angular character is trivial, since the retained study Euler factor on R313's two sides is the same. Equivalently one can apply the integer \(W=n\) formula (A2) of R312, in which \(D_z^{1+Nn}\) acquires \(a^{1+Nn}\). The points \(x=Nn\) already accumulate on the disc. The exact identity of analytic readers follows:
\[
 S_{G^{[k]}}(x/N)=a^k(\langle a\rangle^x-1)^k S_G(x/N),
 \qquad \langle a\rangle=a/\omega(a).
\]
Its extra central order is exactly \(k\), since \(\log_p\langle a\rangle\ne0\). At the negative point \(x=-1\) the factor is \((\omega(a)-a)^k\ne0\). In the two coordinates of R301 the same factor multiplies the whole first-division column, since \(\omega(a)\in\mathbf Z_p\). If the modification is applied to both original target functions and the references are preserved, the finite-index determinants which were nonzero remain nonzero.

The corresponding statement for the paired logarithmic rows at wild levels uses the two coefficient embeddings. Let \(\theta\) be a finite-order character with tame part \(\omega\) and wild part \(\nu\). Let \(\theta'\) be its coefficient conjugate under the automorphism raising tame roots to \(p\) and fixing \(p\)-power roots. Choose a local Frobenius lift \(c_p\) with the same action on these two sets of roots; the unramified extension and the totally ramified \(p\)-cyclotomic extension are disjoint. In the first logarithmic row the factor is \((\theta(\gamma_a)-a)^k\). In the row obtained by applying \(c_p\) to the \(\theta'\)-projection the factor is the same. Thus the ranks of these finite-layer paired matrices survive as well. This statement concerns these defined pairs and does not assert a formula for integral coordinates in wild extensions.

Here is the precise integral cost on the full wild group ring. Put
\[
 m=v_p(a-\omega(a))\ge1,\quad
 H_r=(1+pO)/(1+p^rO),\quad o_r=p^{\max(0,r-m)}\qquad(r\ge1).
\]
Then \(|H_r|=p^{2(r-1)}\), and \(o_r\) is the order of \(\langle a\rangle\) in \(H_r\), by the local logarithm. The determinant on the tame \(\omega\)-part of the regular finite group ring is the product over every character of \(H_r\). Their values on \(\langle a\rangle\) run through all \(o_r\)-th roots of unity equally often. Up to sign the determinant of the \(k\)-th power operation is therefore
\[
 (a^{o_r}-\omega(a)^{o_r})^{k|H_r|/o_r},\qquad
 v_p(\det)=k\frac{|H_r|}{o_r}\bigl(m+v_p(o_r)\bigr).
\]
This includes \(r=1\). For \(r\ge m\) the latter quantity is \(k r p^{r+m-2}\). The average cost per wild character tends to zero although the central order has increased by \(k\). At \(r=1\) the actual target unit index in R159 increases by \(km\); the finite-index identity there cannot be retained for the modified system. The group-ring determinant above computes the cost on the regular representation, not the class number of the modified field.

## Preserving the prescribed full first-division unit

This part is local. Fix a true first-division unit \(u\) in the faithful \(e\)-component \(U\) of R301, satisfying
\[
 W_0(u)\in p^4 O,\qquad W_1(u)\in p^3 O.
\]
These are the necessary divisibilities in R301 for an original bad residual prime. There are norm-coherent local units with **this same first-division element \(u\)** for which the orders of the pure reader at the original center are exactly \(2,3,4\), respectively.

We first record the center map on arbitrary local norm-coherent units. In the notation of R312 put
\[
 C_m=[Z^{Nm}]H'(Z)/H(Z),\qquad \ell(Z)=Z(1-t/\tau)E(t),
 \qquad t=Z^N/p,\qquad t_1^N=p\tau .
\]
At \(W=0\) one has \(R_n(0)=1\) for \(n>0\), \(R_0=p^2\), and the auxiliary factor is \(E(t)^{-1}\). Hence
\[
 S_H(0)=p C_0+
 \frac1p\left(\frac{\sum_m C_m(p\tau)^m}{E(\tau)}-C_0\right).
\]
At the \(N\) primitive division points \(\ell'(\xi t_1)=-N E(\tau)\). Averaging the logarithmic derivative over those points and applying the differentiated Coleman norm identity with \(\pi=-p\) gives
\[
 \frac{\sum_m C_m(p\tau)^m}{E(\tau)}
 =-\sum_{P\ne0}D_\ell\log H(P)=(1-\pi) C_0,\qquad
 S_H(0)=(p+1)C_0.
\]
Here \(C_0=D_\ell\log H(0)\). Moreover \(C_0\equiv W_0(H(t_1))\bmod p\). Indeed the constant of the Coleman unit can be removed when computing its derivative; the linear coefficient of its normalized power series agrees modulo \(p\) with the normalized linear coefficient of its evaluation in the uniformizer \(t_1\). The value of \(H(0)\) differs from its Teichmüller residue by an element of \(pO\), invisible at this first uniformizer coefficient since \(N>1\). R301 (4) identifies that coefficient with \(W_0\bmod p\).

Every element \(v\in U\) is the first term of an integral norm-coherent system. To verify this, let \(L_r\) be the \(r\)-th Lubin–Tate division field over \(K_0\). Its full Galois group over \(K_0\) is abelian, so \(\Delta=\operatorname{Gal}(L_1/K_0)\) acts trivially by conjugation on \(\operatorname{Gal}(L_r/L_1)\). Local reciprocity from \(L_1^\times\) is equivariant. The nontrivial rational idempotent \(e\) therefore maps to zero in every such relative Galois group. The local norm theorem gives preimages from every finite layer, which are units because the input has valuation zero. Taking their \(e\)-parts preserves the norms; compactness of the product of the finite-level unit groups gives a compatible infinite sequence by the finite intersection property. For the associated norm-fixed Coleman series use the Lubin–Tate unit case of Schneider and Venjakob, *Coates–Wiles homomorphisms and Iwasawa cohomology for Lubin–Tate extensions*, Theorem 2.2 (Coleman's theorem), with its norm formula. [Author PDF](https://www.mathi.uni-heidelberg.de/~venjakob/papervenjakob/iwasawa-coh-final.pdf)

Use \(a_0=1+p\) and let \(\gamma\) be its image under the local \([a_0]\)-action. This auxiliary local choice is independent of the fixed global \(a\) above. On the faithful inverse limit write the multiplicative operation additively. The coefficient ring \(O=e\mathbf Z_p[\Delta]\) acts continuously. On the reader it acts by its \(\omega\)-value: this follows at \(W=n>0\) by the degree \(1+Nn\) derivative in (A2), followed by the identity theorem and continuity. For the same reason \(\gamma\) acts on the reader by multiplication by \(A(W)=a_0^{1+NW}\) and on \(C_0\) by \(a_0\). Its action at the first-division level is the identity.

Since \({\bf W}\) is an integral isomorphism, \(v=(1-a_0)^{-3}u\) belongs to \(U\) and \(W_0(v)\in pO\). Lift \(v\) to a norm-coherent unit \(H\). Also lift any unit having \(W_0\) a unit to a norm-coherent \(H_\star\). Then \(C_0(H)\in pO\) and \(C_0(H_\star)\in O^\times\). The replacement
\[
 H'=H-\frac{C_0(H)}{(a_0-1)C_0(H_\star)}(\gamma-1)H_\star
\]
is integral, keeps the first level \(v\), and has \(S_{H'}(0)=0\). One of \(H'\) and
\[
 H'+(\gamma-1)(\gamma-a_0)H_\star
\]
has a simple zero at the center. Both have zero value there and the same first level, while the difference of their first derivatives is
\((a_0-1)A'(0)S_{H_\star}(0)\ne0\). Call such a choice \(H''\). The unit
\[
 F=(\gamma-a_0)^3 H''
\]
now has the desired first term \(u\) and central order exactly four. For \(j=2,3\), the unit \(F+(\gamma-1)(\gamma-a_0)^jH_\star\) also has first term \(u\). Its central order is exactly \(j\) since \(A(0)-1=a_0-1\ne0\), \(A'(0)\ne0\) and \(S_{H_\star}(0)\ne0\).

Thus even both exact original local readings and the full local relative norm equations, with the known rank-two lower order at the center, admit these different central behaviors whenever the prescribed point satisfies the displayed bad-prime divisibilities. The construction of these three lifts makes no assertion about a global primitive elliptic-unit generator, global tame Euler-system classes, or usual Selmer ranks. Those are the arithmetic data that an original upper bound would still have to use.

## Exact norm valuations at every finite character

At a fixed study prime, choose a positive integer \(M\) divisible by both old moduli and prime to \(p\). It can be chosen divisible by the fixed smoothing integers as well. Put \(a=1+pM\) and \(b=1+2pM\), and let \(\gamma\) act through Gaussian multiplication by \(a\). Compare the two integral global systems
\[
 (\gamma-a)^k G,\qquad (\gamma-b)^k G .
\]
Both are explicit products of translates of the same rational Robert function, as in the first section. They have the full norm relations away from primes dividing \(a\). At a finite-order character \(\theta\) on any finite ray layer, put \(\zeta=\theta(\gamma)\). If the prime-to-\(p\) part of \(\zeta\) is nontrivial, both \(\zeta-a\) and \(\zeta-b\) are units. If \(\zeta\ne1\) has \(p\)-power order, \(0<v_p(\zeta-1)<1=v_p(a-1)=v_p(b-1)\). For \(\zeta=1\) both valuations are one. Thus the two systems have **identical multiplier valuations at each individual finite-order character**, including the trivial character. Every sum of these valuations and every resulting valuation of a product norm agrees. The same calculation applies to both original curves, to any sets of finite-order characters selected in either anticyclotomic quotient, and to their semilinearly paired logarithmic rows with the trivializations in the first section. It concerns finite characters; translation by a fixed infinite-order arithmetic character requires the separately stated specialization below.

For \(k=1\) one can also compare the abstract integral cokernels of the two multipliers on the regular lattice of a finite \(p\)-group quotient. On a cyclic orbit of length \(p^h\), setting \(\gamma=a\) in the cyclic group ring gives \(O/(a^{p^h}-1)\). Setting \(\gamma=b\) gives \(O/(b^{p^h}-1)\). Both have length \(h+1\) and hence are isomorphic as \(O\)-modules. The regular permutation lattice is the direct sum over the orbits. The action of \(\gamma\) on these quotients retains the scalar \(a\) or \(b\). At the true central character \(\gamma\) takes the value \(a\); consequently the first system adds exactly \(k\) to the order of the pure reader and the second adds zero, whenever the unmodified reader is not identically zero. In this comparison the functions depend on the fixed study prime \(p\). The first section instead supplies one operation fixed as \(p\) varies. Neither operation preserves the global primitive-index assertion R159 for the unmodified original target.

There is a corresponding exact statement for restrictions to anticyclotomic directions of **local** units. In the Gaussian Lubin–Tate tower take \(\gamma_0=[1+p]\), \(a_0=1+p\), and the preceding \(H_\star\). The element \(\gamma_0\) projects to \(1\) in the anticyclotomic quotient since it comes from a principal unit of \(\mathbf Q_p\). If a prescribed local system \(G\) has \(\operatorname{ord}_0 S_G\ge4\), then
\[
 G+(\gamma_0-1)(\gamma_0-a_0)^j H_\star,\qquad j=2,3,
\]
has the **same entire system of anticyclotomic norms** as \(G\), including the full first-division norm. This follows at each finite level by corestriction equivariance. It also has the same images in the arithmetic anticyclotomic quotient in which \(\gamma_0\) acts as \(a_0\), because the second factor then specializes to zero. This last assertion is an equality in the twisted group-ring specialization, without identifying it with an untwisted norm. The two original Gaussian curves have the same rational-principal local direction. On the pure reader the added term is \((A(W)-1)(A(W)-a_0)^j S_{H_\star}(W)\). It has order exactly \(j\), giving distinct transverse central orders with these two whole local restrictions unchanged. This calculation respects the true arithmetic character versus its Teichmüller lift. It supplies no new global elliptic-unit generator of the original target.
