import pandas as pd
import os
from datetime import date
import tkinter as tk
from tkinter import messagebox

ARQUIVO = "controle_inovadoor.csv"

def obter_proximo_id(prefixo):
    if not os.path.exists(ARQUIVO):
        return f"{prefixo}-001"
    
    df = pd.read_csv(ARQUIVO)
    placas_do_modelo = df[df['ID'].str.startswith(prefixo)]
    quantidade = len(placas_do_modelo)
    return f"{prefixo}-{(quantidade + 1):03d}"

def registrar_placa():
    opcao = var_modelo.get()
    defeito = entry_defeito.get()
    
    if not defeito:
        messagebox.showwarning("Atenção", "Por favor, descreva o defeito.")
        return

    prefixo = "V7E" if opcao == "1" else "INV"
    id_gerado = obter_proximo_id(prefixo)

    
    status_final = "CONSERTADA" if var_status.get() == 1 else "DESCANSADOOR"

    
    nova_linha = {
        "ID": [id_gerado],
        "Modelo": ["V7E SR" if prefixo == "V7E" else "V7E Inverter"],
        "Data": [date.today().strftime("%d/%m/%Y")],
        "Defeito": [defeito],
        "Status": [status_final]
    }

    df_novo = pd.DataFrame(nova_linha)

    # Salvamento no CSV
    if not os.path.exists(ARQUIVO):
        df_novo.to_csv(ARQUIVO, index=False)
    else:
        df_novo.to_csv(ARQUIVO, mode='a', header=False, index=False)
   
    messagebox.showinfo("Sucesso", f"Placa lançada como {status_final}!\n Etiqueta da placa: {id_gerado}")
    
    entry_defeito.delete(0, tk.END)

# --- CONFIGURAÇÃO DA INTERFACE GRÁFICA ---
root = tk.Tk()
root.title("SISTEMA DE CONTROLE DESCANSADOOR")
root.geometry("1100x600")
root.configure(bg= "#363636")

# Título Principal
tk.Label(root, text="CONTROLE DESCANSADOOR", font=("Arial", 14, "bold") ,fg="#f0f0f0", bg="#363636").pack(pady=15)

# Seleção de Modelo
tk.Label(root, text="Selecione o Modelo:", font=("Arial", 14), fg="#f0f0f0", bg="#363636").pack()
var_modelo = tk.StringVar(value="1")
tk.Radiobutton(root, text="V7E SR", variable=var_modelo, value="1",fg="#f0f0f0", bg="#363636").pack()
tk.Radiobutton(root, text="V7E Inverter", variable=var_modelo, value="2", fg="#f0f0f0", bg="#363636").pack()

# Entrada do Defeito
tk.Label(root, text="\nQual o defeito/problema?", font=("Arial", 14), bg="#363636", fg="#f0f0f0").pack()
entry_defeito = tk.Entry(root, width=40)
entry_defeito.pack(pady=5)

# Status (Checkbox)
var_status = tk.IntVar()
tk.Checkbutton(root, text="A placa já foi consertada?", variable=var_status, fg="#f0f0f0", bg="#363636").pack(pady=15)

# Botão Salvar
btn_salvar = tk.Button(root, text="SALVAR REGISTRO", command=registrar_placa, 
                       bg="#28a745", fg="white", font=("Arial", 11, "bold"), width=20)
btn_salvar.pack(pady=10)

# Botão Sairx'
tk.Button(root, text="Sair", command=root.quit, bg="#dc3545", fg="white").pack(pady=5)

root.mainloop()