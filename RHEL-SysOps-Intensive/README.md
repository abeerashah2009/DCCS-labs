
# RHEL SysOps Intensive

A hands-on RHEL SysOps administration lab using Rocky Linux 9 and AlmaLinux 9 containers. This project covers Linux storage, LVM, package management, users and permissions, systemd, firewalld, SSH hardening, automated backups, and online storage expansion.

## Lab Environment

- Host OS: Ubuntu 24.04 LTS
- Container Runtime: Docker
- Application Server: Rocky Linux 9 (`app01`)
- Backup Server: AlmaLinux 9 (`bkp01`)
- Container Network: `rhelnet`
- Application Server IP: `172.30.0.10`
- Backup Server IP: `172.30.0.20`
- Storage: LVM with loop devices
- Backup Filesystem: XFS

## Tasks Completed

### Task 1: Host Storage Preparation and LVM

- Created two sparse disk images and attached them through loop devices.
- Partitioned the disks using GPT and MBR.
- Created an LVM physical volume, volume group, and logical volumes.
- Created an XFS backup filesystem.
- Configured persistent mounting through `/etc/fstab`.
- Created and activated swap space.
- Verified mount and swap persistence.

### Task 2: Systemd-Enabled Containers

- Built Rocky Linux 9 and AlmaLinux 9 systemd-enabled Docker images.
- Created the `rhelnet` Docker network.
- Deployed `app01` and `bkp01`.
- Configured the shared backup storage mount.
- Verified systemd operation, container networking, and DNS resolution.

### Task 3: Software Management and Local Repository

- Installed and managed Apache HTTP Server using DNF.
- Investigated packages using RPM queries.
- Simulated and detected package configuration drift with `rpm -V`.
- Restored package file permissions.
- Created a local RPM repository.
- Verified package signatures and configured GPG checking.
- Installed packages from the local repository.

### Task 4: Users, Groups, Password Policy, sudo and ACLs

- Created users and administrative groups.
- Configured password aging and account locking.
- Created shared directories with setgid permissions.
- Applied access control lists and default ACLs.
- Tested allowed and denied file access.
- Configured restricted sudo permissions for the web team.
- Validated sudoers configuration and command restrictions.

### Task 5: systemd Services, Journal and SELinux

- Configured persistent systemd journal storage.
- Changed the default systemd target.
- Configured an Apache virtual host on TCP port 82.
- Investigated and repaired an Apache startup failure.
- Configured automatic service restart behavior.
- Simulated a service crash and verified recovery.
- Created an SELinux configuration runbook for a real enforcing host.

### Task 6: firewalld and NetworkManager

- Installed and configured firewalld.
- Tested runtime and permanent firewall rules.
- Created a custom Apache portal firewall service.
- Configured a restricted SSH rich rule.
- Installed and configured NetworkManager.
- Created a management connection profile using `nmcli`.
- Verified network settings and application connectivity.

### Task 7: SSH Hardening and Automated Backups

- Installed and configured OpenSSH on `app01`.
- Disabled root login and password authentication.
- Restricted SSH access using allowed groups.
- Created the `bkpsvc` service account.
- Generated and configured Ed25519 key-based authentication.
- Tested successful key authentication and denied access.
- Created an automated backup script using `rsync` and `tar`.
- Configured a systemd backup service and 15-minute timer.
- Configured cron-based archive retention and disk usage reporting.
- Performed a restore drill and verified restored web content.

### Task 8: Online LVM and Swap Extension

- Simulated a backup storage capacity incident.
- Diagnosed insufficient free extents in the volume group.
- Added the reserved second disk as an LVM physical volume.
- Extended the volume group and backup logical volume.
- Grew the mounted XFS filesystem online without stopping `bkp01`.
- Tested the XFS shrinking limitation.
- Extended swap from 128 MiB to 192 MiB.
- Preserved the original swap UUID to maintain `/etc/fstab`.
- Removed the simulated large file and closed the capacity incident.
- Verified storage, swap, and backup service operation.

## Final Storage Configuration

| Logical Volume | Size | Purpose |
|---|---:|---|
| `lv_backup` | 1200 MiB | XFS backup storage |
| `lv_swap` | 192 MiB | Swap space |

Final backup filesystem usage after incident closure: approximately 5%.

## Evidence

Task execution evidence and verification outputs are stored in the `evidence/` directory.

Evidence files are organized by task and step, including final verification reports.

## Key Skills Practiced

- Linux system administration
- LVM and disk partitioning
- XFS filesystem management
- DNF and RPM package management
- Local repository and GPG verification
- Linux users, groups, ACLs and sudo
- systemd services, timers and journal
- Apache HTTP Server administration
- firewalld and NetworkManager
- SSH security and public-key authentication
- rsync and tar backups
- Cron scheduling and retention
- Online storage expansion and capacity troubleshooting

## Project Status

Tasks 1–8 completed and verified.
