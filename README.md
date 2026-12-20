# DIO — simulação educativa de ransomware e keylogger

Projeto de estudo em Python para demonstrar conceitos de criptografia de arquivos, eventos de entrada e defesa contra malware em um ambiente local controlado.

## Escopo seguro

- A demonstração de ransomware usa somente arquivos de exemplo dentro de `sandbox_files/plain/` e grava cópias cifradas em `sandbox_files/encrypted/`. A restauração grava em `sandbox_files/restored/`; os originais não são alterados.
- A chave de demonstração fica em `.local/demo.key`, fora do controle do Git. A chave não deve ser publicada.
- A demonstração de keylogger usa uma lista fixa de eventos fictícios. Ela não instala hooks, não captura o teclado do sistema, não fica oculta e não envia dados pela rede.
- Não há persistência, execução automática, propagação, exclusão de backups ou instruções de pagamento.

## Requisitos

- Python 3.10 ou superior
- Pacote Python `cryptography`

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação, use diretamente o interpretador da venv:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Demonstração de cifragem reversível

Execute a partir desta pasta. Os comandos não aceitam caminhos externos.

```powershell
python ransomware_sim.py seed
python ransomware_sim.py keygen
python ransomware_sim.py encrypt
python ransomware_sim.py decrypt
```

`seed` cria três arquivos sintéticos em `sandbox_files/plain/`. `keygen` cria uma chave Fernet local e falha se a chave já existir. `encrypt` lê apenas os arquivos `.txt` diretamente nessa pasta e cria arquivos `.fernet` em `sandbox_files/encrypted/`. `decrypt` restaura os arquivos cifrados em `sandbox_files/restored/`.

Para remover os artefatos da demonstração, exclua manualmente as pastas `sandbox_files/` e `.local/` depois de confirmar que não precisa mais deles. Não use dados pessoais ou de produção.

## Simulação de eventos de teclado

```powershell
python keylogger_simulation.py
```

O script grava eventos inventados em `logs/synthetic_events.txt`, ignorado pelo Git. O arquivo serve para discutir privacidade e telemetria sem registrar teclas reais nem coletar informação do usuário.

## Recomendações de defesa

1. Manter backups offline ou imutáveis e testar restaurações.
2. Usar contas sem privilégios administrativos no dia a dia e aplicar menor privilégio.
3. Atualizar sistema e aplicativos; restringir macros e execução de arquivos desconhecidos.
4. Usar antivírus/EDR, firewall e monitoramento de alterações em massa de arquivos.
5. Habilitar MFA, usar senhas únicas e proteger credenciais em um gerenciador.
6. Treinar usuários para identificar anexos, links e solicitações incomuns.
7. Isolar amostras e laboratórios; nunca executar malware desconhecido em uma máquina de uso diário.
8. Não versionar chaves, credenciais, dados pessoais, logs locais ou artefatos cifrados.

## Estrutura

```text
.
├── keylogger_simulation.py
├── ransomware_sim.py
├── requirements.txt
├── .gitignore
└── sandbox_files/           # criado localmente pelo comando seed
```

## Limitações

Esta é uma simulação didática de conceitos, não um malware funcional. O módulo de keylogger não captura entrada real. A saída da cifragem é mantida separada dos originais para permitir inspeção e restauração seguras.

