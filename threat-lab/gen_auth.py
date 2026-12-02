#!/usr/bin/env python3
import random, datetime, os

OUT = os.path.expanduser("~/DCCS-labs/threat-lab/data/auth.log")
host = "web01"
attacker = "203.0.113.47"
internal = "10.10.5.21"
start = datetime.datetime(2024, 5, 2, 1, 15, 0)

lines = []
t = start

# 22 normal successful background logins
for i in range(22):
    t += datetime.timedelta(seconds=random.randint(30, 120))
    lines.append(f'{t.strftime("%b %e %H:%M:%S")} {host} sshd[{random.randint(1000,2000)}]: '
                 f'Accepted password for deploy from 10.10.5.9 port {random.randint(40000,60000)} ssh2')

# 60 failed brute-force attempts
for i in range(60):
    t += datetime.timedelta(seconds=random.randint(1, 3))
    u = random.choice(["root", "admin", "oracle"])
    lines.append(f'{t.strftime("%b %e %H:%M:%S")} {host} sshd[{random.randint(2000,3000)}]: '
                 f'Failed password for {u} from {attacker} port {random.randint(40000,60000)} ssh2')

# Successful attacker login
t += datetime.timedelta(seconds=2)
compromise_time = t
lines.append(f'{t.strftime("%b %e %H:%M:%S")} {host} sshd[3100]: '
             f'Accepted password for root from {attacker} port 51999 ssh2')

# Lateral movement events
t += datetime.timedelta(seconds=18)
lines.append(f'{t.strftime("%b %e %H:%M:%S")} db01 sshd[4200]: '
             f'Accepted publickey for root from {internal} port 52010 ssh2: RSA SHA256:abc123')

t += datetime.timedelta(seconds=25)
lines.append(f'{t.strftime("%b %e %H:%M:%S")} app01 sshd[4300]: '
             f'Accepted password for root from 10.10.5.30 port 52044 ssh2')

with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")

print(f"wrote {len(lines)} lines to {OUT}")
print(f"compromise at {compromise_time.strftime('%b %e %H:%M:%S')}")
