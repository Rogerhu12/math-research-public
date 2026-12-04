"""Relax the H150/.8 full-amplitude field in the two shoulder bands selected by its exterior peak."""
import amplitude_H080_measured_full_exterior_source_4f20805d as measured

previous=measured.previous
binding=previous.binding

if __name__=='__main__':
    run=binding.bind(previous.solve,__file__=__file__,prepare=measured.prepare)
    binding.bind(measured.solve.main,run=run)()
