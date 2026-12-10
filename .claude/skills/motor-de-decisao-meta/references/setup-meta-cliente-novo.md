# Setup da Meta para cliente novo

Como foi feito no caso de referência, em ordem. Tempo real: ~1 h de cliques do Ricardo + 1 sessão do agente.
Coluna **Quem**: `R` = Ricardo (interface da Meta, login, pagamentos) · `C` = cliente (acessos, cartão, privacidade) · `A` = agente.

> Se a operação for só pelos conectores (FACEBOOK META ADS oficial / Pipeboard), os passos 3, 4 e 8 não são necessários.
> Eles servem para o `ads.py` rodar sozinho, sem conector.

Regra: **nunca credencial de cliente no chat ou em arquivo do vault**. O token vive só no `.env` da pasta de operação (fora do vault).

---

## 0 · Antes de abrir a Meta

| # | O quê | Quem |
|---|---|---|
| 0.1 | Verba e limite decididos (ver `orcamento.md`), escritos na nota do cliente | R + A |
| 0.2 | Quem responde os leads, por qual canal, em até 1 h | R + C |
| 0.3 | **Política de privacidade do cliente** em URL pública (controlador, finalidade "retornar o contato sobre seu pedido", base legal LGPD, retenção, direitos, contato). Sem ela não há formulário instantâneo | A escreve, C aprova |
| 0.4 | Link externo (site ou LP do cliente) | A |
| 0.5 | Pasta `C:\Users\Usuario\agencia-ads\<cliente>\06-ads\` criada **fora do vault** antes de colar qualquer token | A |

## 1 · Portfólio empresarial (Business Manager)

- **A · BM do cliente, Agência RA como parceira** (preferido): o cliente continua dono de tudo e adiciona a BM da RA como *parceira* na conta de anúncios, página e IG (Configurações → Parceiros).
- **B · BM criada para o cliente com um admin do cliente**.

| # | O quê | Quem |
|---|---|---|
| 1.1 | BM existente ou nova; **2FA ligado** para todos os admins | C + R |
| 1.2 | Ricardo como admin, ou BM da RA como parceira | C |
| 1.3 | Página do Facebook dentro da BM | R |
| 1.4 | Instagram profissional conectado à página e à BM | R |
| 1.5 | **Conta de anúncios** na BM (moeda BRL, fuso America/Sao_Paulo) | R |
| 1.6 | IG conectado à conta de anúncios (Business Suite → Contas do Instagram → Ativos conectados). O `status` confere | R, A confere |
| 1.7 | Verificação do domínio do link/LP (Configurações → Segurança da marca → Domínios, TXT no DNS ou meta tag) | R, A prepara a meta tag se o site for nosso |

## 2 · Pagamento e limites

| # | O quê | Quem |
|---|---|---|
| 2.1 | Forma de pagamento **do cliente** na conta de anúncios | C (ele cadastra, nunca nós) |
| 2.2 | **Limite de gastos da conta** = verba mensal + ~2% | R |
| 2.3 | Marcação de "conteúdo com IA" em cada anúncio que usar IA: no Gerenciador, depois do lançamento | R |

## 3 · App no developers.facebook.com (só para o ads.py)

Um app por cliente. Não precisa App Review nem Verificação da Empresa enquanto trabalhamos nos ativos da BM (serviço gerenciado).

| # | O quê | Quem |
|---|---|---|
| 3.1 | Criar app → tipo **Business** (caso de uso Marketing API), ligado à BM do cliente | R |
| 3.2 | Produto **Marketing API** adicionado | R |
| 3.3 | Configurações básicas: **URL de privacidade** (do passo 0.3), categoria, ícone | R |
| 3.4 | **Modo Live**. Em desenvolvimento, criativos são reprovados | R |

## 4 · Usuário do sistema e token (só para o ads.py)

| # | O quê | Quem |
|---|---|---|
| 4.1 | BM → Usuários → **Usuários do sistema** → novo, função **Admin** | R |
| 4.2 | Atribuir ativos: **conta de anúncios** (controle total), **página** (controle total), **IG**, **app** | R |
| 4.3 | Gerar token: app do passo 3, validade **nunca**, permissões `ads_management` · `ads_read` · `business_management` · `pages_read_engagement` · `pages_manage_ads` · `pages_show_list` · **`leads_retrieval`** (faltou no caso: sem ela, não se lê lead) | R |
| 4.4 | Token colado pelo Ricardo direto no `.env` (nunca no chat) | R |

## 5 · Formulário instantâneo

| # | O quê | Quem |
|---|---|---|
| 5.1 | A **página aceita os termos de lead ads** (`facebook.com/ads/leadgen/tos`, logado como admin da página) | R |
| 5.2 | O formulário é criado pelo `ads.py launch` a partir do bloco `[form]` do TOML (Maior intenção, `privacy_url` obrigatória) — ou à mão no Gerenciador | A |
| 5.3 | Pelo menos **1 pergunta de qualificação** (lição do caso) | A propõe, R decide |

Para clientes que captam por **WhatsApp** (maioria da carteira RA), ver a skill `rastreamento-whatsapp-meta`.

## 6 · Pixel / dataset

- Só formulário instantâneo: **pixel dispensável** no 1º mês. Anotar na nota do cliente.
- Tráfego para site: Gerenciador de Eventos → pixel no domínio verificado, evento `Lead` na página de obrigado, depois **API de Conversões** com deduplicação por `event_id`.
  Sem pixel, nada de campanha de Tráfego/Conversão: otimiza para clique ruim.

## 7 · DSA (só público na União Europeia)

Conjunto com público na UE precisa declarar **beneficiário** e **pagador** (`beneficiary`, `payer` no TOML). Para público só no Brasil, não se aplica.

## 8 · `.env` do cliente (`06-ads/.env`, fora do vault)

```
META_ACCESS_TOKEN=…      # OBRIGATÓRIO · token do usuário do sistema
AD_ACCOUNT_ID=act_…      # OBRIGATÓRIO · com o prefixo act_
PAGE_ID=…                # se faltar e o token vir só 1 página, o ads.py acha e grava
IG_USER_ID=…             # opcional, mas necessário para rodar no IG com a conta do cliente
ADS_MAX_DAILY=150        # teto do motor, total R$/dia (padrão 150 se ausente)
```

Valores começando com `COLE` = faltando (o ads.py para). Editar o `.env` no Bloco de Notas/VS Code.

## 9 · Conferência (agente)

```bash
python3 .claude/skills/motor-de-decisao-meta/scripts/ads.py --client <pasta>/06-ads status
python3 .claude/skills/motor-de-decisao-meta/scripts/ads.py --client <pasta>/06-ads launch launch-01.toml --dry-run
```

O `status` precisa mostrar: conta **ACTIVE**, pagamento diferente de "NENHUM", limite diferente de "NÃO DEFINIDO", IG listado.
Faltou um dos quatro = setup não terminou.

## 10 · Nota do cliente (agente)

Preencher em `01-Clientes/<cliente>.md` (sem token, sem dado sensível): BM e admins, conta de anúncios, página, IG,
quem tem acesso, **quem aprova gasto**, pixel sim/não, conversão = o quê (lead qualificado = desfecho `ligacao`/`serio`/`visita`),
**TCPL**, verba mensal, limite da conta, gatilhos de aviso/parada, link de privacidade, link do Gerenciador.

## Conta nova = frágil

Primeiro lançamento com verba baixa, sem rajada de edições, 2FA ligado.
Limite de requisições (código 17) é comum nos primeiros dias: o ads.py espera e tenta de novo sozinho.
