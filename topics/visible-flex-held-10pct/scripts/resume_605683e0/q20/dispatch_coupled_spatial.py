#!/usr/bin/env python3
"""Send the exact completed full-height subdomain into fixed-metric prefix coupling."""
import dispatch_spatial

if __name__=='__main__':
    dispatch_spatial.WORKFLOW='held10-605683e0-q20-couple-spatial.yml'
    dispatch_spatial.API=dispatch_spatial.API.rsplit('/workflows/',1)[0]+'/workflows/'+dispatch_spatial.WORKFLOW+'/dispatches'
    dispatch_spatial.main()
