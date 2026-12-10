# Two consecutive physical cosines in the full radial meridian

Add the normalized physical cosines of indices 9103 and 9104 to the true
R607 operator. Their physical frequencies are 27309 and 27312, and
their two radial amplitudes range independently over the full material
$H^1$ interval. The coupled pair has a gap of at least $10^{-7}$ in
the flat field norm. With the original 355 cosines, both full polar
maps, the physical columns, two gauges and the phase differential, the
resulting 357-cosine compression is invertible. Under the original
Gauss forcing the pair has joint material norm below $5.25\,10^{-41}$.
On every one of the 4119 material cells, through both closed ends, the
change in each of the eight held physical slots on
$|\operatorname{Im}\theta|\le .0009$ is below $2.80\,10^{-15}$.

## The signed two-mode tensor

Use the original 9659 cubic-clock banks and their 13776 common cells
with the actual R607 geometry from the single-mode comparison. Append
the literal index-one signed native cubic for each of $D,S,G$, with
the same twelve time coefficients per slab as in the original archive.
The extended 29-binary64 table has SHA-256
$\mathtt{4f451b576965e06ee222df1d5fe6c3dd36e201ddcf6867aeddaffdc493ef5645}$.
For $n=3j,\ N=n+3,\ v=(v_j,v_{j+1})^t$, the weak positive-radial
orientation gives the following signed derivative, mixed and value
principal matrices:
$$
 A=\begin{pmatrix}-D_0&-D_1\\-D_1&-D_0\end{pmatrix},\quad
 B=\begin{pmatrix}0&NS_1\\-nS_1&0\end{pmatrix},\quad
 C=-\begin{pmatrix}n^2G_0&nNG_1\\nNG_1&N^2G_0\end{pmatrix}.
$$
The mixed term is $2v'^t Bv$. In the native convention each nonzero
cosine/sine coefficient has physical amplitude twice its stored value.
The signs in $B$ follow from the opposite difference-frequency signs
in $\sin(n\theta)\cos(N\theta)$ and its reverse; the sign of the
weak mixed bank entry is minus the old $S$. These terms persist at
arbitrarily high indices for two consecutive modes.

The original single-mode source already charges each actual minus
reference coefficient in physical uniform norm. This charge also
bounds its full multiplication form on this two-dimensional angular
subspace, by the two physical $L^2$ norms. Charge one additional
elevenfold header for the explicitly admitted native difference
coefficient, keeping the original mean header. The true sum-frequency
coefficients are below $100\exp[-.015(2j)]$ per slot by the actual
physical contour. The explicit $10^{-16}$ slack covers the native
discarded Fourier tail and these terms. Bound the whole true potential
in either sign and include the entire mass plus derivative shift
$c=10^{-7}$. The variable time cubics are enclosed on their complete
intervals by midpoint evaluation and the uniform cubic derivative
bound. Where intervals of width below $10^{-11}$ join, their hull
includes both traces and their lengths add. Young's inequality charges
any mixed coefficient uncertainty to both the radial derivative and the
angular derivative quadratic forms. All error terms for the original
metric, pulse and typed Gauss correction are retained.

In the two exterior portions consisting of common intervals wholly to
the left of 4.60 or right of 6.40, the reader verifies pointwise
$a>0,\ g>0,\ ag>|S_1|^2+10^{-10}$. Here $a$ is the lower radial
eigenvalue after charging both time cubics and true errors. The
angular lower eigenvalue $g$ acts on $(nv_1,Nv_2)$, after paying
the complete scalar potential and mass shift divided by $n^2$.
Thus both *entire* exterior forms in the negative shift are
nonnegative, including the true two-frequency polar maps. Indeed each
full polar map is within its R596/R608 complete trace error below
.000090/.000017 of the positive multipliers .225620999/.143429934
times $|D_\theta|$. On this two-mode space the lower bound is positive
including its off-diagonal polar errors. Impose free endpoints on the
remaining continuous interval for the lower comparison. For the
upper comparison take its zero-end space extended by zero into both
exteriors. These two variational inequalities refer to the original
full two-cut problem, independently of how rapidly either solution
decays at the artificial cuts.

