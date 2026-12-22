# SPDX-License-Identifier: MIT
# Copyright (c) 2026 DASOMX Inc.
# Synthetic evidence only. Do not auto-promote lexical links to requirements.
def decide(evidence):
 if any(type(v)!=int or v not in (0,1) for v in evidence):raise ValueError('0 또는 1 필요')
 if not evidence:return 'diagnose',None
 estimate=(1+sum(evidence))/(2+len(evidence))
 if evidence[-1]==0:return 'remediate',estimate
 if len(evidence)>=3 and estimate>=0.8:return 'extend',estimate
 return 'practice',estimate
cases=[([], 'diagnose'),([0],'remediate'),([1],'practice'),([1,1,1],'extend'),([1,1,1,0],'remediate')]
