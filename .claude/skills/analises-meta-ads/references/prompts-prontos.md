# Prompts prontos (colar no Claude ou no Claude Code)

Adaptados da página "Skill Ads" (@ralph.ecom). Trocar o que está entre <>. Funciona colando o relatório exportado.

## 1. Auditoria Meta Ads
> Audite a conta Meta Ads de <cliente> com os dados abaixo (<período>). Use a skill analises-meta-ads.
> Quero: (1) criativos com fadiga, (2) sobreposição de público entre conjuntos, (3) o que escalar e o que pausar
> com base no CPL/CPA, (4) o CPA/CPL máximo que posso pagar com ticket <R$> e margem <%>.
> Mostre os números de cada conclusão. Não execute nada — só recomende.

## 2. Auditoria Google Ads
> Audite a conta Google Ads de <cliente> com os dados abaixo. Quero: termos de pesquisa desperdiçando verba
> (negativar), palavras com Índice de Qualidade baixo, campanhas limitadas por orçamento com bom CPA,
> e as 5 ações de maior impacto. Só recomende.
(Com o plugin `paid-ads` instalado no Claude Code: `/ads audit google`.)

## 3. Campanha nova como rascunho
> Monte uma campanha de <objetivo> para <cliente> com verba de R$ <x>/dia: estrutura (campanha → conjuntos → anúncios),
> 5 ângulos diferentes, 5 textos principais e 5 títulos por ângulo, público e nomenclatura.
> **Não publique nada** — entregue como rascunho para eu aprovar. Se for criar no Gerenciador, crie PAUSADA.
(Fluxo RA: `/campanha` + `estrutura-campanha-funil` + `copy-de-anuncio-meta` + `auditor-de-politicas-meta`.)

## 4. Relatório semanal
> Faça o resumo da semana de <cliente> comparando com a média das 4 semanas anteriores:
> o que mudou, por quê, o que exige atenção e as 3 ações da próxima semana. Linguagem de negócio para o cliente.
(Interno: `analises-meta-ads` §8 → externo: `relatorio-para-cliente-meta`.)

## As 4 regras de segurança
1. **Comece só leitura**: colar relatório antes de dar acesso de escrita a qualquer ferramenta.
2. **Cuidado com conectores de terceiros**: só os já aprovados no vault (`99-Setup/03-Skills-e-Conectores.md`). Nada de Ryze ou similar sem avaliar.
3. **A IA sugere, você aprova**: campanha nasce pausada/rascunho; verba e pausa só com "sim" escrito.
4. **Confira os números no Gerenciador** antes de decidir ou mandar ao cliente.
