# PHP Blog – Deployment Automation

Automation for managing PHP application files and persistent storage in a Kubernetes environment.

## Overview

This repository contains tooling for:

- Preparing and deploying PHP application files.
- Automating persistent volume provisioning.
- Managing application storage updates.
- Creating encrypted backups.
- Running deployment tasks through GitHub Actions.

## Architecture

The project uses:

- **Kubernetes** for application storage and deployment.
- **GitHub Actions** for workflow automation.
- **Docker** for isolated execution environments.
- **age** for application archive encryption.
- **AES-256-GCM** for backup encryption.

## Repository structure

```text
.github/workflows/    # Automation workflows
backups/              # Encrypted backups
blog/                 # Encrypted application archive
php-pvc-prepare/      # Storage preparation and backup tooling
```

## Security

- Sensitive application data is encrypted before being stored in the repository.
- Backups use authenticated encryption.
- Credentials and encryption keys are managed separately from source code.
- No plaintext secrets or credentials should be committed.

### TODO:
- [x] create dev pod to work on php code 
- [ ] migrate db from sqlite3 into cnpg
- [ ] Implement a script to restore the application from an encrypted backup.
- [ ] Build a dedicated runner image for this repository's Scale Set.
- [ ] Update workflows to support automatic execution on push.
- [ ] Add runner health checks before starting the PVC replacement procedure.
- [ ] Implement backup rotation to manage storage usage.
- [ ] Introduce configurable image versions instead of relying on imagePullPolicy: Always.

- [ ] solve cleaning directories which are left over after deleting pvc from cluster
  - [ x ] solution for now

```bash
  find . -regextype posix-extended -type d ! -regex './pvc-[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12}_blog_php-code-pvc-current' -regex './pvc-[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12}_blog_php-code-pvc-[a-zA-Z0-9]{7}' -execdir rm -rf {} \;
```

```
