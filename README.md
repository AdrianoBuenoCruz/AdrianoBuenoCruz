<picture>
  <source media="(max-width: 720px)" srcset="assets/mobile.svg">
  <img src="assets/banner.svg" width="100%" alt="Adriano Leolino Bueno Cruz • Análise de sistemas, desenvolvimento web e suporte de TI">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/adrianoleolinocruz/"><img src="assets/linkedin.svg" width="29%" alt="LinkedIn de Adriano"></a>
  <a href="mailto:adrianobueno@infotechsolucoessistemas.com.br"><img src="assets/email.svg" width="29%" alt="Enviar e-mail profissional"></a>
  <a href="https://github.com/AdrianoBuenoCruz?tab=repositories"><img src="assets/repos.svg" width="29%" alt="Todos os projetos"></a>
</p>

Sou **Adriano**, de Itaberaí, Goiás. Desenvolvo sistemas web na **Infotech Soluções em Sistemas** e sou concluinte de Sistemas de Informação na Universidade Estadual de Goiás (UEG).

**Busco oportunidades em análise de sistemas, desenvolvimento web e suporte de TI**, em Goiás ou remotamente.

### Tecnologias

![PHP 8, MySQL, JavaScript, Java, HTML, CSS, Bootstrap e Git](assets/tecnologias.svg)

### Portfólio

<a href="https://github.com/AdrianoBuenoCruz/gestao-agro"><img src="assets/agro.svg" width="100%" alt="Gestor Agro • Safras, produção e finanças no mesmo painel"></a>