## Continuous elimination on a subinterval

Let $h$ be a subinterval length and take $A,B,C$ after the full
one-sided comparison above. Write $b=hB,\ c_0=h^2C,\ s=b^t-b$.
The linear endpoint interpolant has midpoint $m$ and increment $d$;
write $z$ for its whole zero-end complement. Multiplying the local
energy by $h$, its linear blocks in $(m,d)$ are $c_0,b^t,A+c_0/12$.
Under the positive comparison $A$ the exact squared dual norm of the
linear-to-zero-end load, in these units, has blocks
$$
 {\cal R}_{mm}=c_0A^{-1}c_0/12,\qquad
 {\cal R}_{md}=c_0A^{-1}s/12,\qquad
 {\cal R}_{dd}=s^tA^{-1}s/12+c_0A^{-1}c_0/720 .
$$
Indeed the two affine force coefficients before the change of units are
$C m+(B^t-B)d/h,\ Cd/2$, with the second coefficient multiplying
$2x/h-1$. Their Dirichlet inverse integrals are $h^3/12,\ h^3/180$;
the cross integral vanishes by reflection. Poincaré gives
$1-\eta$ and $1+\eta$ relative bounds on the complete zero-end form
where
$$
 \eta=\{2\|b\|/3.14+\|c_0\|/3.14^2\}/\lambda_{\min}(A).
$$
For the mixed matrix here its Euclidean operator norm is exactly
$N|S_1|$, also its maximum row sum. For symmetric matrices the row
sum norm majorizes the Euclidean operator norm. Each $\eta<.012129$
on the reported pair. The lower condensation subtracts
${\cal R}/(1-\eta)$, and the upper subtracts ${\cal R}/(1+\eta)$.
The omitted zero-end spaces contribute no negative inertia.

Transform these matrices back to the two physical endpoint heights
and divide by $h$. The code accumulates signed block pivots
$P_i=D_i-O_{i-1}^tP_{i-1}^{-1}O_{i-1}$ in the physical order. A
negative determinant counts one, and a positive determinant counts
two exactly when the trace is negative. The 63-bit-significand
arithmetic runs without fast math. For the local block entries the
signed diagonal padding
$$
10^{-13}(1+\|A\|/\lambda_{\min} A)
[1+\|A\|+\|b\|+\|c_0\|+\|c_0A^{-1}c_0\|
+(\|c_0\|+\|s\|)^2\|A^{-1}\|]/(1-\eta)
$$
bounds each row sum of all local formation errors before division by
$h$. For instance there are fewer than 100 elementary operations
along an entry path, the inverse of $A$ has determinant
$(a_0-|a_1|)(a_0+|a_1|)$, and the relative determinant charge is
bounded by $4u\|A\|/\lambda_{\min}(A)$, $u\le2^{-63}$.
For assembled pivot inverses a lower bound $10^{-15}\|P\|_\infty^2$
on the determinant magnitude is required. The actual minimum relative
determinant on this pair exceeds $1.2\,10^{-5}$. Computing the four
inverse entries by the explicit $2\times2$ formula costs at most
$8u(1+\|P\|\|P^{-1}\|)\|P^{-1}\|$, and multiplying the two explicit
off-diagonals and adding the endpoint diagonal uses fewer than 20
further $u$'s times the corresponding row-sum products. The signed
$10^{-16}(1+\|P\|\|P^{-1}\|)(1+\|O\|\|O^t\|\|P^{-1}\|)$ plus
$2\,10^{-16}(1+\|D_i\|)$ covers these operations. Regarding the
accepted pivot and off-diagonal as literal matrices gives an exact
block factorization with the needed one-sided diagonal perturbations;
no independence of roundoff errors at different cells is assumed.

| Pair of indices | Subintervals per side | Lower negative count | Upper negative count |
|---|---:|---:|---:|
| 9103, 9104 | 1143690 | 13663 | 13663 |

