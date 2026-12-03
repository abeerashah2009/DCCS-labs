package scada

import future.keywords.in

required := {"C-SEG-01", "C-ACC-01", "C-MON-01"}

deny[msg] {
    some c in input.controls
    not c.nist_800_82
    msg := sprintf("control %s missing NIST 800-82 mapping", [c.id])
}

deny[msg] {
    some c in input.controls
    c.nist_800_82 == ""
    msg := sprintf("control %s missing NIST 800-82 mapping", [c.id])
}

deny[msg] {
    some c in input.controls
    not c.iso_27019
    msg := sprintf("control %s missing ISO 27019 mapping", [c.id])
}

deny[msg] {
    some c in input.controls
    c.iso_27019 == ""
    msg := sprintf("control %s missing ISO 27019 mapping", [c.id])
}

deny[msg] {
    some id in required
    not implemented_ids[id]
    msg := sprintf("required control %s is not implemented", [id])
}

implemented_ids[c.id] {
    some c in input.controls
    c.implemented == true
}