**[Ver o código](https://github.com/AdrianoBuenoCruz/gestao-agro) · [Executar localmente](https://github.com/AdrianoBuenoCruz/gestao-agro#executar-localmente) · [Conhecer os módulos](https://github.com/AdrianoBuenoCruz/gestao-agro#funcionalidades)**

Na rotina da fazenda, eu via os registros de produção, despesas e manutenção espalhados em lugares diferentes. Desenvolvi o **Gestor Agro** para reunir essas informações em um painel que o produtor pudesse consultar durante a safra.

#### Galeria do Gestor Agro

[![Painel do Gestor Agro com área colhida, máquinas em manutenção, receitas, despesas e produção por cultura](https://raw.githubusercontent.com/AdrianoBuenoCruz/gestao-agro/main/PainelGeral.png)](https://github.com/AdrianoBuenoCruz/gestao-agro)

<details>
<summary><strong>Ver telas de safra e produção</strong></summary>

**Planejamento da safra** · Cadastro da cultura, do talhão, da área plantada e das datas previstas.

[![Formulário de cadastro de safra](assets/safra.svg)](assets/safra.svg)

**Registro da colheita** · Área colhida, quantidade em sacas, produtividade e destino da produção.

[![Formulário de registro de produção](assets/producao.svg)](assets/producao.svg)

[Ver como o painel calcula os indicadores em PHP](https://github.com/AdrianoBuenoCruz/gestao-agro/blob/main/app/Models/Dashboard.php)

</details>

No protótipo, o operador registra a atividade e a máquina utilizada. O gestor acompanha a produção por cultura, compara receitas e despesas e consulta os equipamentos em manutenção.

- **Arquitetura** — PHP 8 com orientação a objetos e MVC, MySQL e acesso aos dados via PDO.
- **Interface** — JavaScript, Bootstrap e Chart.js para visualizar indicadores da propriedade.
- **Acesso** — permissões por perfil, controle de sessão e proteção contra CSRF.

Apresentei o projeto como meu TCC na **UEG de Itaberaí**. A banca aprovou o trabalho em **2 de dezembro de 2026** e a versão final foi entregue.

<a href="https://github.com/AdrianoBuenoCruz/mf-solar-gestao"><img src="assets/solar.svg" width="100%" alt="MF Solar Gestão • Da proposta comercial à ordem de serviço"></a>

Uma proposta de energia solar reúne dados do imóvel, dimensionamento, geração estimada e equipamentos. Neste sistema, a equipe comercial pode gerar a proposta em PDF e convertê-la em ordem de serviço para a instalação.

[Conhecer o fluxo comercial](https://github.com/AdrianoBuenoCruz/mf-solar-gestao#como-o-sistema-se-encaixa-na-operação) · [Ver estrutura do banco](https://github.com/AdrianoBuenoCruz/mf-solar-gestao/blob/main/sql/schema.sql)

`PHP 8` `PDO` `MySQL` `JavaScript`

<details>
<summary><strong>Ver fluxo da proposta à instalação</strong></summary>

```mermaid
flowchart TD
  A["Cliente e local da instalação"] --> B["Proposta comercial"]
  C["Equipamentos e dimensionamento"] --> B
  B --> D["PDF para o cliente"]
  B --> E["Ordem de serviço"]
  E --> F["Instalação"]
  style B fill:#fdba74,color:#172033,stroke:#fb923c
```

</details>

<a href="https://github.com/AdrianoBuenoCruz/SaaS-arena-de-Aco-"><img src="assets/arena.svg" width="100%" alt="Arena de Aço • Catálogo digital e comunidade por assinatura"></a>

Plataforma de conteúdo por assinatura. O leitor acessa capítulos, vídeos e a comunidade pelo celular. A equipe administra o catálogo, os planos e o suporte aos assinantes.

[Explorar os recursos](https://github.com/AdrianoBuenoCruz/SaaS-arena-de-Aco-#principais-recursos) · [Ver código do catálogo](https://github.com/AdrianoBuenoCruz/SaaS-arena-de-Aco-/blob/main/admin_catalog.php)

`PHP` `MySQL` `PWA`

<details>
<summary><strong>Ver áreas da plataforma</strong></summary>

```mermaid
flowchart TD
  A["Arena de Aço"] --> B["Área do assinante"]
  A --> C["Administração"]
  B --> D["Capítulos e vídeos"]
  B --> E["Comunidade e suporte"]
  C --> F["Planos e catálogo"]
  C --> G["Atendimento"]
  style A fill:#d8b4fe,color:#172033,stroke:#a855f7
```

</details>

### Projetos acadêmicos

<a href="https://github.com/AdrianoBuenoCruz/-Projeto-WEB-MOBILE-FIST"><img src="assets/horta.svg" alt="Horta Municipal • Canteiros, cultivos e colheitas pelo celular • HTML, CSS, JavaScript e PWA • Ver código" width="100%"></a>

<a href="https://github.com/AdrianoBuenoCruz/Projeto-Java-Biblioteca-Judiciario-Educacional-"><img src="assets/biblioteca.svg" alt="Biblioteca • Sistema educacional de gestão bibliotecária em Java • Ver código" width="100%"></a>

### Atividade pública

<!-- perfil:stats:start -->
**6** repositórios públicos · **5** projetos em destaque
<!-- perfil:stats:end -->

[Ver gráfico de contribuições](https://github.com/AdrianoBuenoCruz#js-contribution-activity) · [Repositórios públicos](https://github.com/AdrianoBuenoCruz?tab=repositories)

**Última atualização do Gestor Agro**

<!-- projetos:auto:start -->
- 16/12/2026 · [Gestor Agro](https://github.com/AdrianoBuenoCruz/gestao-agro/commit/69780795a033339be7873a3911af6557b381548c) — docs: registrar aprovação e entrega do TCC à UEG
<!-- projetos:auto:end -->

---

### Vamos conversar?

Para oportunidades em TI ou projetos da **Infotech Soluções em Sistemas**, escreva para [adrianobueno@infotechsolucoessistemas.com.br](mailto:adrianobueno@infotechsolucoessistemas.com.br).

<p align="center">
  <a href="https://www.linkedin.com/in/adrianoleolinocruz/"><img src="assets/linkedin.svg" width="29%" alt="LinkedIn de Adriano"></a>
  <a href="mailto:adrianobueno@infotechsolucoessistemas.com.br"><img src="assets/email.svg" width="29%" alt="Enviar e-mail profissional"></a>
  <a href="https://github.com/AdrianoBuenoCruz?tab=repositories"><img src="assets/repos.svg" width="29%" alt="Todos os projetos"></a>
</p>
