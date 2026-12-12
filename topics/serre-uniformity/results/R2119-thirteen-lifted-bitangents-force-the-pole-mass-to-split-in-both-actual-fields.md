# Simultaneous contact lifts force almost all denominator mass to split in both fields

Let $p>37$ be an exceptional prime of a non-CM $E/\mathbf Q$ with actual nonsplit Cartan field $K$. Put $J=j(E)$, $H=h(J)$ and $L=\mathbf Q(E[2])$. Use the exact single-$2p$ graph and a rational quartic $C$ in its spectrum whose reduced binary form satisfies
$$
       rX^2-2sXY+tY^2,\qquad 2\le s\le r/2,\quad r\le t,
                       \qquad rt-s^2=2p .
$$
We assume $r\ge5$, and $p$ sufficiently large. Write $\tau$ for the scalar Torelli twist, so $\operatorname{Jac}C=A^\tau$ as polarized varieties over $\mathbf Q$. Factor the original product isogeny $\pi=\pi_o\pi_2$ by performing the two-gluing first. We twist the entire sequence by $\tau$. A line is counted as lifting if it is an ordinary bitangent, with distinct contacts $U,V$, and $[U-V]$ lifts through $\pi_o^\tau$ over a field of absolute degree at most a fixed $d_0$. It suffices to require the field to contain the ordered contacts as well, increasing $d_0$ by a fixed factor if necessary. Either ordering gives the same condition.

**Theorem (proved).** Suppose there is at least one true pole. If at least 13 of the 28 lines lift, then
$$
 \sum_{q:\ v_qJ<0,\ q\text{ not split completely in }KL}
           (-v_qJ)\log q\ll_{d_0} H r^{-1/3},                     \tag{1}
$$
and
$$
                    \log^+|J|_\infty\ll_{d_0} H r^{-1/5}.         \tag{2}
$$
Consequently the mass of poles split completely in both fields is at least $(1-O_{d_0}(r^{-1/5}))H$. At every such pole, $q\equiv1\bmod p$ and $2p\mid-v_qJ$. No bound on the number of poles is used.

Here are the geometric and height inputs. We use [the stable graph theorem, §§1–4](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) including its local descent sign and the original multiplicative period formulas. We use the upper comparison $\widehat h_{\lambda_C}([U-V])\ll H$ of [the contact height argument](R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points.md). This comparison uses the stable isogeny inequality and a fixed fine level of the moduli spaces of marked nonhyperelliptic curves and principally polarized threefolds. Its upper bound has no denominator hypothesis. We do not use a lower height estimate depending on the number of poles.

## 1. A local height estimate for differences of lifts

For each counted line take a lift $Y$ and form
$$
     z=[2](\pi_2^\tau)^{-1}Y
             \in (E^\tau)^2\times E^{\tau\varepsilon},\qquad
     \pi^\tau z=2D,\qquad D=[U-V],
$$
where $\varepsilon$ is the character of $K$. Multiplication by two clears the ambiguous kernel. Work over the normal closure $F/\mathbf Q$ of the compositum of all the chosen fields, the contact fields and the quadratic twisting fields, with $K,L$ included. Its degree is bounded in terms of $d_0$ alone, since there are at most 28 lines. In a reduced integral basis of the binary block the three elliptic coordinates have canonical heights
$$
         \widehat h(z_1),\widehat h(z_2)\ll H/r,\qquad
         \widehat h(z_3)\ll H/p.                                    \tag{3}
$$
Indeed the pullback polarization has matrix equal to the binary form and the independent third coefficient $2p$. The least eigenvalue of the binary form is at least $r/2$. The binary basis change is unimodular over $\mathbf Z$ and uses two identical twists. Thus (3) also bounds the heights of each $z_i-\sigma z_i$, $\sigma\in\operatorname{Gal}(F/\mathbf Q)$, up to an absolute factor, by the parallelogram identity. This is a list of bounded size. By L. Merel, *Bornes pour la torsion des courbes elliptiques sur les corps de nombres* (1996), Théorème principal, there is an integer $M=M(d_0)$ killing every torsion point in the list and every torsion coordinate of $z$.

