"""Exact scalar checks for the archived R400, R406, and R410 material-registration bounds."""
import json
from fractions import Fraction as Q

# Each lower entry is a directed bound already paid on this precise position.
ROWS = (
    ('R400', '473d3601b054f59c7cdc0849eb063674e51378ceffef0f2566b13892d19acfa2',
     '.03800234297','3.689775','.19494189639479','.05283300'),
    ('R400', '43e52c505d1b115fa9f17b360bccdb7e24accfaed397b5734c4a685e7f89b918',
     '.03800667814','3.690204','.19495301521135','.05282987'),
    ('R406', 'db3b24cb6cce4ed17f6fdba837b00c665a73096cb0518b3eb7729a5820bfca7f',
     '.03800670190','3.690204','.19495307614910','.05282989'),
    ('R410', '1547c2bc7aa3328a95b3c3403225ab8f7a26239bdc0ca9d1e6bd38f3e976c520',
     '.03798071785','3.690217','.19488642294936','.05281164'),
)

if __name__ == '__main__':
    for result,field,old2,D,d,ratio in ROWS:
        q,diam,lower,factor = map(Q,(old2,D,d,ratio))
        assert lower**2<q and 0<factor*diam<lower and factor>Q(1,20)
        assert q<2*Q(69,80)**2 and lower<2
        print(json.dumps(dict(result=result, coefficient=field, squared_original_separation=old2,
                              diameter_upper=D,material_lower=d,normalized_lower=ratio)))
