# Linux Deep Dive — Northwind Analytics Server

## Project Overview

This project demonstrates Linux system administration, storage management, service deployment, troubleshooting, network configuration, and SSH security on an Ubuntu Server.

The scenario is based on Northwind Analytics, where an administrator prepares a server to host an internal reporting application called **ReportApp**.

All administration and configuration work was performed through the Linux terminal.

## Environment

- Operating System: Ubuntu 24.04.5 LTS
- Architecture: AWS EC2 Linux server
- Shell: Bash
- Application Runtime: Python 3
- Service Manager: systemd
- Storage Management: LVM
- Firewall: UFW
- Network Security: OpenSSH

## Tasks Completed

### Task 1 — Users and Groups

Created and configured the following users:

- `alice`
- `bob`
- `carol`
- `dave`

Created the following groups:

- `analysts`
- `devops`
- `auditors`

Configured user group memberships and password-aging policies.

Additional configuration:
- Configured Alice's password-aging policy.
- Required Bob to change his password at next login.
- Configured Carol's account expiry and tested account locking and unlocking.
- Created a restricted sudoers rule for the DevOps group to manage ReportApp.

### Task 2 — Linux Permissions and ACLs

Configured shared project directories:

- `/srv/projects/reports`
- `/srv/projects/dropbox`

Implemented:
- Directory ownership and group permissions.
- Setgid permission on shared directories.
- Sticky bit on the dropbox directory.
- Access Control Lists (ACLs) for analysts and auditors.
- Default ACLs for inherited permissions.
- ACL backup using `getfacl`.

### Task 3 — Storage Management and LVM

Created simulated disk images and configured loop devices.

Implemented:
- Physical volumes (PVs).
- Volume group: `vg_data`.
- Logical volumes:
  - `lv_app` — 800 MB
  - `lv_logs` — 300 MB
  - `lv_backup` — 300 MB
- Filesystems using ext4 and XFS.
- Persistent mounts through `/etc/fstab`.
- Expanded the application logical volume.
- Configured a systemd service to attach lab disks and activate the volume group during boot.

Mount points:

- `/srv/app`
- `/srv/applogs`
- `/srv/backup`

### Task 4 — ReportApp Deployment and Troubleshooting

Deployed ReportApp as a systemd-managed Python application.

Implemented:
- Application configuration under `/etc/reportapp/`.
- Dedicated `reportapp` system account.
- Application data and log directories.
- systemd service configuration.
- Service troubleshooting using journal logs.
- File permission troubleshooting.
- Resource limits through a systemd drop-in configuration.
- Service sandboxing and security settings.
- Troubleshooting a silent helper-tool failure using `strace`.
- Report summary helper and JSON configuration.

Configured resource limits:
- Memory: 200 MB
- CPU quota: 50%
- Maximum tasks: 64

Verified the application health endpoint and report summary output.

### Task 5 — Network, SSH Hardening and Firewall

Configured and tested network access controls.

Implemented:
- Network interface and routing inspection.
- SSH server hardening.
- SSH public-key authentication.
- SSH login banner.
- UFW firewall configuration.
- Default incoming traffic deny policy.
- OpenSSH access rule.
- Restricted ReportApp access to the simulated office LAN.
- Network namespace testing.
- Firewall logging and rule verification.

ReportApp was tested from the simulated office client network.

## Evidence and Supporting Files

The `evidence/` directory contains task verification records:

| File | Description |
|---|---|
| `task-01-users-groups.txt` | User and group configuration |
| `task-02-permissions-acl.txt` | Permissions and ACL verification |
| `task-03-storage.txt` | Storage and LVM configuration |
| `task-04-reportapp-service.txt` | Application service and troubleshooting |
| `task-05-network-ssh-firewall.txt` | Network, SSH and firewall verification |
| `task-06-log-analysis-rotation.txt` | Log analysis and rotation verification |
| `task-07-backups-scheduling.txt` | Backup, restoration and scheduling verification |
| `projects-acl-backup.txt` | ACL backup |

The `lab/loop-devices.txt` file preserves the loop-device references used during storage configuration.

## Validation

The project included verification using Linux administration tools such as:

