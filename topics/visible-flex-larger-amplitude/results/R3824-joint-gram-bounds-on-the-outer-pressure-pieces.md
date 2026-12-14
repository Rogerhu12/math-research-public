# R3824. Joint Gram bounds on the two outer pieces

The R3732 final motion on the fixed pressure sphere costs less than $.973001$ ppb throughout closed pieces 20 and 61.

Start with R3740's transfer bounds, keeping R3684 on 20 and R3664 on 61 on each time subinterval not replaced there. Within the pressure support mark a radial strip if **any** retained transfer exceeds $.280$ on 20 or $.480$ on 61. Thus off the marked strips the costs are bounded by
$$
 \frac{\max(.693+.280,\ .493+.480)}{1-2.2\cdot10^{-9}}
$$
by R3454 and R3580. This also covers the untouched part of the sphere.

In [49239855528](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855528) run the joint R3800 test unchanged on every marked strip and all its time subintervals. Of 892 strips per piece, splitting the marked list by alternating entries, 20 gives $301+300$ and 61 gives $133+132$. The four maxima rounded up are $.492981,.503112,.385625,.385098$ in order before division by $1-2.2\cdot10^{-9}$ as in R3580. The support endpoints agree with the input strips in both tests. No further change to geometry or time interpolation is made.

SHA-256

    7c92bea7d4a9057c0558db5e3497a4177812083bd9ac24402cea6b39c9903af7
    e5bc3b01d16b69d949dd1b0793ba7c1e0a3482e91c2b433915a2630dd9cab8d7
    662f551a9e807654f1b30bea8effe6f422a9d4c20831a66bf3344a4e72ca7bbb
    e5182f50b33ea8b525feebd831b41304a4e3595a14cb7ed5304694ad8d88940e
