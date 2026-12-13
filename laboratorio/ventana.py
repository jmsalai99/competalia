from pathlib import Path
import os
import subprocess
import sys
import tkinter as tk
from tkinter import font

folder=Path(__file__).resolve().parent
lesson=(folder/"LECCION.txt").read_text(encoding="utf-8").strip()
settings={
"3.1":("Clasifica la bandeja de soporte","peticion"),
"3.2":("Busca el manual correcto","peticion"),
"3.3":("Consulta y autoriza con MCP","fuentes"),
"3.4":("Evalúa antes de publicar","peticion"),
}
head,second=settings[lesson]
steps=[("Ver el fallo","fallo"),("Revisar el encargo",second),("Comparar modelos","modelos"),("Comprobar el resultado","verificar")]
app=tk.Tk()
app.title(f"IA05 {lesson} · {head}")
app.geometry("1300x740+26+40")
app.minsize(1000,620)
app.configure(bg="#e7f2ef")
normal=font.Font(family="Segoe UI",size=14)
bold=font.Font(family="Segoe UI",size=14,weight="bold")
mono=font.Font(family="Consolas",size=15)
title=font.Font(family="Segoe UI",size=30,weight="bold")
ink="#0e4a4f"
header=tk.Frame(app,bg="#e7f2ef",padx=28,pady=14)
header.pack(fill="x")
tk.Label(header,text=f"IA05 · {lesson} · PRÁCTICA",font=bold,bg=header["bg"],fg="#176d60").pack(anchor="w")
tk.Label(header,text=head,font=title,bg=header["bg"],fg=ink).pack(anchor="w")
body=tk.Frame(app,bg="#e7f2ef",padx=28,pady=8)
body.pack(fill="both",expand=True)
actions=tk.Frame(body,bg="#e7f2ef",width=230)
actions.pack(side="left",fill="y",padx=(0,16))
actions.pack_propagate(False)
result=tk.Frame(body,bg="#0b1720",padx=18,pady=10)
result.pack(side="right",fill="both",expand=True)
line=tk.StringVar()
tk.Label(result,textvariable=line,font=bold,bg=result["bg"],fg="#c7e9d8").pack(anchor="w",pady=(0,8))
scroll=tk.Scrollbar(result,orient="vertical")
scroll.pack(side="right",fill="y")
console=tk.Text(result,wrap="word",font=mono,borderwidth=0,pady=5,
                fg="#f0f8f6",bg=result["bg"],yscrollcommand=scroll.set)
console.pack(side="left",fill="both",expand=True)
scroll.configure(command=console.yview)
footer=tk.Label(app,font=bold,anchor="w",padx=28,pady=11,bg="#e7f2ef",fg=ink)
footer.pack(fill="x")

def show(text):
    console.configure(state="normal")
    console.delete("1.0","end")
    console.insert("1.0",text)
    console.configure(state="disabled")

def execute(index):
    label,step=steps[index]
    for j,button in enumerate(buttons):
        button.configure(bg="#0e4a4f" if j==index else "#ffffff",fg="white" if j==index else ink)
    line.set(f"> python practica.py {step}")
    footer.configure(text=f"{label} · ejecutando…",fg=ink)
    app.update_idletasks()
    try:
        proc=subprocess.run([sys.executable,"practica.py",step],cwd=folder,
            env={**os.environ,"PYTHONUTF8":"1","PYTHONDONTWRITEBYTECODE":"1"},
            encoding="utf-8",capture_output=True,timeout=25,
            creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    except (OSError,subprocess.TimeoutExpired) as error:
        show(str(error)); footer.configure(text="No se pudo ejecutar el paso.",fg="#772b24"); return
    show((proc.stdout or proc.stderr).strip())
    expected=step=="fallo" and proc.returncode in (0,2)
    if expected:
        footer.configure(text="Prueba de fallo o bloqueo · compara el resultado con el criterio de la guía",fg="#772b24")
    elif proc.returncode==0:
        footer.configure(text="Comprobación ejecutada · revisa la evidencia de la salida",fg="#115139")
    else:
        footer.configure(text=f"Revisión pendiente · código de salida {proc.returncode}",fg="#772b24")
    app.update_idletasks()

buttons=[]
for i,(label,_) in enumerate(steps):
    btn=tk.Button(actions,text=f"{i+1}. {label}",command=lambda i=i:execute(i),font=bold,bg="white",fg=ink,
                  activebackground="#c9e6d9",anchor="w",padx=10,pady=10,relief="flat")
    btn.pack(fill="x",pady=(0,9))
    buttons.append(btn)
actions.configure(width=max(button.winfo_reqwidth() for button in buttons) + 10)
line.set("Repite la práctica desde este ZIP")
show("Elige «Ver el fallo» para empezar. Los botones ejecutan los scripts que incluye la práctica.\n\n"
     "Abre EMPIEZA-AQUI.md para ver el encargo, los datos iniciales y los resultados esperados.")
if __name__=="__main__":
    app.mainloop()