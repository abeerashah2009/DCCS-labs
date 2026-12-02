
#!/bin/bash
set -e

: "${ANALYST_PASSWORD:?Set ANALYST_PASSWORD at runtime}"
: "${LOWPRIV_PASSWORD:?Set LOWPRIV_PASSWORD at runtime}"

echo "analyst:${ANALYST_PASSWORD}" | chpasswd
echo "lowpriv:${LOWPRIV_PASSWORD}" | chpasswd

mkdir -p /var/run/sshd /var/log/audit

echo "Starting rsyslog..."
rsyslogd
sleep 1

echo "Starting auditd..."
auditd -n &
sleep 2

echo "Loading audit rules..."
auditctl -a always,exit -F arch=b64 -S execve -k exec_track || true
auditctl -w /etc/passwd -p wa -k passwd_change || true
auditctl -w /etc/sudoers.d/ -p wa -k sudoers_change || true
auditctl -w /usr/bin/sudo -p x -k sudo_exec || true

echo "Starting SSH server..."
exec /usr/sbin/sshd -D
