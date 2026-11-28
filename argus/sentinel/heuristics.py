"""Cheap static signals when Slither is not installed. Labeled as heuristic."""

from __future__ import annotations

def heuristic_findings(source: str) -> list[dict]:
    findings: list[dict] = []
    if ".call" in source and "value" in source:
        if "balances[" in source:
            # withdraw sends then zeros — classic CEI smell for the fixture
            send_pos = source.find(".call")
            zero_pos = source.find("balances[msg.sender] = 0")
            if send_pos != -1 and zero_pos != -1 and send_pos < zero_pos:
                findings.append(
                    {
                        "source": "heuristic",
                        "severity": "high",
                        "id": "SWC-107",
                        "title": "External call before balance update (possible reentrancy)",
                        "detail": "msg.sender.call{value:...} appears before balances[msg.sender] is cleared.",
                    }
                )
    if "selfdestruct" in source or "suicide(" in source:
        findings.append(
            {
                "source": "heuristic",
                "severity": "high",
                "id": "SWC-106",
                "title": "selfdestruct present",
                "detail": "Contract bytecode path includes selfdestruct/suicide.",
            }
        )
    if "tx.origin" in source:
        findings.append(
            {
                "source": "heuristic",
                "severity": "medium",
                "id": "SWC-115",
                "title": "tx.origin used",
                "detail": "Authorization via tx.origin is spoofable through a phishing contract.",
            }
        )
    if "delegatecall" in source:
        findings.append(
            {
                "source": "heuristic",
                "severity": "high",
                "id": "SWC-112",
                "title": "delegatecall present",
                "detail": "delegatecall runs arbitrary code in this contract's storage.",
            }
        )
    return findings
