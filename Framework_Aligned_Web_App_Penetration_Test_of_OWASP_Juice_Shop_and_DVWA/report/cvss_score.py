#!/usr/bin/env python3
from cvss import CVSS3

vector = "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N"
c = CVSS3(vector)

print("Vector:", vector)
print("Base score:", c.scores()[0])
print("Severity:", c.severities()[0])
