#!/usr/bin/env bash
set -u

EV="$HOME/cis-lab/evidence"
pass=0
fail=0
deferred=0

chk() {
    label="$1"
    shift
    if "$@" >/dev/null 2>&1; then
        echo "PASS      $label"
        pass=$((pass + 1))
    else
        echo "FAIL      $label"
        fail=$((fail + 1))
    fi
}

skip() {
    echo "DEFERRED  $1"
    deferred=$((deferred + 1))
}

echo "===== CIS CONTROLS LAB VALIDATION ====="

chk "T1 package inventory" test -s "$EV/CIS02_installed_packages.txt"
chk "T1 Nmap SSH open" bash -c "grep -Eq '(^|[[:space:]])22/tcp[[:space:]]+open[[:space:]]+ssh' '$EV/CIS01_nmap_selfscan.txt'"

chk "T2 Lynis baseline summary" grep -q "Hardening index" "$EV/CIS04_lynis_before_summary.txt"
chk "T2 OpenSCAP report" test -s "$EV/CIS04_oscap_before_report.html"

chk "T3 UFW active" bash -c "sudo ufw status | grep -q 'Status: active'"
chk "T3 password minimum length" grep -q "minlen = 14" /etc/security/pwquality.conf
chk "T3 weak password rejected" bash -c "! (printf 'short\\n' | pwscore)"
chk "T3 Lynis after summary" grep -q "After hardening index: 61" "$EV/CIS04_lynis_after_summary.txt"

chk "T4 auditd identity rule" bash -c "sudo auditctl -l | grep -q identity"
chk "T4 identity event evidence" test -s "$EV/CIS08_identity_event.txt"
chk "T4 persistent journald" grep -q "Storage=persistent" /etc/systemd/journald.conf.d/cis.conf
chk "T4 rsyslog evidence" grep -q "CIS-LAB test security event" "$EV/CIS08_rsyslog_authtest.txt"

chk "T5 Trivy image scan" test -s "$EV/CIS07_trivy_python34.json"
chk "T5 Grype image scan" test -s "$EV/CIS07_grype_python34.json"
skip "T5 Greenbone/OpenVAS - deferred due to EC2 resources"

chk "T6 ClamAV EICAR detection" grep -q "FOUND" "$EV/CIS10_clamav_eicar.txt"
chk "T6 Suricata configuration" grep -qi "successfully loaded" "$EV/CIS13_suricata_configtest.txt"
chk "T6 Suricata test alert" grep -q "2100498" "$EV/CIS13_suricata_alert.txt"

chk "T7 Docker benchmark" grep -qE "Score:|Checks:" "$EV/CIS_docker_bench.log"
skip "T7 kind and kube-bench - deferred due to EC2 resources"

chk "T8 Restic snapshot" bash -c "restic snapshots | grep -q cis-evidence"
chk "T8 Restic integrity" restic check
chk "T8 restore directory" test -d "$HOME/cis-lab/restore-test"
chk "T8 restored evidence matches" bash -c "RESTORED=\$(find '$HOME/cis-lab/restore-test' -type d -name evidence -print -quit); test -n \"\$RESTORED\" && diff -qr '$EV' \"\$RESTORED\""

echo
echo "===== VALIDATION RESULT ====="
echo "Passed:   $pass"
echo "Failed:   $fail"
echo "Deferred: $deferred"
echo "Total:    $((pass + fail + deferred))"

if [ "$fail" -eq 0 ]; then
    echo "RESULT: VALIDATION PASSED WITH DOCUMENTED DEFERRED ITEMS"
else
    echo "RESULT: REVIEW FAILED CHECKS"
    exit 1
fi
