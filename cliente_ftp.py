import ftplib
import os
import tkinter as tk
from tkinter import messagebox, filedialog

# --- CONFIGURAÇÃO DE REDE ---
IP_SERVER = "172.20.10.4" 
USUARIO_PADRAO = "matheus"
SENHA_PADRAO = "123"

class FTPGui:
    def __init__(self, root):
        self.root = root
        self.root.title("Cliente FTP - Engenharia de Software")
        self.root.geometry("500x580")
        self.ftp = ftplib.FTP()

        # Widgets de Conexão
        tk.Label(root, text=f"Servidor (IP): {IP_SERVER}", font=('Arial', 10, 'bold')).pack(pady=5)
        
        tk.Label(root, text="Usuário:").pack()
        self.ent_user = tk.Entry(root, width=30)
        self.ent_user.insert(0, USUARIO_PADRAO)
        self.ent_user.pack(pady=2)

        tk.Label(root, text="Senha:").pack()
        self.ent_pass = tk.Entry(root, width=30, show="*")
        self.ent_pass.insert(0, SENHA_PADRAO)
        self.ent_pass.pack(pady=2)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="CONECTAR", command=self.conectar, bg="#2ecc71", fg="white", width=15).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="SAIR", command=self.desconectar, bg="#e74c3c", fg="white").pack(side=tk.LEFT, padx=5)

        # Lista de Arquivos
        tk.Label(root, text="Arquivos no Servidor:").pack()
        self.lista_arquivos = tk.Listbox(root, width=60, height=12)
        self.lista_arquivos.pack(pady=5, padx=10)

        # Ações
        action_frame = tk.Frame(root)
        action_frame.pack(pady=10)
        tk.Button(action_frame, text="⬇️ Download", command=self.download_arquivo, width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(action_frame, text="⬆️ Upload", command=self.upload_arquivo, width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(action_frame, text="🔄 Atualizar", command=self.listar_diretorio, width=12).pack(side=tk.LEFT, padx=5)

    def conectar(self):
        try:
            # Tenta conectar no IP fixo definido no topo
            self.ftp.connect(IP_SERVER, 21, timeout=5)
            self.ftp.login(self.ent_user.get(), self.ent_pass.get())
            messagebox.showinfo("Sucesso", "Conectado com sucesso!")
            self.listar_diretorio()
        except Exception as e:
            messagebox.showerror("Erro de Conexão", f"Não foi possível conectar:\n{e}")

    def listar_diretorio(self):
        self.lista_arquivos.delete(0, tk.END)
        try:
            for arq in self.ftp.nlst():
                self.lista_arquivos.insert(tk.END, arq)
        except:
            pass

    def upload_arquivo(self):
        caminho = filedialog.askopenfilename()
        if not caminho: return
        nome = os.path.basename(caminho)
        try:
            with open(caminho, 'rb') as f:
                self.ftp.storbinary(f'STOR {nome}', f)
            messagebox.showinfo("Upload", "Arquivo enviado!")
            self.listar_diretorio()
        except Exception as e:
            messagebox.showerror("Erro", e)

    def download_arquivo(self):
        selecionado = self.lista_arquivos.get(tk.ACTIVE)
        if not selecionado: return
        destino = filedialog.asksaveasfilename(initialfile=selecionado)
        if not destino: return
        try:
            with open(destino, 'wb') as f:
                self.ftp.retrbinary(f'RETR {selecionado}', f.write)
            messagebox.showinfo("Download", "Arquivo recebido!")
        except Exception as e:
            messagebox.showerror("Erro", e)

    def desconectar(self):
        try: self.ftp.quit()
        except: pass
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = FTPGui(root)
    root.mainloop()