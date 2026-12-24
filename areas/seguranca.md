[← Perfil](../README.md)

<h1><img src="../assets/topo-seguranca.svg" width="100%" alt="Segurança. Descobrir o que está exposto, provar, corrigir na ordem certa e testar de novo."></h1>

## <img src="../assets/traco.svg" width="24" alt=""> Destaques

<p>
<a href="../projetos/metodo-pentest.md"><img src="../assets/card-metodo-pentest.svg" width="410" alt="Método de pentest: Autorização, escopo fechado e prova de cada achado. Em uso"></a>
<a href="../projetos/soc.md"><img src="../assets/card-soc.svg" width="410" alt="Painel de SOC: Alertas de vários clientes viram casos com dono, em um lugar só. Protótipo em validação"></a>
</p>

## <img src="../assets/traco.svg" width="24" alt=""> Também nesta área

### Diagnóstico de segurança de domínio · *protótipo funcional*

O visitante informa o domínio da própria empresa e recebe um diagnóstico inicial: cabeçalhos do site, proteção do e-mail e certificado. A verificação é passiva e só consulta o que já é público. O relatório completo fica protegido por uma senha com prazo, enviada por e-mail. **Falta** exigir que esse e-mail seja do próprio domínio.

Por trás, há dados pessoais criptografados, limite de uso e uma armadilha para robôs.
`Next.js` `TypeScript` `DNS` `TLS`

## <img src="../assets/traco.svg" width="24" alt=""> Segurança dentro dos outros projetos

| Prática | Onde aparece |
| :--- | :--- |
| Trilha que denuncia adulteração | [Gestão do AD](../projetos/gestao-ad.md) |
| Consulta por lista fechada, com a chave fora do painel | [Painel de SOC](../projetos/soc.md) |
| Credencial por máquina, com revogação imediata | [Service desk](../projetos/service-desk.md) |
| IA sem permissão de escrita | [Afiliados com IA](../projetos/afiliados-ia.md) |
| Ordens assinadas e sem porta aberta | [Personagem persistente](../projetos/personagem-persistente.md) |
| Regra nova em observação antes de punir | [Operação de servidor](../projetos/operacao-servidor-jogo.md) |

Testamos apenas sistemas próprios ou com autorização. Nenhum achado é publicado. Veja a [política de segurança](../SECURITY.md).