This is the complete $H^1$-space gap. The physical leading $A$ is
positive, hence the finite-angle radial pencil is positive elliptic
modulo a compact operator in its energy representation. The equal
ordered counts separate zero from the spectrum of the actual pair at
both shifts. For comparison the sampled pairs starting at 9000, 9001
and 12501 still had unequal counts after a mesh multiplier of 150.
They supply no positive gap certificate by that test.

## The original coupling and actual strong change

Use the previously certified $1.014^{|k|}$ physical cap estimates,
the .005 contour estimates in the body, and both complete phase legs.
The sum of the old-to-new coupling prices is below
$2.965\,10^{-39}$. If $H$ is the joint norm of the two radial
fields, their sum costs at most $1.415 H$. Their action back into the
original meridian and compact coordinates therefore costs at most
$1.415(6.353\,10^9)H,\ 1.415(1.826\,10^{11})H$, respectively. With
the joint $10^7$ inverse, the corresponding Schur feedback is below
$7.927\,10^{-21}$. Use the original $X_0+Q_0<1.77\,10^{-9}$;
the direct high load is bounded by the sum of $4e^{-.015j}$ over
the two cosines. This proves $H<5.25\,10^{-41}$ and the held-field
difference $E<5.206\,10^{-31}$. The summed strong body forcing on
the whole enlarged field difference is below $2.254\,10^{-28}$.

The actual strong estimate separates angular evaluation *after*
applying the energy and radial equation. Apply the original transport
and Codazzi recovery with $N=27312$, $p_E=27000,p_S=.00014$.
The true free angular traces for value, first and second angular
derivative have $L^2_\theta$ costs $1.26,166,4600000$ per unit
energy. Each low Fourier projection of the six material partials can
be evaluated first on the real circle (cost 27), and then on .0009
(cost 32). Each real material-partial *change* is below $10^{-13}$.
The preexisting low solution has each physical slot below .002.
Consequently the total new low part still has every material partial
below $.01$, since $.002(1.726^2+1.003\cdot1.726)+10^{-13}<.01$.
The two metric coordinates and the auxiliary coordinate remain below
one as well. The .004 strong source comparison for the previous
single-mode theorem therefore applies to this new total low part
and its actual coordinates.

Now apply the *two-mode* projected equation to the actual high part.
Its own energy is $H$; the entire independent strong forcing costs
at most $\sum_{j=9103}^{9104}2\,10^6e^{-.012j}<1.442\,10^{-41}$.
Its projected radial multiplier still has the same positive lower
bound, and the same transport and Codazzi estimates apply on all the
original cells. Only this second calculation pays the angular
evaluation norm $2\cosh(.0009N)$ of the pair. Adding the separate
low and high prices gives the following outward bounds on the complete
eight-slot changes:
$$
(2.412\,10^{-29},\ 5.324\,10^{-23},\ 3.273\,10^{-25},\
 2.793\,10^{-15},\ 1.498\,10^{-16},\ 9.396\,10^{-19},\
 5.483\,10^{-21},\ 3.371\,10^{-23}).
$$
All multipliers, root and cap rows and the original source refer to the
same R607 point. The inverse and strong estimates concern the stated
physical projection and the original specified step.

## All five new radial fields together

Combine this genuine two-frequency block with the three already
certified single-frequency blocks $12500,17001,20000$. This gives
**360 tested physical cosines** in a single invertible, phase-bordered
compression. Each additional cosine has its full radial $H^1$ space.
Let the four groups be ordered as the consecutive pair followed by the
three singles. Their inverse prices are $m=(10^7,10^6,10^6,10^6)$.
For two *different* groups use the sum over all index pairs of
$2\,10^9(1.014)^{-|j-k|}+500e^{-.015|j-k|}$. The old polar proof
works unchanged at the new minimum frequency 27309: its trace constant
$1.26^2[1300(.529)60000^2+160(60000)]/27309<2\,10^9$.
The nearest-neighbor coupling *inside* the first group is already
included with its physical signs in the two-component inertia proof.

