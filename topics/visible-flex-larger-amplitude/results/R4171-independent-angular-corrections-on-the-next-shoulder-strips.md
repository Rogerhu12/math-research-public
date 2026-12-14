# R4171. Independent angular corrections on the next shoulder strips

Keep R4159 and the original B reference, with its witness selection fixed. Only the following subset of strips $51,34,31,98,737,781,782$ is modified. We obtain
$$
 .40122<M<.404275<.40669 .
$$
This gives a twenty-first strict decrease on that same reference.

Use [run 49269230875](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230875). Begin on each of the seven strips with R3979, in particular removing R4159's addition on 51. Option zero leaves that strip unchanged from R3979, and option one adds the field of its printed TIP_CHOICE row. The rows and decisions used are

Use option one on all seven strips. The first two integers are strip and $k$. Row 782 gives the zero field.

    51 992 [-0.1884765625, 0, 0, 0, 0, 0, -0.1983642578125, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1.0]
    34 2030 [-0.07379150390625, 0, 0.71148681640625, 0, 0, 0, 0, 0.013427734375, 0, 0, 0, 0, 0.0794677734375, 0, -0.3973388671875, 0, 0, 0, -0.0450439453125, 0, -0.68768310546875, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1.0]
    31 991 [0.7557373046875, 0, 0, 0, 1.0, -0.703857421875, -0.10833740234375, 0, 0, 0, 0, 0, 0.13580322265625, 0, 0, 0, 0, -1.0, 0, 0.2567138671875, 0, 0, 1.0, 0, 0, 0, 0, -0.039306640625, 0, 1.0, 1.0]
    98 1384 [-0.21026611328125, 0.07330322265625, 0.6593017578125, 0, 0, 0, 0.049560546875, 0, -1.0, -1.0, 0, 0.43829345703125, -0.78228759765625, -0.0198974609375, 0, 1.0, 0, 0, -0.2984619140625, 0, 0, 0, 0, 0, 0, 0, 0, 0.4683837890625, 0, 0, 1.0]
    737 808 [0, 0, 0, 0.028564453125, 0, 0, 0, -0.09259033203125, 0, 0, 0, 0, 0, -0.577392578125, 0, -0.18377685546875, 0, 0, -0.2049560546875, -0.05523681640625, 0, 0, 0, -0.11749267578125, 0, 0, 0, -0.18634033203125, 0, 0, -1.0]
    781 1548 [0.3577880859375, 0.09130859375, 0, 0.2098388671875, 0.2052001953125, 0.41790771484375, 0, 0.26251220703125, 0, 0.1427001953125, 0, 0.92999267578125, -0.28814697265625, -0.0960693359375, 0, 0.05206298828125, 0, 0, 0.0487060546875, 0.049072265625, 0, 0, 0, 0.27960205078125, -0.101806640625, -0.0791015625, 0, -0.03656005859375, 0, 0.352783203125, -1.0]
    782 1548 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

For option one take $A,B,d,s$ as in R4159, $\phi=k\pi/4096$ from the second integer in the row, and set
$$
 f_m(z)=\cos^{64}(z)
 \begin{cases}
 \cos(mz),&m\ge0,\\
 \sin(-mz),&m<0,
 \end{cases}
 \qquad w_{m,\pm}=f_m(q-\phi)\pm f_m(-q-\phi).
$$
Use the 31 printed coefficients in consecutive pairs $(a_{mj},b_{mj})$ with $m=0,112,-112,248,-248$ outermost and $j=0,1,2$ innermost, followed by $c$. They are exact dyadic multiples of $1/16384$. Use the following increment before the common time cutoff:
$$
 AB\left(.00265d\sum_{mj}a_{mj}s^j w_{m,+},\
         .00265d\sum_{mj}b_{mj}s^j w_{m,-},\
         .00045\min(1,(d/.01)^2)c w_{0,+}\right).
$$
The fits have no role after these choices. The support, triple zeros and angular parity agree with R4159. In particular the odd sine case includes the reversed sign of the second translate before taking the sum or difference. All $m$ are even, so the angular parity holds at the opposite mirror as well.

The two absolute coefficient sums are at most three separately, and $|c|\le1$. The widths are again between $.0015$ and $.015$. The height estimates are exactly those of R4159. For each velocity component use
$$
 .00265d\cdot6,\qquad .00265\cdot6(3.5+4),\qquad
 .00265d\cdot6\cdot312
$$
as bounds for the value, radial and angular derivative. Combining by quadrature and adding R3979's bounds gives $|V|<.007,\ |DV|<.45$. Hence the same R3522 and R3979 realization works without any new geometric charge.

Use the original R4159 signed test **before** its two arithmetic refinements. Radial degree remains at most 74, and $248+64<320$ in angle. The angular windows require one more sine or cosine of argument bounded by $800$. The phase input error is below $2\cdot10^{-12}$ even after the frequency multiplication. Use $10^{-11}$ in each factor and $10^{-8}$ in its angular derivative, together with R4159's radial allowances. Thus after the displayed scalar and coefficient bounds, the velocity error is below $10^{-10}$ in tensor norm through first order. Indeed the angular factor contributes at most $2\cdot3\cdot.00265\cdot.015\cdot10^{-8}$ in the angular derivative, while the value error in the angular window contributes at most $2\cdot3\cdot.00265(3.5+4)\cdot 3\cdot10^{-11}$ to the radial derivative. The short extra sums over 15 terms fit within the remaining allowance. Its framed Lie cost is below $10^{-6}$ by R4159. Allow another $.000003$ ppb after division as in R4159.

The largest of these seven signed bounds before this last charge is below $.402753$. On strip 781 at indices $(287,157,1672)$ the raw generalized norm of R4083 exceeds $.40164252$. Use $k_0<.00201222,\ d_0<.000160457,\ d<.000000741$. The printed subtraction exceeds $.4013467$. Include this witness with full weight as in R4159 and pay $.000003$ on either side before the $.00012$ realization charge.

For the unchanged strips use the R4159 bound on $58,89,479,721$. On the rest all six R3979 reports give below $.405$ before the reductions of R4159 for untouched regions. Thus the latter cost below $.404055$ before realization. The four retained local tests cost below $.404151+.000003$ before realization. The exterior, disk and two accurate intervals are unchanged.

SHA-256 of the signed report

    7a3c49345b0049a3d4f4107618462f4e5e06804bd600ef666db2190c2b470f54
