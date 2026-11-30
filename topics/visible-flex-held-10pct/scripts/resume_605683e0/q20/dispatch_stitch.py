#!/usr/bin/env python3
"""Dispatch the exact full-height outer field to the two-field and prefix runs."""
import dispatch_spatial
if __name__=='__main__':
    dispatch_spatial.WORKFLOW='held10-605683e0-q20-stitch-full.yml'
    dispatch_spatial.API=dispatch_spatial.API.rsplit('/workflows/',1)[0]+'/workflows/'+dispatch_spatial.WORKFLOW+'/dispatches'
    dispatch_spatial.main()
