# Sharp rigid registration for the two mirror-sphere motions

**Proved.** On either mirror sphere, there are pointwise tests under which the exact material discrepancy after minimizing over the full Euclidean group is obtained by one axial rotation. At a quarter turn one can dispense with that last optimization. A maximum can occur away from the waist. In particular both the radius change and the height change at a pair of mirror meridians can be charged together, with no loss from an unknown tilt or orientation reversal.

The tests concern the angular movement of a single embedding. They do not detect motion of the unmarked image. They also give lower bounds for perturbed families by uniform comparison.

## The quarter turn

Use cylindrical material labels $(s,\theta)$ increasing from south to north, including poles at the endpoints, and let $X$ be a $C^2$ embedding with vertical coordinate mirrors at material angles $0,\pi/2$. Assume
$$
          X(\epsilon s,\theta+\pi/2)=B X(s,\theta),\qquad
                    B(x,y,z)=(-y,x,-z)                                 \tag{1}
$$
with $\epsilon=-1$. This includes the symmetry in the [alternating-height resonance](R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md). The poles are $(0,0,\pm H)$ with $H>0$ in suitable coordinates. Put
$$
       P=X(s,\theta),\qquad Q=R_{-\pi/2}X(s,\theta+\pi/2)
$$
where $R$ denotes ordinary rotation about the vertical axis. We also allow the [planar waist case](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md), which has only the two vertical reflections and the horizontal reflection, the latter acting by $s\mapsto-s$. We indicate the relevant averaging difference below. Write
$$
 \Delta=\min_{O\in O(3),\,t\in\mathbb R^3}
                       \max_{s,\theta}|Q-OP-t|,\qquad
 h=P_xQ_x+P_yQ_y,\quad c=P_z Q_z,\qquad d=|P-Q|.
$$
The fixed counterrotation in the definition of $Q$ does not change $\Delta$.

* In the alternating case, any one pair with $h,c\ge0$ gives $\Delta\ge d$.
* For the alternating case with $c<0$, the same conclusion holds if
$$
                   h+2c\ge0,\qquad 4H^2h\ge(h-2c)d^2.                    \tag{2}
$$
* In the planar waist case every pair gives $\Delta\ge d$ in coordinates with the corresponding physical octants in the same order as the material octants.

Consequently $\Delta=\max d$ if a maximizing pair meets one of the stated tests. In particular one only needs to compute a maximum of directly registered distances in the planar waist case.

To prove this, each vertical reflection acts simultaneously on $P,Q$. For $Q$ the two reflections are interchanged by $\theta\mapsto\theta+\pi/2$ and interchanged back by the counterrotation. In the alternating case (1) also acts simultaneously on both. Averaging the squared error over the finite group thus gives
$$
           |P|^2+|Q|^2-h(O_{11}+O_{22})-2c O_{33}+|t|^2                 \tag{3}
$$
since the vertical mirrors kill off-diagonal products, $B$ averages the first two diagonal products and the group fixes no nonzero vector. The conclusion for $h,c\ge0$ follows. To treat $c<0$ let $v=O_{33}$ and $\iota=\det O$. Then
$$
       (O_{11}+O_{22})^2+(O_{21}-O_{12})^2=(1+\iota v)^2 .
$$
Indeed the upper-left block has squared Frobenius norm $1+v^2$ and determinant $\iota v$. For $\iota=1$ (3) is at least $d^2+(h+2c)(1-v)$. For $\iota=-1$ it is at least
$$
                   d^2+2h-(h-2c)(1-v).
$$
The mean square at the two poles is at least $2H^2(1-v)$. If that is less than $d^2$, (2) bounds the displayed expression below by $d^2$. This proves both alternating-case tests, allowing all translations.

For the planar waist case average over the three commuting sign reflections. The expression is now $|P|^2+|Q|^2-2\sum_i O_{ii}P_iQ_i+|t|^2$. All products are nonnegative. Indeed by embedding a physical reflection plane cuts out exactly the fixed material set. The complementary octants therefore have consistent signs, with the vertical axes ordered as stated. The result follows since $O_{ii}\le1$.