- `getent`
- `id`
- `chage`
- `visudo`
- `stat`
- `getfacl`
- `findmnt`
- `lsblk`
- `pvs`
- `vgs`
- `lvs`
- `systemctl`
- `journalctl`
- `strace`
- `ss`
- `ssh`
- `ufw`
- `nft`
- `curl`

## Project Scope

This project focuses on practical Linux system administration through terminal-based configuration, troubleshooting, security hardening, and service management.

No passwords, private keys, or other credentials are included in this repository.

## Task 6: Log Analysis and Log Rotation

This task covers access-log generation, analysis, anonymisation, reporting,
SSH journal correlation, and log rotation.

### Work completed

- Generated a deterministic sample access log containing 3,050 entries.
- Analysed HTTP status codes, client IP addresses, error patterns,
  suspicious requests, user agents, and response bytes using text tools.
- Created an anonymised copy of the sample log.
- Developed a reusable `reportapp-traffic-report` Bash script.
- Correlated successful SSH authentication entries with the SSH journal.
- Configured logrotate with daily rotation, seven retained rotations,
  compression, and `copytruncate`.
- Verified that the ReportApp process continued writing through its
  open log descriptor after rotation.

### Supporting scripts

| File | Purpose |
|---|---|
| `scripts/gen_access_log.py` | Generates deterministic sample access logs |
| `scripts/reportapp-traffic-report` | Summarises access-log traffic |

### Evidence

`evidence/task-06-log-analysis-rotation.txt` contains the task results
and verification details.

The sample report processed 3,050 requests and reported a 4.92% 5xx
error rate. The Bash script passed syntax validation, and the ReportApp
service remained active during final log-rotation verification.

## Task 7: Automated Backups and Scheduled Reports

This task covers automated ReportApp backups, archive verification,
retention management, systemd timers, and cron scheduling.

### Work completed

- Created a Bash backup script with a mounted-filesystem safety check.
- Mirrored ReportApp data using `rsync -a --delete`.
- Created timestamped compressed archives of application data
  and configuration.
- Verified archive integrity and generated SHA-256 checksums.
- Implemented retention of the five newest archives.
- Tested archive restoration against the original data and configuration.
- Configured a hardened oneshot systemd backup service.
- Configured a persistent nightly systemd timer with randomized delay.
- Scheduled traffic reports every 15 minutes using `/etc/cron.d`.
- Scheduled hourly disk-usage history using the ubuntu user's crontab.

### Supporting script

| File | Purpose |
|---|---|
| `scripts/reportapp-backup` | Mirrors, archives, verifies, and retains ReportApp backups |

### Evidence

`evidence/task-07-backups-scheduling.txt` contains backup,
restoration, checksum, systemd, and cron verification results.

The backup service completed successfully. Five archives were
retained and verified, the restored files matched their sources,
and both scheduling mechanisms were verified active.

## Task 8: Performance Troubleshooting and Incident Response

This task covers Linux performance monitoring, CPU incident response,
deleted-but-open file diagnosis, and storage I/O observation.

### Work completed

- Enabled sysstat history collection and verified its systemd timers.
- Used `sar`, `uptime`, `vmstat`, `top`, and `ps` to investigate
  CPU pressure.
- Reproduced a runaway CPU-bound process using transient systemd units.
- Investigated process ownership and execution using `systemctl`
  and `strace`.
- Applied process priority containment with `renice` and measured
  process activity using `pidstat`.
- Resolved the CPU incident using `SIGTERM` and verified all
  indexer processes had stopped.
- Reproduced a filesystem usage mismatch caused by a deleted-but-open
  400 MiB file.
- Used `lsof` to identify the open file descriptor and reclaimed
  filesystem space with `truncate` through `/proc`.
- Used `iostat` to observe direct-write I/O activity on the backup LV.
- Removed the temporary I/O test file and verified final filesystem
  usage.

### Evidence

`evidence/task-08-performance-troubleshooting.txt` contains the
incident investigation, resolution, I/O observations, and final
verification results.

All final Task 8 checks passed: no runaway indexers, the exporter
service was inactive, no deleted-but-open files remained under
`/srv/app`, and sysstat was enabled.
