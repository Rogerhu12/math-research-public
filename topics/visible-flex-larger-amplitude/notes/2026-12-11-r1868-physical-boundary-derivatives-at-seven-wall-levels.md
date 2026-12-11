# Physical first-contact calculations for the northern Dirichlet rim

Both runs use the same R1808 balance interval, the true R1878 height on $x=16/5$, the original high-order Dirichlet controls, and the proved $.000442t(1-t)$ residual from R1864. Restore the R1860 refined radial producer as `directed_radial_amplitudes.py` and the R1864 producer modules first. The two JSON packages here each contain a Python file with its original name. Set WORD=0, PART=waist and SECTION to the time-part index from zero through five. The second producer loads the first and changes the requested physical wall levels and the range evaluated. Both read the original `current/holonomy-cap.npz` high-order height.

The initial contact run 48769207800 covered 192 closed time boxes and 4,096 angle boxes per half-circle. At level $2.914$ with $B'(16/5)=4$, all six time sections completed. Neither mixed sign was eliminated throughout the rim. Every section retained a packed map of its unresolved boxes and the original scalar diagnostics. The same run obtained the upper bound $2.414335$ on the true initial rim.

The wall-slope run 48770056256 covered 576 time boxes and 8,192 angle boxes. It computed both signs at levels 2.850, 2.900, 2.914, 2.950, 2.980, 3.000 and 3.014. Each of the six results retains the extrema, their box locations, the minimum admissible mixed square and the passing trial slopes for the undivided inequality. Its original scalar sources are sufficient to reproduce the calculations.

Original archived ZIP output SHA256 values in time-part order follow.

Run 48769207800: 7b8bc1c365eaefac923ded54d8762b6e55a57104b9a9caf2ff0468762916186b, c4402aa1adedf71cf2604339702ac048b0a0400eb5bf04cf1f0677ae1f137f62, 492dd1fc15a4b58cf35e9ee748502ccab2f76895c2a51179bf7f25860f7de26a, 1255c6dfe84fdf1ad41003890c9fce218878372a86f747ba9d1aacb595774f9b, fc7b1320038a91b9cb329bb9b78a0eda9d8fac5242add94e4a3de449e63e7a4a, c867c78ebcf6f05aea5b776d46411e1c02307debc114b873d40b747935dbef7d.

Run 48770056256: ebf511eadd62045663c16169c520f64f9caab08f8fff5f33c542ef4017fccfa5, bc26bc5361c6669f62648039adc0851298ce1d85329282dbe7da7cf73e899b89, 37533872a7474e6ec0d0178e5ab4d319c8ac6780ccae61030593e4d2ca220328, ab553943018a92511027706df7e73ef9c80f5ec16ba80cf7181af8f69ab47400, 606753ec4cd3403767938efdbf1ab03a9802be88e5af0de5547cc1b316dbc4c9, aa06bf5454b05b8cbdc70352f353829c8538195be63750c004ac3b13086bda43.

