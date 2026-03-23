from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
import os

# --- CONFIGURAÇÃO ---
USUARIO = "matheus"
SENHA = "123"
PASTA_FTP = "./arquivos_recebidos"

if not os.path.exists(PASTA_FTP):
    os.makedirs(PASTA_FTP)

def rodar_servidor():
    authorizer = DummyAuthorizer()
    # Permissões 'elradfmw' = total (leitura, escrita, apagar, etc)
    authorizer.add_user(USUARIO, SENHA, PASTA_FTP, perm="elradfmw")
    
    handler = FTPHandler
    handler.authorizer = authorizer
    
    # Roda em todas as interfaces de rede na porta 21
    server = FTPServer(("0.0.0.0", 21), handler)
    print(f"✅ SERVIDOR ATIVO EM: 172.20.10.4")
    print(f"📂 Pasta de arquivos: {os.path.abspath(PASTA_FTP)}")
    server.serve_forever()

if __name__ == "__main__":
    rodar_servidor()