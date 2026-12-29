# Organizer instructions

Append this block to ~/.bashrc and open a new Bash terminal, or execute the block directly in the current terminal.

~~~bash
source "/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/stage7a5c_preparation_20261226_122434/bash_helpers.sh"
~~~

Run the following interactively. Exit the reviewer client after it reports the successful filenames. Run finish in the organizer shell.

~~~bash
s7auditbegin 01
s7auditrun
s7auditfinish
s7auditstatus
~~~

Repeat with 02, 03 and 04 in order. Each begin stages seven verified files in an owner-only temporary workspace. The organizer serializes commands and selects the earliest incomplete assignment. Only independently validated archives count. Finish finds a successful report automatically. To specify one, use s7auditfinish retry_02.json. If interrupted after valid scoring without a matching report, finish generates a new structural report and rechecks it before collection.

After interruption, use status and repeat begin with the same number. This checks immutable files and preserves partial outputs. Use finish first if scoring is complete. Otherwise run resumes the sole saved session by ID. If session history is missing with outputs present or integrity checks fail, preserve the workspace and investigate. Collect before /tmp cleanup. Keep private client histories and workspace trackers inaccessible to reviewers.

The launcher uses a separate owner-only Codex home per packet with a link to local client authentication, the frozen minimal filesystem profile, workspace trust, disabled sandbox network and no escalation. It checks restricted file access before each launch. It supplies explicit authorization and the unchanged prompt to GPT-6 Astra with low effort. It requires the installed authenticated Codex CLI and the specified Python environment. Never attach other folders, enable additional tools or bypass isolation. Run from a normal local organizer terminal outside a nested sandbox.

The one-time closeout used /home/fdebe/miniconda3/envs/copernicus2/bin/python -B /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/stage7a5c_preparation_20261226_122434/audit.py freeze from the repository with CUDA disabled. Existing closeout files prevent a second freeze. Release was a separate investigator-authorized organizer action.
