📝 Resumo do Projeto: Cliente/Servidor FTP
O projeto consiste em uma solução completa de transferência de arquivos utilizando o protocolo FTP (File Transfer Protocol), estruturada em duas frentes: um Servidor que gerencia permissões e armazenamento, e um Cliente com interface gráfica para o usuário final.

Bibliotecas necessárias

Biblioteca	 Tipo	    Função
pyftpdlib	 Externa	Motor do Servidor FTP
ftplib	     Nativa	    Comandos do Cliente
tkinter 	 Nativa	    Interface Gráfica
os	         Nativa	    Caminhos de arquivos

⚙️ Arquitetura da Solução
Modelo: Cliente-Servidor (TCP/IP).

Lógica do Servidor: Utiliza a biblioteca pyftpdlib para criar um serviço na porta 21. Ele gerencia um "Authorizer" que valida o usuário matheus e a senha 123.

Lógica do Cliente: Desenvolvido em Python com ftplib para comandos de rede e tkinter para a interface visual. O IP de destino está fixado em 172.20.10.4.

🛠️ Funcionalidades Implementadas
Autenticação: Envio de comandos USER e PASS para o servidor.

Navegação: Comando NLST para listar arquivos remotos na interface.

Upload (STOR): Envio de arquivos locais para a pasta ./arquivos_recebidos.

Download (RETR): Recuperação de arquivos do servidor para a máquina local.

Tratamento de Erros: Alertas visuais (Pop-ups) para falhas de conexão ou login.

⚠️ Dificuldades e Soluções (Para o Relatório)
Firewall: O bloqueio da porta 21 pelo Windows foi a maior barreira inicial. Solução: Criação de regras de entrada nas Configurações Avançadas do Firewall.

Modo Passivo: Necessário para garantir que a transferência de dados ocorra sem bloqueios de NAT no roteador.

Resolução de Nomes: Substituição de DNS por IP Direto (172.20.10.4) para garantir estabilidade em rede local de laboratório.

🎓 Conclusão Acadêmica
A atividade demonstra que o FTP, embora antigo, é a base da transferência de dados na web. Contudo, a falta de criptografia nativa (dados trafegam em texto claro) ressalta a importância de migrar para SFTP ou FTPS em cenários profissionais de Engenharia de Software.