# PowerShell — Clear Terminal History

For Linux:
history -c
history -w
unset HISTFILE
clear

sudo apt install git
git --version





## 1. Wipe function

Run in PowerShell:

```powershell
function wipe {
    Set-PSReadLineOption -HistorySaveStyle SaveNothing
    Remove-Item (Get-PSReadLineOption).HistorySavePath -ErrorAction SilentlyContinue
    Clear-History
    [Microsoft.PowerShell.PSConsoleReadLine]::ClearHistory()
    cls
}
```

Usage:

```powershell
wipe
```

Clears the screen, saved history and Up Arrow history. History saving is disabled for the current session.

## 2. Make `wipe` permanent

```powershell
notepad $PROFILE
```

Paste the function from Section 1 into Notepad, save and close it. Reload the profile:

```powershell
. $PROFILE
```

## 3. Errors and fixes

### Error: Profile file or directory does not exist

```powershell
New-Item -ItemType Directory -Path (Split-Path $PROFILE) -Force
if (!(Test-Path $PROFILE)) { New-Item -ItemType File -Path $PROFILE }
notepad $PROFILE
```

Paste the wipe function, save and close Notepad.

### Error: Running scripts is disabled / PSSecurityException

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Enter `Y` if prompted. Then run:

```powershell
. $PROFILE
```

If blocked by an organization policy, check `Get-ExecutionPolicy -List` and contact your administrator. Alternatively, paste the function directly into the current terminal.

### Error: `wipe` is not recognized / CommandNotFoundException

```powershell
notepad $PROFILE
```

Verify that the function is saved in the profile, then run:

```powershell
. $PROFILE
wipe
```

### Error: Up Arrow still shows previous commands

Run the full function from Section 1, or execute:

```powershell
[Microsoft.PowerShell.PSConsoleReadLine]::ClearHistory()
```

If that method is unavailable, close other PowerShell sessions, disable history saving, delete the saved history file and restart the terminal.

## 4. Restore history saving (optional)

```powershell
Set-PSReadLineOption -HistorySaveStyle SaveIncrementally
```

Note: `wipe` clears PowerShell command history, not system audit logs or other applications' logs.



