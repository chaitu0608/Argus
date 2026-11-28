# Beanstalk (2022) — flash-loan governance

**Year:** 2022  
**Chain:** Ethereum  
**SWC class:** SWC-114 / governance  
**Label:** exploited / high_risk

## Root cause

Governance voting power could be rented in one transaction via a flash loan, a malicious proposal executed, protocol funds taken.

## Agent takeaway

If proposal execution does not require a delay longer than a flash loan, treat governance as high_risk.