At the alternating waist one symmetric example has $P=(a,0,A)$, $Q=(a,0,-A)$. Thus $a^2\ge2A^2$ and $H^2\ge A^2(1+2A^2/a^2)$ suffice to charge the full $2|A|$. At a general pair of opposed axial marks on a common latitude, $(a,0,z_1)$ and $(0,b,z_2)$ with $a,b>0$ before the counterrotation, the contribution is at least $\sqrt{(a-b)^2+(z_1-z_2)^2}$ as soon as $z_1z_2\ge0$.

## Any shift on the alternating sphere

Now let $Q=R_{-\omega}X(s,\theta+\omega)$ for any fixed $\omega$. Define
$$
 \begin{gathered}
  D_{\rm ax}=\min_\alpha \max_{s,\theta}|Q-R_\alpha P|,\qquad
  D_{\rm full}=\min_{O,t}\max_{s,\theta}|Q-OP-t|,\\
  E_*^2=\min_{s,\theta}
    \big(|P_{\rm hor}|^2+|Q_{\rm hor}|^2+(P_z+Q_z)^2\big),\qquad
  I_*=\text{inradius of the bounded region of }X .
 \end{gathered}
$$
Then
$$
             D_{\rm full}\ge\min(D_{\rm ax},E_*,I_*).                    \tag{4}
$$
In particular $D_{\rm full}=D_{\rm ax}$ if $D_{\rm ax}\le\min(E_*,I_*)$. Neither auxiliary threshold vanishes. For $E_*$, any zero would require an axial point; such points are fixed by the half turn and hence are the poles. At the poles $P_z+Q_z=\pm2H$.

First an improper rigid motion has maximum error at least $I_*$. Otherwise take an interior point whose distance from $Q(M)$ is larger than the error and use straight segments between corresponding points. The degree about this interior point is preserved by that homotopy. It equals one for $Q$ in the outward orientation, since angular shift and the counterrotation preserve orientation. For the improperly moved $P$ the degree is either zero or minus one according as that point is exterior or interior. This is impossible. This uses the boundary degree formula for a $C^2$ embedded sphere.

It remains to treat $\det O=1$. Although the two vertical mirrors need not now act simultaneously on $P,Q$, (1) still does. Average the squared error over the four powers of $B$. The linear operator $\frac14\sum B^{-k} O B^k$ has zero off-block entries, vertical factor $v$ and horizontal block
$$
          \frac12\begin{pmatrix}
          O_{11}+O_{22} & O_{12}-O_{21}\\
          O_{21}-O_{12} & O_{11}+O_{22}
          \end{pmatrix}.
$$
By the identity above this is $(1+v)R_\alpha/2$ on the horizontal plane, for a single $\alpha$ independent of the marks. The mean squared error is therefore
$$
     \frac{1+v}{2}|Q-R_\alpha P|^2+
     \frac{1-v}{2}\big(|P_{\rm hor}|^2+|Q_{\rm hor}|^2+(P_z+Q_z)^2\big)
      +|t|^2 .
$$
Taking the mark where the first error is largest proves (4).

For example, to certify a lower bound $d_*\le\min(E_*,I_*)$ at any chosen time, it suffices to find marks whose allowed axial angle intervals for strict error below $d_*$ have empty intersection. In complex horizontal coordinates let $p=P_x+iP_y$ and $q=Q_x+iQ_y$. Each allowed set is exactly
$$
        2\operatorname{Re}(e^{i\alpha}p\bar q)>
                         |p|^2+|q|^2+(P_z-Q_z)^2-d_*^2 .
$$
It is an open arc, the whole circle or empty, with the limiting case of the circle minus a point included. This eliminates the other five continuous registration variables for that test.

Finally for any pair of changed maps $\tilde P,\tilde Q$ the full registered distance differs from the original by at most $\|\tilde P-P\|_\infty+\|\tilde Q-Q\|_\infty$, directly by the triangle inequality in both directions. This last assertion does not require the changes to preserve any reflection.
