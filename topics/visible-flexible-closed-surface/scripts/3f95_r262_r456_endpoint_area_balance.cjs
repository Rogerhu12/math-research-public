'use strict';

// Directed arithmetic for the physical endpoint-area normalization of R453.
const unit = 10n ** 16n;

function decimal(value) {
  if (!/^\d+(\.\d{1,16})?$/.test(value)) throw new Error('expected an unsigned fixed decimal');
  const [whole, fraction = ''] = value.split('.');
  return BigInt(whole + fraction.padEnd(16, '0'));
}

function requireBound(ok, name) {
  if (!ok) throw new Error(name);
}

function bound() {
  const areaMin = unit - decimal('0.0000166264208360');
  const areaMax = unit - decimal('0.0000144890881329');
  const scaleMin = decimal('1.00000724462279');
  const scaleMax = decimal('1.00000831331409');
  requireBound(scaleMin ** 2n * areaMax < unit ** 3n, 'lower terminal scale');
  requireBound(scaleMax ** 2n * areaMin > unit ** 3n, 'upper terminal scale');
  const extent = decimal('1.873');
  const parentTwiceRadius = decimal('3.687449916231');
  const correction = decimal('0.0286017243704817');
  requireBound(2n * extent > parentTwiceRadius + 2n * correction, 'whole position bound');
  const endpointChange = (scaleMax - unit) * extent;
  const material = decimal('0.18679374') * unit - endpointChange;
  const markedChord = decimal('0.00007187') * unit - 2n * endpointChange;
  requireBound(material > decimal('0.18677816') * unit, 'registered motion');
  requireBound(markedChord > decimal('0.00004072') * unit, 'marked endpoint chord');
  const oldError = decimal('0.0048320357126238');
  requireBound(scaleMax ** 2n * (unit + oldError) < (unit + decimal('0.00484875')) * unit ** 2n,
               'whole fixed-metric error');
  const initialSize = decimal('3.6685086914405443');
  requireBound(20n * material > initialSize * unit, 'five percent motion');
  requireBound(10n * decimal('0.367') > initialSize, 'ten percent normal tube');
  return {
    originalPhysical: '56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e',
    fixedMetric: '03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8',
    terminalScale: ['1.00000724462279', '1.00000831331409'],
    initialDiameterUpper: '3.6685086914405443',
    radiusLower: '0.367',
    materialLower: '0.18677816',
    markedChordChangeLower: '0.00004072',
    allPhaseMetricUpper: '0.00484875',
    endpointAreasEqualByDefinition: true
  };
}

module.exports = { bound };
if (require.main === module) console.log(JSON.stringify(bound()));
