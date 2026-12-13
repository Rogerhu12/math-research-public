# The whole angular shift between two diameters on each material parallel

**Proved.** For either mirror shell of the [registration tests](R940-sharp-rigid-registration-of-the-mirror-sphere-and-a-circle-test-at-any-shift.md), take the material shift $\theta\mapsto\theta+\omega$, $0\le\omega\le\pi/2$. Both shells have vertical mirrors at material angles $0,\pi/2$. One has the horizontal mirror, the other has the quarter turn combined with reflection. For any fixed parallel $s$, write $X(s,\theta)=(p,z)$ with $p$ a horizontal complex coordinate. Define the curves
$$
          L_s(\theta)=(|p|,z),\qquad
          U_s(\theta)=(e^{-i\theta}p,z).
$$
On the second curve use three real coordinates. The shift amplitude after minimizing over the entire Euclidean group separately at each time satisfies
$$
        \max_s \operatorname{diam}_{\rm adm} L_s
             \ \le\ \delta_{\rm mat}\ \le\
                          \max_s\operatorname{diam} U_s .               \tag{1}
$$
Here the restricted diameter uses all pairs with $z_1z_2\ge0$. This loses no pairs on the horizontal-mirror shell. On the quarter-turn shell one may also include pairs with $c=z_1z_2<0$ whenever
$$
      h+2c\ge0,\qquad
       4H^2h\ge(h-2c)\big[(|p_1|-|p_2|)^2+(z_1-z_2)^2\big],
          \qquad h=|p_1||p_2|,
$$
where the poles have heights $\pm H$. Even one pair in the lower test specifies an actual time. In particular (1) can be used on variable angular grids along different parallels without angular interpolation or a time grid. Exact statements about the entire continuous upper bound require an enclosure of each full curve, while samples alone suffice to supply individual marked witnesses for an exact embedding.

For the upper bound counterrotate in space by $\omega$. For each pair at angles $\theta,\theta+\omega$ its resulting discrepancy is exactly the distance on $U_s$ between those angles. This proves the upper bound using admissible alignments.

For the lower bound the half turn in space acts by adding $\pi$ to the material angle, so $L_s$ has period $\pi$. For two chosen angles, reduce the unsigned separation modulo $\pi$ to $[0,\pi/2]$, reversing their order if necessary. At the corresponding time there is a mark with initial and terminal $L_s$ values exactly the indicated ones. Write its two space positions as $P,Q$.

On the shell with horizontal mirror the central inversion commutes with every shift, so $-P,-Q$ are a second pair. The half turn also commutes. Averaging over these four pairs eliminates translations in the cross term and removes horizontal-vertical products. For any orthogonal $O$ and translation $b$ this gives
$$
     \max_{\rm marks}|Q-OP-b|^2
         \ \ge\ |P|^2+|Q|^2-2h-2c O_{33}.
$$
Here we used the operator norm bound one for the horizontal block. All marks on the same parallel have heights of the same weak sign by the reflection and injectivity. The right side is at least the desired squared distance.

On the alternating shell average over the powers of the combined quarter turn and reflection, which also commutes with every angular shift. The averaged horizontal block has norm $(1+(\det O)O_{33})/2$ by the matrix identity in the registration tests. The lower bound becomes
$$
                 |P|^2+|Q|^2-h(1+(\det O)O_{33})-2c O_{33}.
$$
Again this proves the claim for $c\ge0$. For $c<0$ write $\ell$ for the distance between the two $L_s$ marks. The proper case gives at least $\ell^2+(h+2c)(1-O_{33})$. The improper case gives at least $\ell^2+2h-(h-2c)(1-O_{33})$. The two poles also force a squared error at least $2H^2(1-O_{33})$, proving the remaining test.

There is a second use of the upper diameter. It is exactly the worst error of the prescribed spatial counterrotation over the whole shift, before optimizing alignment. Indeed $U_s$ too is $\pi$-periodic, so the same choice of time realizes any pair distance on it. No optimum over rigid motions is claimed for this particular alignment except when the two bounds agree.
