# Security and folder hiding

This repository contains a local chatbot project. Below are quick steps and a script to reduce access to the project folder on **Windows** and guidance for handling secrets safely.

## Quick summary
- Use the provided `secure_folder.ps1` to disable inheritance, grant full control to the current user and hide the folder.
- Do NOT commit secrets or API keys to the repository. Use environment variables or a secret manager.
- For stronger protection, use full-disk encryption (BitLocker) and store backups off-machine.

## How to run (Windows PowerShell)
1. Open PowerShell as Administrator.
2. From the repo root run:

```powershell
.\secure_folder.ps1 -TargetPath 'C:\Users\hp\Desktop\medical'
```

This performs these actions:
- disables ACL inheritance on the folder
- grants FullControl to the running user (replacing explicit ACLs)
- removes common broad-group entries (Everyone, Users)
- sets the folder and subitems hidden using `attrib +h`

## How to undo
To reverse most of the changes, an Administrator can run:

```powershell
icacls 'C:\Users\hp\Desktop\medical' /reset /T
attrib -h 'C:\Users\hp\Desktop\medical' /S /D
```

## Caveats and best practices
- A local administrator can always change ACLs or view hidden files. These steps reduce accidental exposure but are not a guarantee against a motivated attacker.
- Use BitLocker or other full-disk encryption for real protection.
- Use environment variables (`.env`, CI secrets, or secret vault) for API keys. Add keys to `.gitignore`.
- Consider using a hardware-backed KeyVault or cloud secret store for production secrets.

If you want, I can help: setting up `.env` usage, moving keys into environment variables, or adding secrets scanning to CI.