Write $b_{il}$ for these inter-group sums, $b_{ii}=0$,
$\epsilon_i$ for the old-to-group coupling sum, and
$L=1.415(6.353\,10^9+1.826\,10^{11})$. With
$g_i=\sum_{j\in i}4e^{-.015j}$, the vector $h$ of four group
energies satisfies $h\le f+Ah$ where
$$
 A_{il}=m_i(b_{il}+\epsilon_i L),\qquad
 f_i=m_i(g_i+\epsilon_i\,1.77\,10^{-9}).
$$
The maximum column sum is less than .001561, including the full low
gauge/phase feedback. The same contraction gives an inverse for
arbitrary compatible augmented data by replacing the given right side.
Start at the common bound $\sum_i f_i/(1-\|A\|_1)$ on each coordinate
and substitute forty times. The rational reader rounds upward on a
$10^{-100}$ grid. It obtains the actual four bounds
$$
h_i<(5.248\,10^{-41},\ 6.518\,10^{-46},\
8.676\,10^{-58},\ 1.354\,10^{-60}).
$$
The whole held change is below $5.206\,10^{-31}$.

For the strong estimate, start with the whole projected equation at
$N=60000$. This gives a uniform real $L^2_\theta$ bound $U$
on all six material partials of the difference on each cell. The low
projection again uses angular evaluation norm 32 on .0009, and its
total original-plus-change partials cost less than .01 on the real
circle. Thus the direct high forcing for each group is bounded by
$s_i=\sum_{j\in i}2\,10^6e^{-.012j}$, with all original physical
coordinate increments and the full original Gauss density included.
When two *different high groups* interact in the strong equation,
use on the .004 contour the nondivergence coefficients already proved
for the actual fixed material field: pay the entire three second-order
entries, both Codazzi coefficients, the angular derivative of the type
coefficient, and its value term. Their sum with the two mixed entries
is below 6000. In the normalized cosine/sine convention, product
extraction costs at most two times the contour bound times
$e^{-.012|j-k|}$ for each input/output index pair. Hence
$$
 t_{il}=\sum_{j\in i,k\in l}50000e^{-.012|j-k|}
$$
bounds this strong transfer from the maximum of the six real
$L^2_\theta$ partial norms in group $l$; set $t_{ii}=0$.
This estimate keeps the genuine two-mode subsystem together and uses
the angular decay of the fixed coefficients on every other row.

Set $U_l=U$ initially. At each of eight steps form the full group
source $s_i+\sum_l t_{il}U_l$, and recompute its six real partial
bounds by the transport and Codazzi inequalities with energy $h_i$
and the group's largest physical frequency. Every substitution
therefore preserves an upper bound. Finally evaluate each group's own
partial derivatives on the strip with its own frequencies and add
them to the low projection. The complete changes in the eight
physical slots are bounded, in order, by
$$
(2.439\,10^{-29},\ 5.382\,10^{-23},\ 4.699\,10^{-25},\
 5.834\,10^{-15},\ 3.081\,10^{-16},\ 2.776\,10^{-18},\
 5.544\,10^{-21},\ 4.841\,10^{-23}).
$$
The estimate includes all original polar/control equations on this
projection and both angular continuations through .0009 of the given
Gauss response. No estimate on an untested Fourier component has been
used as an inverse on its complement.


[Preceding estimate](2026-12-10-e68bc6c3-R633-three-more-full-radial-physical-cosines.md).

Sources: [r633_two_consecutive_material_cosines.py](r508_physical_material_integral/r633_two_consecutive_material_cosines.py) · [r633_two_consecutive_material_inertia.cpp](r508_physical_material_integral/r633_two_consecutive_material_inertia.cpp) · [reproduce-five-physical-harmonics.sh](r508_physical_material_integral/reproduce-five-physical-harmonics.sh). Use bash on the linked script with the two ZIPs from [the scalar block](2026-12-10-e68bc6c3-R633-the-additional-physical-radial-cosine.md) in the same order, followed by an output directory. This includes the three scalar tests actually used and the coupled test.
