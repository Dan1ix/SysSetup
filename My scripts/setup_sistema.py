import os

def instalar_tudo():
    print("--- 🚀 INICIANDO SETUP COMPLETO DO SISTEMA ---")
    
 # 1. Update (Atualiza a lista de repositórios)
    print("\n[1/7] Atualizando listas...")
    os.system("sudo apt update")

 # 2. Upgrade (Instala as versões novas)
    print("\n[2/7] Instalando atualizações de pacotes...")
    os.system("sudo apt upgrade -y")

 # 3. Dist-Upgrade (Dependências complexas)
    print("\n[3/7] Atualizando dependências do sistema...")
    os.system("sudo apt dist-upgrade -y")

 # 4. Ferramentas de Terminal e Rede
    print("\n[4/7] Instalando Nmap, Git e Python...")
    os.system("sudo apt install nmap git python3-pip -y")

 # 5. VS Code (Via Snap)
    print("\n[5/7] Instalando VS Code...")
    os.system("sudo snap install code --classic")

 # 6. Apps de Lazer (Via Snap)
    print("\n[6/7] Instalando Discord e Spotify...")
    os.system("sudo snap install discord")
    os.system("sudo snap install spotify")

 # 7. Navegador (Via Snap)
    print("\n[7/7] Instalando Navegador Brave...")
    os.system("sudo snap install brave")

 # 7. Limpeza Final
    print("\n[7/7] Removendo arquivos desnecessários (Autoremove)...")
    os.system("sudo apt autoremove -y")

    print("\n--- ✅ SETUP FINALIZADO COM SUCESSO! ---")

if __name__ == "__main__":
    instalar_tudo()