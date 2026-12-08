# Estudo sobre criptografia de dados e sugestões de proteção
Este projeto de estudo tem o objetivo de demonstrar um exemplo de código de um ransoware. Deve ser testado em ambiente controlado, como uma máquina virtual.


### Para criptografar os dados

python ./start_criptografia

### Para descriptografar os dados

python ./remove_criptografia



# Sugestões de segurança
O objetivo é ampliar a proteção dos arquivos contra a criptografia por ransoware.

### Usar antivírus
Manter o antivírus atualizado e ativar os recursos avançados de detecção por comportamento.

### Uso de firewall padrão
Liberar apenas as portas que precisam de comunicação

### Uso de firewall de segunda geração
O NGFW é um tipo de firewall que analisa o trafego da rede, identifica os serviços e consegue identificar pacotes de dados com conteúdo malicioso

### Uso de software IPS 
Software que monitora e identifica tentativas de exploração de vulnerabilidades

### Treinamento da equipe
Esclarecer com exemplos práticos para a equipe as formas de se proteger de ataques via engenharia social que podem evoluir para a instalação de um ransoware


## Outros exemplos práticos de proteção de arquivos e diretórios em ambiente Linux


### Imutabilidade e permissões sobre arquivos 

Permite controlar como um arquivo pode ter seu conteudo alterado, ideal para arquivos de configuração.
Impede que qualquer usuário — inclusive o root — altere, renomeie, apague ou criptografe os arquivos até que a trava seja removida manualmente

* Imutável: impede alterações, exclusão e renomeação.

sudo chattr +i arquivo.txt

* Permite somente adicionar informações

sudo chattr +a arquivo.txt

* Para adicionar novas linhas no arquivo

cat >> arquivo.txt

*** Digite o texto e use enter para pular a linha e ctrl + d para salvar. Para sair ou cancelar ctrl + c 


* Remover a proteção de alterações, exclusão e renomeação.

sudo chattr -i arquivo.txt

* Remover proteção que permite somente adicionar informações

sudo chattr -a arquivo.txt



### Monitoramento de acesso a diretórios de dados importantes 

Utilizar a ferramenta auditd para monitorar o acesso, alteração e exclusão de diretórios e arquivos

* Instalar o auditd

sudo apt install auditd audispd-plugins -y

* Habilite o serviço:

sudo systemctl enable --now auditd

* Verificar se o serviço está ativo

sudo systemctl status auditd
	
* Adicionar a regra que monitora os acessos de arquivs

sudo nano /etc/audit/rules.d/audit.rules

-a always,exit -F arch=b32 -F dir=/home/usuario/Documents/dados_importantes -F perm=rwxa -F auid>=1000 -F auid!=unset -k acesso_dados_importantes

* Adicionar a regra que monitora os comandos executados no diretorio de dados

sudo nano /etc/audit/rules.d/audit.rules

-a always,exit -F arch=b32 -S execve -F cwd=/home/usuario/Documents/dados_importantes -k comandos_dados_importantes

* Recarregaar as regras

sudo augenrules --load 

* Consultar os eventos:

sudo ausearch -k acesso_dados_importantes


* Importante;
É importante enviar os registros para um servidor remoto protegido, pois um invasor com privilégios elevados pode tentar apagar registros locais.