We recall two estimates for any nontorsion $X$ on a twist of $E$ over $F$, with $\widehat h(X)\ll H/r$. At a multiplicative place $w$ let $x_w(X)\in\mathbf R/\mathbf Z$ be the normalized Tate valuation, after splitting if needed. The condition that this is zero is independent of orientation. Write $d_w=[F_w:\mathbf Q_v]/[F:\mathbf Q]$ for $w\mid v$. We claim
$$
 \sum_{w\text{ finite}:\ |J|_w>1,\ x_w(X)=0}d_w\log|J|_w
            \ll H r^{-1/3},\qquad
             \log^+|J|_\infty\ll_{[F:\mathbf Q]} H r^{-1/5}.        \tag{4}
$$

For completeness use the normalized local canonical heights of [Baker–Petsche, *Global discrepancy and small points on elliptic curves* (2005 preprint), §§2–3](https://arxiv.org/pdf/math/0507228). At a finite place the local height of $nX$ is bounded below by $\frac12 B_2(nx_w)\log^+|J|_w$, with the Bernoulli polynomial extended periodically, and is nonnegative at potentially good places. This follows over a semistable extension and hence in the absolute normalization. At infinity choose a fundamental parameter $Q=\exp(2\pi i\tau_0)$, $\Im\tau_0\ge\sqrt3/2$. The corresponding bound is $\frac12 B_2(nx_w)\log|Q|^{-1}-O(1)$, with $x_w$ the normalized imaginary coordinate. The constant is uniform since the non-Bernoulli terms in the Tate product are bounded below by minus a convergent sum of $\log(1+|Q|^j)$ including a bounded number of terms with $j=0$. Also $\log|Q|^{-1}=\log^+|J|_\infty+O(1)$ by the $j$-expansion and compactness.

For $1\le n\le R$ use weights $b_n=1-n/(R+1)$. The Fourier series of $B_2$ has nonnegative coefficients and zero constant term. The Fejér identity $1+2\sum b_n\cos(2\pi n y)\ge0$ gives
$$
     \sum_{n=1}^R b_n B_2(nx)\ge -B_2(0)/2,
     \qquad \sum_{n=1}^R b_n B_2(0)=R/12 .
$$
Sum the local bounds and use $\sum b_n\widehat h(nX)\ll R^3 H/r$. Since the total logarithmic weight is $H+O(1)$, the first mass in (4) is $O(R^2H/r+H/R+1)$; take $R\asymp r^{1/3}$. For the second bound choose one archimedean embedding and an integer $1\le m\le 20R$ with $\|m x_w(X)\|\le1/(20R)$ by pigeonhole. Apply the same estimate to $mX$. At that embedding $B_2(n m x_w)$ is bounded below by a positive absolute constant throughout the sum. This gives $\log^+|J|_\infty\ll_{[F:\mathbf Q]} R^4H/r+H/R+1$; take $R\asymp r^{1/5}$. Exactly the same choice of $m$ at one fixed finite place over any given pole gives $(-v_qJ)\log q\ll_{[F:\mathbf Q]} Hr^{-1/5}$ separately at each pole, since its local weight is at least $1/[F:\mathbf Q]$. The harmless constants are absorbed since a true pole has order divisible by $p$ and $r\ll\sqrt p$. The nontorsion hypothesis ensures no local term is evaluated at zero.

## 2. Four triangular characteristics and their annular coordinates

Fix a place over a true pole $q$, and work over the completed algebraic closure. Recall the three vertices $A_0,B_0,C_0$ of the stable graph. The two $A_0B_0$ edges have equal length one, the two $A_0C_0$ edges have lengths $l_1,l_2$, and $B_0C_0$ has length $n$, all in units of $(-v_qJ)/p$. These lengths are positive integers by the parity in the stable graph theorem. Use its facial cycle basis $e_0,e_1,e_2,e_3$ with sum zero, where $e_0,e_3$ are the two double circuits and $e_1,e_2$ are the triangles. Each triangle omits one edge of each double pair. The sum of their two omitted midpoints is an effective tropical theta characteristic. Indeed tent functions on these two edges give the equivalence of twice this sum with the canonical divisor $2A_0+B_0+C_0$.

This effective representative is unique. Removing the two midpoints leaves a connected graph. If adding the divisor of a nonconstant piecewise linear function with integral slopes preserved effectiveness, a maximum locus could have boundary only at the two midpoints and at most one outgoing decreasing slope at each. Connectedness of their complement forces the maximum locus either to contain that complement or to be supported on the midpoints. The first possibility forces constancy, and in the second one the two outgoing slopes at an isolated maximum contradict the single chip there. Thus the four triangles give four distinct characteristics. By [Jensen–Len, *Tropicalization of theta characteristics, double covers, and Prym varieties* (2018), Theorem 1.1(3)](https://www.ms.uky.edu/~dhje223/Published_Papers/Jensen_Len_Selecta_accepted_version.pdf) each has four odd algebraic theta characteristics above it. Consequently **16 bitangents** have contacts retracting one each to the omitted midpoints. Retraction respects divisor classes by [Baker–Rabinoff, *The skeleton of the Jacobian, the Jacobian of the skeleton, and lifting meromorphic functions from tropical to algebraic curves* (2013 preprint), Theorems 1.1 and 1.3 and §3.3](https://arxiv.org/pdf/1308.3864). All these lines are ordinary, as the two midpoints are distinct.

We detail the Abel–Jacobi unit calculations used below. Lift the Abel–Jacobi map to the uniformizing torus on the star of $A_0$ including the four open annuli and excluding the opposite endpoints. This is possible since the star retracts to a tree and torus uniformization is a topological covering with discrete period lattice. Write $R_h(P,P')$ for the ratio, at points of this star, of the lifted character for an integral cycle $h$. Its valuation is given by integrating the cycle on the path in the star, by the Abel–Jacobi compatibility just cited. Changing the initial lift has no effect on ratios. We use the following two elementary consequences.

* At two points on the same annulus retracting to the same interior position, the ratio is a unit. Its residue is the ratio of their annular coordinates raised to the signed edge coefficient of $h$, using a consistent orientation. In fact a nowhere-vanishing analytic function with linear valuation on an annulus has one dominating Laurent monomial at each interior radius. Two distinct dominant exponents would give a break in the valuation on one side of that radius. Dividing the two values gives the claimed residue.
* For $h=e_3$, at points interior to the two different $A_0B_0$ edges, the residue of the ratio is a primitive $p$-th root of unity. Indeed normalize the lifted character to have norm one at $A_0$. Its reduction on the rational component has a simple zero and a simple pole at the two $A_0C_0$ attachments and no other orders, by the slope formula. The residual value along either $A_0B_0$ annulus is the value of this rational function at the attachment, since the slope on that annulus is zero. The quotient is the cross-ratio in the stable graph theorem, up to inversion. For the slope calculation see [Baker–Payne–Rabinoff, *On the structure of non-Archimedean analytic curves*, Proposition 2.10 and the proof of Theorem 5.15(3)](https://arxiv.org/pdf/1404.0279). That theorem is stated for algebraic functions. Its assertion (3) for the local analytic units used here follows either by its local proof or by approximation at the type-two point. Indeed the function field is dense in the completed residue field of that point. A rational approximation with error of strictly smaller norm there has the same reduction and, by continuity, the same norm on a neighborhood, hence the same outgoing slopes. To identify the value at a zero-slope attachment, subtract the dominant constant Laurent coefficient on that annulus. The difference has norm strictly less than one in the interior and norm one at the vertex if the original reduction is nonconstant. Its outgoing slope is then positive, by the same rational approximation for the germ, giving the claimed value. In the directions off the skeleton the character is an analytic unit on a disk and has zero slope.

In these statements the opposite simultaneous orientation for Abel–Jacobi inverts the affected ratios and periods and does not change their orders.

Finally a contact difference of one of these 16 lines cannot have order dividing $M$ for sufficiently large $p$. After doubling the path between its two midpoints through $A_0$, its harmonic projection is the projection of an integral chain with boundary $B_0-C_0$, up to sign. The difference of that chain and its projection is the unit electrical current between these vertices, with resistances the edge lengths. This follows from the orthogonal decomposition into cycles and weighted gradients. The fraction of that current going via $A_0$ is
$$
 \frac{2n(l_1+l_2)}{(2n+1)(l_1+l_2)+2l_1l_2}
                 =\frac{2n(l_1+l_2)}{p}.
$$
Here the indirect resistance is $1/2+l_1l_2/(l_1+l_2)$. The denominator equals the determinant of the cycle Gram matrix, by direct expansion in $e_0,e_1,e_3$, and that determinant is $p$ by the stable graph theorem, since $pP^{-1}$ there has determinant $p$. This fraction is strictly between zero and one. Thus the integral chain has projection of denominator divisible by $p$, as can be seen in the direct $B_0C_0$ edge. In particular $2D$ has tropical order divisible by $p$. For a lifted triangular line at least one coordinate of $z$ in (3) is therefore nontorsion. With 13 lines lifting, at least one of them is triangular at any chosen true pole. This proves (2) using (4), without any prior nontorsion theorem.

## 3. The descent action and a torsion test

At a pole, write $h=-v_qJ$. The Tate representation at $q\ne p$, up to its common splitting character $\psi_q$, is upper triangular with diagonal $(\chi_p,1)$. Here $p\mid h$, so the inertia action after removing the common sign is trivial. Thus $K$ is unramified at $q$. A Frobenius in the nonsplit Cartan which has an eigenline is scalar. A Frobenius outside that Cartan has trace zero. Consequently
$$
         q\equiv\varepsilon(\operatorname{Frob}_q)\pmod p,
         \qquad q\ge 2p-1 .
$$
In particular for sufficiently large $p$ we have $q>4M$ and $p>4M$.

Fix a place $w$ of $F$ above this pole and let $\sigma$ denote a local Galois element, acting on the global points by restriction to $F$. The stable graph theorem gives $\tau|_{G_{\mathbf Q_q}}=\psi_q$. Thus the first two factors $E^\tau$ of the **twisted** product are split Tate curves over $\mathbf Q_q$ itself. The last factor $E^{\tau\varepsilon}$ is also split when $q$ splits in $K$. On any of these split factors the Tate parameter of $\sigma z_i$ is obtained by Galois action without inversion. In particular
$$
     X_i=z_i-\sigma z_i,\qquad
     x_w(X_1)=x_w(X_2)=0,\qquad
     x_w(X_3)=0\quad\text{if }q\text{ splits in }K.                 \tag{5}
$$
The same sign cancellation on the torus characters of the Jacobian leaves precisely the action $(x,y,z)\mapsto(x,y,\varepsilon(\sigma)z)$ in the stable graph coordinates. All vertices are fixed. Thus the $A_0C_0$ edges are fixed individually since $e_3$ is fixed. The $A_0B_0$ edges are interchanged exactly when $\varepsilon(\sigma)=-1$, by the action on $e_0$.

At this place order a triangular line with $U$ on the $A_0B_0$ pair and $V$ on the $A_0C_0$ pair. We may replace the chosen lift by its negative to agree with this ordering. Put $U'=\sigma U$, $V'=\sigma V$ and
$$
   \Delta_U=[U-U'],\qquad \Delta_V=[V-V'],\qquad
   T=\Delta_U+\Delta_V\in(\operatorname{Jac}C)[2].
$$
The last assertion uses that $U+V$ and $U'+V'$ are theta characteristics. We have $D-\sigma D=\Delta_U-\Delta_V$. Write $A_3$ for the image by $\pi^\tau$ of the third elliptic factor. Since $\pi^\tau$ is defined over $\mathbf Q$, it takes the triple of $X_i$ to $2(D-\sigma D)$. Consequently
$$
\begin{aligned}
 X_1,X_2\text{ torsion}&\Longrightarrow [4M]\Delta_V\in A_3,\\
 X_1,X_2,X_3\text{ torsion}&\Longrightarrow
               [4M]\Delta_U=[4M]\Delta_V=0 .                      \tag{6}
\end{aligned}
$$
Indeed $2\Delta_V=T-(D-\sigma D)$ and $2\Delta_U=T+(D-\sigma D)$. These implications use bounded torsion only on the elliptic factors. No uniform torsion bound for Jacobians is assumed.

## 4. Inert poles

Choose $\sigma$ lifting Frobenius. There is a lifted triangular line as soon as 13 lines lift. Its $U,U'$ retract to opposite $A_0B_0$ midpoints, and $V,V'$ retract to the same $A_0C_0$ midpoint. Write $R_U,R_V$ for the torus points defined by the ratios of §2 for the two pairs. The path from one $A_0B_0$ midpoint through $A_0$ to the other has integral against every cycle equal to that of half the oriented double circuit. Thus
$$
     \operatorname{val}R_U=\pm\tfrac12\operatorname{val}\pi_{e_0},
                    \qquad \operatorname{val}R_V=0.
$$
Here $\pi_f$ denotes a period, not an isogeny. Since $2T=0$ and the period lattice injects under valuation,
$$
                    (R_U R_V)^2=\pi_{e_0}^{\pm1}.
$$
Let $\xi$ be the residue of $\mathcal Q(e_0,e_3)=e_3(\pi_{e_0})$, of order $p$. The cross-ratio calculation of the stable graph theorem and §2 give $\overline{e_3(R_U)}=\xi^{\pm1}$, using the same two pairs of attachments. Hence
$$
                  \overline{e_3(R_V)}^2=\xi^{\pm 1\pm 2}.         \tag{7}
$$
For any choices of signs this has order $p$.

We show that $[m]\Delta_V\notin A_3$ for every integer $m$ prime to $p$. Use the original coordinates before binary reduction, in which the two-gluing is removed by
$$
   (P_1,P_2,P_3)\longmapsto(P_1,P_2+P_3,P_2-P_3).
$$
The odd graph quotient has no toric kernel. Thus $A_3$ is the image of $(1,a_0,a_0^{-1})$ in the quotient torus, and its valuation direction is that of $\pi_{e_0}$. If $[m]\Delta_V\in A_3$, then
$$
        R_V^m=(1,a_0,a_0^{-1})\pi_{j e_0}\quad(j\in\mathbf Z).    \tag{8}
$$
In fact $R_V$ has zero valuation, the map on the real span of the period lattice is nonsingular under valuation and $e_0$ is primitive. All characters with third entry $z=0$ in the $(x,y,z)$ notation are trivial on $(1,a_0,a_0^{-1})$.

One of the two facial triangles $e_i$, $i=1,2$, avoids the $A_0C_0$ edge containing $V,V'$. Put $f=2e_i+e_0=(2v_i,0)$ in these same coordinates. Its coefficient at that edge is zero, so $\overline{f(R_V)}=1$ by the annular ratio calculation of §2. But $f(\pi_{e_0})$ has order $p$. Indeed write $v_i=(x_i,y_i)$ in the stable graph theorem's original binary coordinates. In post-two torus coordinates $f=(2x_i,y_i,y_i)$, and the formula for $\pi_{e_0}$ in §2 of that theorem gives
$$
                f(\pi_{e_0})=\zeta_p^{2y_i/\gamma},
$$
where $\gamma\ne0$ is the lower left entry of the graph operator in the Tate basis. As in that theorem $B(v_i)\equiv a y_i^2\bmod p$ and $0<B(v_i)\le r+t<p$, so $p\nmid y_i$. Reduction preserves order $p$. Applying $f$ in (8) forces $p\mid j$. Applying $e_3$, which also has $z=0$, now contradicts (7).

In particular (6) cannot hold with both $X_1,X_2$ torsion. Thus one of the first two is genuinely nontorsion and has zero normalized Tate valuation by (5).

## 5. Split poles with nontrivial binary action

Suppose $q$ splits in $K$ but does not split completely in $L$. Choose $\sigma$ acting nontrivially on $E[2]$, allowing an inertia element when $q$ is ramified in $L$. Over $\mathbf Q_q$ the intermediate variety after the two-gluing is a cube of the same twist $E^\tau$, since the twisting character $\varepsilon$ is locally trivial. The remaining quotient is odd and therefore preserves two-torsion. The scalar twists act trivially on two-torsion. Hence the action of $\sigma$ on $(\operatorname{Jac}C)[2]$ is three diagonal copies of its action on $E[2]$. In particular $\operatorname{rank}(\sigma-1)\ge3$. On the affine torsor of theta characteristics this gives at most $2^3=8$ fixed points, since any nonempty fixed locus is a translate of the fixed vector space. This already gives a moved lifted triangular line when at least 21 lines lift.

Here is a refinement proving that **none** of the 16 triangular lines is fixed by $\sigma$. Write $W$ for the kernel of specialization on Jacobian two-torsion. This is the toric subgroup $\mu_2^3$, since a representative of tropical valuation zero can be chosen to have valuation exactly zero, and then its square is a period of valuation zero. The decomposition group acts trivially on it because the torus is split. Hence $W=\ker(\sigma-1)$ by the preceding rank bound. In particular all fixed algebraic theta characteristics, if any, specialize to one tropical characteristic.

Consider on this two-torsion space the auxiliary involution $S$ swapping the last two factors of the intermediate cube, transported by the odd quotient. It commutes with $\sigma$ and preserves the Weil pairing for the principal polarization. Indeed the pullback matrix $P$ of the stable graph theorem is invariant under that swap, since it corresponds before the two-gluing to changing the third sign. The swap preserves $W$. Although we do not require $S$ to act on the Jacobian as an algebraic automorphism, it acts on its theta characteristics by the usual identification with quadratic refinements of the Weil pairing, preserving parity and acting affinely with linear part $S$. In detail the refinement associated to $N$ is $x\mapsto h^0(N+x)+h^0(N)\bmod 2$. Translation by a two-torsion point adds the corresponding Weil linear form. Parity is determined by the Arf invariant, and the construction is Galois equivariant. See [Jensen–Len, §2.1 and §4](https://www.ms.uky.edu/~dhje223/Published_Papers/Jensen_Len_Selecta_accepted_version.pdf).

Consequently $S$ induces an affine map on tropical theta characteristics, the quotient by $W$. On tropical two-torsion its linear part agrees with the graph involution $\iota$ interchanging just the $A_0B_0$ pair. To see this, the swap on real valuation coordinates sends $e_0$ to $-e_0$ and fixes the plane orthogonal to $e_0$ under the period identification, since $P$ commutes with the swap. Equivalently on characters it sends $(x,y,z)$ to $(x,y,-z)$. It preserves the valuation lattice $hP^{-1}\mathbf Z^3$, so the action on the tropical classes of the intermediate cube is precisely this reflection. Those classes surject on tropical two-torsion since the final quotient has odd degree. On the graph $\iota$ likewise negates the double circuit $e_0$ and fixes its orthogonal complement, because the two edges have equal lengths. Thus the linear actions agree. Both affine maps fix the unique noneffective tropical theta characteristic, for $S$ because its fibre is the unique all-even fibre by Jensen–Len. Hence they agree on the entire torsor.

Any unique specialization class of $\sigma$-fixed theta characteristics must be $S$-invariant by commutativity. Yet $\iota$ changes the omitted $A_0B_0$ midpoint of every triangular characteristic. By uniqueness of its effective representative, no such characteristic is invariant. This proves the refinement. With 13 lifts, choose a lifted triangular line, which is necessarily moved.

All edges are now fixed, so both $R_U,R_V$ have zero valuation. Suppose all three $X_i$ were torsion. By (6) both torus points would be killed by $4M$, since a period of zero valuation is the identity. Likewise $(R_U R_V)^2=1$. On the edge of $U,U'$ the coefficient of $e_0$ is $\pm1$ and that of $e_3$ is zero. On the edge of $V,V'$ the reverse holds. By applying $e_0$ and $e_3$ to $(R_U R_V)^2$ and reducing, both annular coordinate ratios have square one in the residue field. Therefore the residues of every character at $R_U$ and $R_V$ have square one. Since $q>4M$, reduction is injective on $\mu_{4M}$. Hence already $R_U^2=R_V^2=1$. This forces $2U\sim2U'$ and $2V\sim2V'$ on the algebraic curve. A smooth plane quartic has no degree-two pencil, so $U=U'$ and $V=V'$, contradicting the choice of the moved theta characteristic. Thus at least one $X_i$ is nontorsion, and here (5) applies to all three.

At every place $w$ over each pole counted in (1), one member of the bounded list of differences, up to sign, is therefore nontorsion with $x_w=0$. Sum (4) over only its nontorsion members, using $\sum_{w\mid q}d_w=1$. This proves (1). At a completely split pole $q\equiv1\bmod p$ was proved in §3. Local triviality on $E[2]$ means the Tate parameter has a square root in $\mathbf Q_q$, so $2\mid h$ and $2p\mid h$. Finally $H=\log^+|J|_\infty+\sum_{v_qJ<0}h\log q$, which gives the asserted concentration using (2).

The argument leaves open the case where poles split completely in both fields and carry essentially all of $H$. It imposes a necessary condition on simultaneous lifting and gives no absolute upper bound for $p$ on its own.
