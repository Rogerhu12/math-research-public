# Two accepted height steps on the independently recovered fourth waist

Run 46598546274, job 142473656858, checked out `8318c129c9c3533d670cc55941b134d890b48b48`. The driver `3f95_short_waist_d2_released_height_run.py --bind-new` measured the fourth physical position it recovered. Its parent was `fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20`. Its actual fourth field was `78722e9eb1bcc1e27ff23a81d05f44b238e30e235a061201ed57e566f546fd66`. The comparison with the registered R450 fourth field returned false. All figures below refer to this run's own fields and the original R395 metric.

| Position | Field SHA-256 | Largest of the three observed Gram errors | Largest sampled absolute principal curvature |
|---|---|---:|---:|
| First accepted height step | `3f5771032629c9f64fdceac1331b7a9cb5e18efeb98eaa2079157dab6884064b` | 0.08901425801140171 | 2.6083239786082952 |
| Second accepted height step | `d1e089fe1c4bc93a34d174789ca6f0d0612a5dffb3d96d7256945267b2d5d38f` | 0.0889531467531955 | 2.608806345745991 |

The first change used direction 12, weight 0.0002, scale 0.006. The second used direction 30, weight 0.00003, scale 0.0007. Their individual physical increment digests were `b4bd4394545f028091017dfd45be1fa0cfe3b930034bc8bdac4ecad99a46c809` and `b20a53486b2d001be48dfe2c4b9ac7df32e78d7e3b8e741ccaee1a3e31a96630`. The final independent vertical controls had SHA-256 `48bf784b86485e4bc2f9207559012382074d4c7ddd783fa2d47eef4af157e1c7` and maximum absolute magnitude 0.00020222386363200062.

The point certificate gave a parent lower bound 0.08952936824385357 and a child lower bound 0.0889518249409549. The requested whole-domain upper bound was 0.08952836824385357. Levels 0 through 4 left 556, 770, 881, 1,155 and 7,311 unresolved radial/angular tests respectively. At the last printed level the paid measure was (70593543640048385743/27670116110564327424), out of (2878282690421251/1125899906842624). Its receipt digest was `aef1a328626ff29489202066ac80be515c37ac405d7a02014254696a3ec75c78`. The provider concluded the run as cancelled. A strict all-surface Gram improvement and the complete normal-tube bound for this child both remain open.
