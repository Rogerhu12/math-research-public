# Opposite normal centers across two successive cylinders with arbitrary ruling directions

Use the [continuously closed annulus](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md). The stronger pair condition
$$
 |(P+Rn_P)-(Q-Rn_Q)|\ge 2R
$$
and its reverse are necessary in a closed extension of reach at least $R$. Indeed open balls of radius $R$ with those centers lie on opposite sides for a consistent choice of normals. The result below covers any two consecutive turns, **including either flat continuation on the outside of the pair**, without a lower cutoff on the distance between material labels. It suffices to prove it for $R=.92$: the difference of squared sides divided by $R$ is
$$
 |P-Q|^2/R+2(P-Q)\cdot(n_P+n_Q)-R|n_P-n_Q|^2 ,
$$
nonincreasing in $R$.

## One plane section

Measure directrix length $l$ from an initial ruling into a cylinder. With the section normal away from its center of curvature, put
$$
 Z=\int_0^l(\cos\theta,-\sin\theta)\,ds,\qquad
 n=(\sin\beta,\cos\beta),\qquad \theta(0)=0,\quad\theta(l)=\beta,\quad 0\le\theta'\le1/R .
$$
The opposite curvature sense just interchanges the two normal choices. For the outer center $Z+Rn=(x,R-h)$,
$$
 (x,2R-h)=2R(\sin\beta,\cos\beta)+\int_0^l(1-R\theta')(\cos\theta,-\sin\theta)\,ds.
$$
The unit direction of the first term has nonnegative scalar product $\sin(\beta-\theta)$ with each excess direction when $\beta\le\pi$. Hence
$$
 x^2+(2R-h)^2\ge4R^2.
$$
This proves the single-cylinder test by starting at the inner-center endpoint, traversing in the required order, and dropping the component parallel to the ruling. It applies also to the entire rolling core with both plates because the planar turn there is monotone with total angle less than $\pi$.

For each individual return turn even $\beta<\pi/4$ since its curved length in section is at most $.71$ and the curvature is below $1.059$. Include any straight continuation. For the translated outer center $0\le h\le x$ because the trajectory has tangent speed factor $1+R\theta'$ at angles at most $\pi/4$. For the inner center $Z-Rn$ the second coordinate is at most $-R$ by the same excess integral starting at $(0,-R)$. For **either** center the first coordinate lies in $[0,2l]$ by the corresponding speed factors.

## The shared flat and the ruling shift

Let $T,V$ be the frame of the gap and $q_i$ the two slopes. Put $p_i=\sqrt{1+q_i^2}$ and $w_i=(T+q_iV)/p_i$. Take labels $v_i$ of magnitude at most $.24$ on the two cylinders. Travel out of the gap backward on the first cylinder and forward on the second. Write $d_i$ for the longitudinal distances from the respective end rulings at fixed $v_i$, with any outer flat extension included. They are nonnegative by ordering of the ruling cuts. Then $l_i=d_i/p_i$ in the directrix direction.

For these width labels the vector between the unshifted end rulings is
$$
 D=(g+q_1v_1-q_2v_2)T+(v_2-v_1)V,\qquad
 g=.24\sqrt{.04^2+(q_1-q_2)^2}+.002 .
$$
The actual difference between the two translated centers projected onto the gap plane is
$$
 D+U_1+U_2,\qquad U_i=p_i l_i T+(x_i-l_i)w_i .
$$
In fact the unrolled displacement is $d_iT$ and only the section component $l_iw_i$ changes, becoming $x_iw_i$. This accounts for the motion along the ruling. Projecting an endpoint onto the end ruling along the section can land **outside** the width interval, so one cannot simply order those projected endpoints.

Choose $a$ of smallest absolute value between $q_1,q_2$ and put $w=(T+aV)/\sqrt{1+a^2}$. Then
$$
 \sqrt{1+a^2}\,D\cdot w\ge g-.24(|q_1-a|+|q_2-a|)>0 .
$$
For $\alpha_i=|\arctan q_i-\arctan a|\le\arctan|q_i|$ one has
$$
 U_i\cdot w=x_i\cos\alpha_i+|q_i|l_i\sin\alpha_i\ge x_i .
$$
Indeed $|q_i|\ge\tan\alpha_i\ge2\tan(\alpha_i/2)$ and $x_i\le2l_i$. No acuteness restriction between the slopes is required.

If both translations give losses $h_i$ in normal separation, the squared distance is bounded below by
$$
 (x_1+x_2)^2+(2R-h_1-h_2)^2
 \ge 4R^2+2x_1x_2+2h_1h_2
$$
using the two section inequalities. If there is a gain on one side and a loss no greater than $2R$ on the other, discard the gain. A larger loss already gives $x_i\ge h_i>2R$. Two gains are immediate. A point in the shared flat against either adjacent turn or its outer flat is covered by the single-cylinder calculation with straight extension. The same proof covers the case of two flats bracketing just one turn.
