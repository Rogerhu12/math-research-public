# Augmentation of the ordinary Tate--Shafarevich group on the exceptional plane after multiplication by p

**已证明（原例外平面的加强选择下）。** Take exactly the exceptional plane $V/K$, the neutral cyclic field $C$, and the actual elliptic curve of [the special-pencil calculation](R1084-the-original-heegner-orbit-on-the-special-plane-pencil.md). For $\Gamma=\operatorname{Gal}(V/K)$ and its integral augmentation ideal $I_\Gamma$, one has
$$p I_\Gamma\,\Sha(E/V)[p^\infty]=0.$$
In particular every $p$-multiple in the whole ordinary group is $\Gamma$-fixed. This statement retains divisible classes. It uses the genuine norm image on the negative part over $C$.

## The genuine cyclic images

For a nonneutral cyclic subfield $C'$ of this plane, put $A'=\ker(N:\operatorname{Res}_{C'/K}E\to E)$, $B'=\operatorname{Res}_{C'/K}E$, $i':A'\to B'$, and $\psi'=t'-1:B'\to A'$. The faithful Sha is killed by $t'-1$ by the true first-order index theorem. Under the dual transfer $\psi'^\vee$ its entire dual Sha lands in the divisible part of $\Sha(B')$: after the integral identification $A'^\vee\simeq A'$ using $t'^{-1}-1$, this is the diagonal elliptic restriction on the residual protected classes. The point $Z$ maps to zero in WC, one positive direction is the actual point line on the twist, and both positive protected WC classes of the base are divisible. Cassels--Tate functoriality and the perfect finite faithful pairing now give $\psi'_*(\Sha(B')[p^\infty])=0$. In particular $(t'-1)\Sha(E/C')[p^\infty]=0$. The same conclusion for the augmentation ideal follows for every nonneutral subfield in this exceptional plane.

For the neutral subfield return to the notation $A,B,i,\psi$, with $x=t-1$. On $\Sha(E/C)$ the image of $x$ is exactly the span of the two restricted $X_i$, by [the strict-pair calculation](R1084-neutral-cyclic-strict-negative-pair-and-exceptional-relative-kernel.md). One has $x^2=0$. Thus $x$ reverses conjugation signs on its image: $t^{-1}-1=-t^{-1}x$ acts there as $-x$. Its image consists of positive classes and hence its application to any positive input is zero. The map $i$ from $\pi\Sha(A)$ into this positive plane is injective because the two true protected positive restrictions are independent over $C$.

For any $Y\in\Sha(E/C)^-[p^\infty]$ the pairings $\langle Y,b_i\rangle_C$ determine $xY$ linearly. Indeed write $b_i=i_*a_i$ using genuine faithful upper lifts. Then
$$\langle Y,b_i\rangle_C=\langle i^\vee_*Y,a_i\rangle_{A^\vee,A},\qquad
 \phi i^\vee_*Y=-t^{-1}\psi_*Y,$$
where the integral $\phi:A^\vee\to A$ is $t^{-1}-1$. The element $\psi_*Y$ is in $\pi\Sha(A)$. Pairing with the two $a_i$ modulo $\pi$ is perfect on the corresponding dual $\pi$-kernel and $i$ is injective on $\pi\Sha(A)$. Therefore the kernel of the map $Y\mapsto xY$ is exactly the orthogonal complement of the negative faithful plane. On that plane $x$ is an isomorphism to the restricted protected positive plane. Since the negative norm image is $b_a^\perp$, where $b_a$ generates the unique capitulating negative line, its image by $x$ is exactly $k\operatorname{res}_C X_a$. Here $X_a$ is the shared line that capitulates in $V/K$. This step uses the actual nondegenerate alternating plane and the independently computed relative restriction kernel; a restriction-corestriction identity alone would not determine the line.

## Sum over all hyperplanes

For $\Theta\in\Sha(E/V)[p^\infty]$ and a cyclic subfield $C'$ let $H'=\operatorname{Gal}(V/C')$. Acting on $\Theta$, the group-ring norm $N_{H'}$ equals restriction of ordinary corestriction. For $C'\ne C$, it is killed by $I_\Gamma$ by the nonneutral calculation. For $C'=C$, the positive part of the corestriction is killed by $x$, and the negative part is a genuine negative norm, so its $x$-image lies in $k\operatorname{res}_C X_a$. This dies under restriction to $V$. Thus $I_\Gamma N_{H'}\Theta=0$ for every $H'$. Finally
$$\sum_{|H'|=p}N_{H'}=p+N_\Gamma$$
in the integral group ring of the rank-two elementary abelian group: each nonidentity element lies in just one of its lines, and the identity occurs $p+1$ times. Since $I_\Gamma N_\Gamma=0$, the asserted integral annihilation follows. No choice of a norm preimage under multiplication by $p$ enters this argument.
