# R3273. A continuous accurate interval through the repaired third position

Extend R3261 through $[q,s_3+2^{-51}]$ at $<.01$ ppb on $g'$. Half-distance decreases strictly from $>.95184670560$ at $q$ by $>.00473167$ through $s_3$. Keep R3269 elsewhere, with its 27 positive positions, reach, amplitudes and full $2.217$ ppb bound.

Use R3261 at $j=2$ with the cardinal nodes $m_i/32$ for
$$
 (m_0,\ldots,m_8)=(0,1,5,10,16,22,27,31,32).
$$
Take the first nine-row table laws[0] of run 49127694110 (49127694110), artifact 16688077930. Keep row zero and replace row eight by the repaired R3265 field at $s_3$. Write $\Delta$ for the difference of the repaired and original row eight, rounded componentwise to nearest binary64 with even ties. Add $(m_i/32)\Delta$ to each interior row with separate binary64 rounding on each product and sum. The saved values are taken exactly. ZIP, report, array SHA-256 and SHA-256 of the resulting nine contiguous rows

    f7c77fc28267835919e596e6355c20a113a545a319d614807912dc86db2c6bb0
    834c63fbe9b3db713481c0970780f33e87ecd84da32163908f07a2674f65c4be
    a3b54c271b3b42502a9ca90cebfdaed56cbce80d891bdc86c6a8dcb812bb7487
    668ca82001da2d2d3587b43b50dcacbd19d1fb90b06473b390407f481bd20fbf

Use R3261's tests. The degree-12 rational interpolation has relative derivative error below $4.032\cdot10^{-17}$, enough at multiplier $100100000000$. Both signs pass on all 1278 shoulder and 834 disk cells with margins above $.0000006707$ and $.00002188$ including the reserve. For the regular jets take degree 28, weighted mass below $.969$ and raw weight remainder below $9.554\cdot10^{-55}$. The $3.02378$ tests on 1234 and 812 cells give stretch and margin above $.21729,.0011936$ and $.81765,.41937$. Position and regular differential differences to $P(t)$ are below $.000102,.000712,.00283$, within the R3261 support test. Marked speed in the decreasing direction lies in $(.67185282,.67344479)$ by eight subdivisions, finishing below $.947115033$. Keep the R3265 right chord at $s_3$. The left end field is exactly the R3261 right end field at $s_2$, so the two old inner attachments drop out.

Metric run (49144155747), geometry run (49149137856). SHA-256 in that order, shoulder then disk

    022687f0fe5c804d4a0224ec62babca3361190e4315fc0b94f9163802880b033
    e268388f2d17aa26a8997397f62876475b31955a178e80f7153015953bf70e83
    ff2651409d95d4c79090ac5c467c686d2bcd6869d2158febad9bb0491c9de434
    13ce77682339ad9314859df48ec02236db522dd7d77cfdbeb3357ed18083af1c
