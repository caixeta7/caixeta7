<div align="center">

<img src="assets/header.svg" width="100%" alt="Matheus Caixeta Reis: IAM, Segurança da Informação e Automação de Infraestrutura"/>

<a href="https://matheuscaixetareis.com.br/"><img alt="Website" src="https://img.shields.io/badge/WEBSITE-00ff41?style=for-the-badge&labelColor=020a04"/></a>
<a href="https://www.linkedin.com/in/matheuscaixetareis/"><img alt="LinkedIn" src="https://img.shields.io/badge/LINKEDIN-00ff41?style=for-the-badge&labelColor=020a04"/></a>
<a href="mailto:caixeta2602@gmail.com"><img alt="Email" src="https://img.shields.io/badge/EMAIL-00ff41?style=for-the-badge&labelColor=020a04"/></a>
<a href="https://caixeta7.github.io/caixeta7/game/"><img alt="Jogar Caixeta Invaders" src="https://img.shields.io/badge/%E2%96%B6%20JOGAR-00ff41?style=for-the-badge&labelColor=020a04"/></a>

</div>

## `$ whoami`

Analista de TI com foco em **Identity & Access Management (IAM)**, **Segurança da Informação** e **automação de infraestrutura Windows**.

Quando uma tarefa do dia a dia se repete, eu escrevo a ferramenta que a resolve: ingressar máquinas no domínio validando o DNS antes, gerar a assinatura do Outlook a partir dos atributos do Active Directory, checar TPM 2.0 e Secure Boot antes do upgrade para o Windows 11, inventariar o parque por WMI com até 200 coletas em paralelo.

Do lado da segurança, mantenho o **PhishCheck**, que analisa e-mails, links e domínios suspeitos cruzando SPF/DMARC, WHOIS e reputação no VirusTotal, Google Safe Browsing e AbuseIPDB.

```yaml
formação:       Análise e Desenvolvimento de Sistemas (graduação)
especialização: Segurança da Informação, Senac (pós-graduação em andamento)
```

## `$ cat stack.yml`

<p align="center">
<img src="https://skillicons.dev/icons?i=powershell,python,bash,windows,linux,azure,fastapi,flask,sqlite,react,ts,vite,tailwind,git&theme=dark&perline=7" alt="PowerShell, Python, Bash, Windows, Linux, Azure, FastAPI, Flask, SQLite, React, TypeScript, Vite, Tailwind CSS e Git"/>
</p>

| Área | Na prática |
|---|---|
| **Identidade e acesso (IAM)** | `Active Directory` `Microsoft Entra ID` `GPO` `RBAC` `LDAP` |
| **Automação Windows** | `PowerShell` `Python` `WMI/CIM` `WinRM` `Registro do Windows` |
| **Segurança da Informação** | `Hardening` `TLS` `SPF/DMARC` `Análise de phishing` `Threat Intelligence` |
| **Desenvolvimento** | `FastAPI` `Flask` `SQLite` `React` `TypeScript` `Vite` `Tailwind CSS` |

## `$ ls projects/`

| Projeto | O que faz | Stack |
|---|---|---|
| [**phishcheck**](https://github.com/caixeta7/phishcheck) | Analisa e-mails, links e domínios suspeitos. Combina heurísticas offline (homógrafos, encurtadores, TLDs de abuso, domínios parecidos com marcas) com SPF/DMARC, WHOIS e threat intel, mostrando o progresso em tempo real. | `FastAPI` `React` |
| [**painel-inventario-corporativo**](https://github.com/caixeta7/painel-inventario-corporativo) | Painel do parque Windows: até 200 coletas WMI em paralelo, usuário logado, versão do Windows e status de cada máquina, com exportação para Excel. | `Flask` `SQLite` `WMI` |
| [**uptime-checker-massa**](https://github.com/caixeta7/uptime-checker-massa) | Uptime, último boot e usuário logado de várias máquinas ao mesmo tempo (RunspacePool, até 80 threads), com relatório Excel formatado. | `PowerShell` |
| [**coletor-perfil-remoto**](https://github.com/caixeta7/coletor-perfil-remoto) | Copia perfis Windows pela rede (Robocopy via `C$`): detecta o usuário logado e o OneDrive, filtra por tipo de arquivo e registra cada etapa em log. | `Python` `Tkinter` |
| [**echo**](https://github.com/caixeta7/echo) | Anotações em Markdown com alarmes recorrentes, instalável como PWA. Os dados ficam no navegador. | `React` `TypeScript` |

## `$ ls automation/`

Scripts curtos para problemas recorrentes do suporte e da administração de estações Windows.

| Script | Resolve |
|---|---|
| [**ingressar-dominio**](https://github.com/caixeta7/ingressar-dominio) | Renomeia a máquina e a ingressa no Active Directory, validando o DNS antes. |
| [**assinatura-email-ad**](https://github.com/caixeta7/assinatura-email-ad) | Gera a assinatura do Outlook a partir dos atributos do usuário no AD, lidos via LDAP. |
| [**upgrade-windows11-automatizado**](https://github.com/caixeta7/upgrade-windows11-automatizado) | Valida TPM 2.0, Secure Boot e espaço em disco e só então faz o upgrade silencioso para o Windows 11. |
| [**hardening-phonelink**](https://github.com/caixeta7/hardening-phonelink) | Desativa o Phone Link por política de registro, impedindo a sincronização de celulares pessoais com a estação. |
| [**fix-tls12-dotnet**](https://github.com/caixeta7/fix-tls12-dotnet) | Força TLS 1.2 em aplicações .NET Framework 4.x que falham ao conectar em servidores que bloquearam TLS 1.0/1.1. |

## `$ neofetch --github`

<p align="center">
<img src="assets/stats.svg" width="100%" alt="Estatísticas dos repositórios públicos: quantidade de repositórios, commits e dias ativos nos últimos 12 meses, linguagens por volume de código e mapa de commits por dia"/>
</p>

<p align="center"><sub>Gerado todo dia por uma <a href="https://github.com/caixeta7/caixeta7/blob/main/.github/workflows/stats.yml">GitHub Action</a> a partir dos repositórios públicos (<a href="https://github.com/caixeta7/caixeta7/blob/main/assets/stats.py"><code>assets/stats.py</code></a>, sem serviço externo).</sub></p>

## `$ contact --connect`

<div align="center">

Quer conversar sobre IAM, automação ou alguma dessas ferramentas? Me chame no [LinkedIn](https://www.linkedin.com/in/matheuscaixetareis/) ou por [e-mail](mailto:caixeta2602@gmail.com).

[matheuscaixetareis.com.br](https://matheuscaixetareis.com.br/)

<a href="https://caixeta7.github.io/caixeta7/game/"><img src="assets/footer.svg" width="100%" alt="Caixeta Invaders: clique para jogar no navegador"/></a>

</div>
