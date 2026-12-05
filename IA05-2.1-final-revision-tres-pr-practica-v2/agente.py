import os
from pathlib import Path
import shutil
import subprocess
import textwrap

def revisar(solicitud="Solicitud.txt",salida="Respuesta-rodaje.txt"):
    root=Path(__file__).parent
    claude=shutil.which("claude")
    if not claude:
        raise SystemExit("Necesitas una instalación autorizada de Claude Code.")
    prompt=(root/solicitud).read_text(encoding="utf-8")
    print("> Claude Code: claude -p --tools Read,Glob,Grep",flush=True)
    env={k:v for k,v in os.environ.items() if not k.startswith("ANTHROPIC_") and k not in {
        "CLAUDECODE","CLAUDE_CODE_USE_BEDROCK","CLAUDE_CODE_USE_VERTEX","CLAUDE_CODE_USE_FOUNDRY"}}
    p=subprocess.run([claude,"-p","--model","sonnet","--effort","low","--tools","Read,Glob,Grep",
         "--strict-mcp-config","--setting-sources","","--no-session-persistence"],
         input=prompt,text=True,encoding="utf-8",capture_output=True,env=env,cwd=root,timeout=44)
    if p.returncode or not p.stdout.strip():
        raise SystemExit("Claude Code no completó la revisión local.")
    (root/salida).write_text(p.stdout.strip(),encoding="utf-8")
    for line in p.stdout.strip().splitlines():
        print(textwrap.fill(line,width=81))
